---
title: "sec-client-provisioning-security"
doc-id: "mb-70793251"
updated: "2026-12-28"
type: security-rule
tags: ["security", "hosting"]
aliases: ["mb-70793251"]
---
# Client Instance Provisioning Security

## Applicable Threat

Provisioning a new client instance involves creating its container and database from the release image, and generating a real, unique management bearer token, `encryption_key` and two container keys, per [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §2 and [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) §7. A flaw in this process — a reused token or key, a database user able to reach another client's database, a secret stored insecurely at generation time — compromises that client instance from its very first moment. Mgmt reaches the platform through each server's provisioning runner and through Hetzner and Ubicloud API keys; a runner able to run any command, or a key with wider scope than its use, could harm every client.

## Security Requirement

Each client instance's management token is uniquely generated at provisioning and held in Mgmt's Vault and in the client's settings file ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1). Each client instance's `encryption_key` and container keys are uniquely generated and held in the client's settings file on the application server, readable only by the system administrator account, and passed to the container when it starts. Each client's database user can reach only that client's database.

## Approved Pattern

Token generation and storage exactly as specified — unique per instance, encrypted in Mgmt's Vault and, on the application server, in the settings file readable only by the system administrator account, never reused from a prior provisioning.

**The provisioning runner.** A small Python service on each application server calls Mgmt over HTTPS with its own server's token, so no inbound port is opened for it. It exposes only fixed functions (create, release, resize, suspend, resume and remove an instance, update its settings, approve a domain, run a restore drill, export settings, set a database connection limit, create a database, refresh a test copy, replace its token, update its own software from a package whose signature verifies), each running fixed commands with checked arguments, and never a free-form command. Each server's token is held on that server, readable only by the system administrator account; Mgmt keeps only its hash. It reaches only that server's own jobs and report. No server holds an Anvil Uplink key: a Server Uplink key gives its holder the whole of Mgmt.

**Platform keys,** in Mgmt's Vault:

| Key | Scope | Used by |
|---|---|---|
| Hetzner API key, one per project | Read and write in that business's Hetzner project only | **Add server**, **Rebuild server** |
| Ubicloud API key | Mybizz's database service: size, storage figure and firewall | The database stages, **Rebuild** |

A leak of one project's Hetzner key cannot reach another project's servers or any database. Every key expires after a year, or is rotated yearly where the supplier sets no expiry, per [[[default:security-global/secrets/sec-secret-rotation-policy]]](C:/dev/project-library-global/security-global/secrets/sec-secret-rotation-policy.md).

**The provisioning database role.** The database service accepts connections only from Mybizz's Hetzner servers, so client databases are created by the runner with the provisioning database role, which may create databases and roles and nothing else. The runner creates each client's database and its user with a connection limit of 3, a statement timeout of 60 seconds and an idle-in-transaction timeout of 120 seconds, per [[[default:security-global/infrastructure/sec-database-access-control]]](C:/dev/project-library-global/security-global/infrastructure/sec-database-access-control.md).

## Prohibited Pattern

Manually copying a token from a previous client instance's provisioning as a shortcut, or storing the freshly generated token in plaintext anywhere but the client's settings file.

A Hetzner key with access to the Hetzner project of more than one Mybizz project; a runner function that runs a free-form command; creating a database user from outside Mybizz's servers by opening the database firewall.

## Implementation Guidance

Provisioning should be a repeatable, verified procedure, per [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) — not an ad-hoc process that could vary between one client and the next.

## Verification Requirements

For each newly provisioned client instance, confirm its management token, `encryption_key` and container keys are genuinely unique (not matching any other client's), confirm each is stored only where Security Requirement says, and confirm its database user is refused by every other client's database and carries its three limits. Confirm each Hetzner and Ubicloud API key is refused outside its own project and its own use.

## Authoritative Sources

- [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §2 — token lifecycle, generation
- [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) — the provisioning procedure
- [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) §7 — the New client action

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (how instances are provisioned); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (token security).
- **Uses:** [[[default:security-global/infrastructure/sec-database-access-control]]](C:/dev/project-library-global/security-global/infrastructure/sec-database-access-control.md) (database access); [[[default:security-global/secrets/sec-secret-rotation-policy]]](C:/dev/project-library-global/security-global/secrets/sec-secret-rotation-policy.md) (rotating tokens); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (where tokens are held); [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) (the provisioning steps).
- **Topics:** security; hosting.
