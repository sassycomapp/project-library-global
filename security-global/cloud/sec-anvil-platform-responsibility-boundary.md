---
title: "sec-anvil-platform-responsibility-boundary"
doc-id: "mb-b889a077"
updated: "2026-12-28"
type: security-rule
tags: ["security", "hosting"]
aliases: ["mb-b889a077"]
---
# Anvil Platform Responsibility Boundary

## Applicable Threat

A security control is assumed to exist because "the platform handles it," when it is actually the application's own responsibility — or the reverse, application code duplicates something the platform already guarantees, adding complexity with no benefit.

## Security Requirement

Every security control in this library must be explicitly assigned to the platform (Anvil's runtime, Hetzner, Ubicloud, or Mybizz's release and provisioning procedures) or to the application code. No control may be left unassigned.

## Approved Pattern

Anvil's runtime, confirmed structural per [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md): cross-client data isolation (a separate App Server and a separate database per client instance — architecturally impossible to breach from application code); Data Table access control at the "no client access" level ([[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1).

Hetzner's responsibility, per [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md): the physical servers, the network and the server backups. Ubicloud's responsibility: database patching, backups, standby failover and the database service's uptime. Mybizz's responsibility on its servers: operating-system updates, Docker, Caddy and the TLS certificates on each client's domain, container restarts, and the provisioning runner.

Mybizz's release and provisioning procedures, per [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md): a separate database user per client, unique keys and tokens per client, the pinned App Server version, and the release checks.

Application code's responsibility: everything documented elsewhere in this library — within-instance RBAC ([[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md)), payment logic ([[[default:security-global/threat-models/sec-payment-manipulation]]](C:/dev/project-library-global/security-global/threat-models/sec-payment-manipulation.md)), session validation ([[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md)), secret handling ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md), [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md)).

## Prohibited Pattern

Treating within-instance role separation (Staff vs. Customer, Manager vs. Staff) as covered by the platform's cross-client isolation. They are not the same guarantee — cross-client isolation is structural; within-instance role separation is application logic, and is not automatic.

## Implementation Guidance

Before writing any new security-relevant code, confirm which side of this boundary it falls on. If it's the platform's responsibility, no application code is needed. If it's the application's, the relevant document in this library applies.

## Verification Requirements

For any new feature, confirm its security controls are explicitly listed as either platform-provided or application-implemented — never left unstated.

## Authoritative Sources

- [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) — structural data isolation
- [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) — Hetzner, Ubicloud and the release and provisioning procedures
- [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1 — RBAC and Data Access

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (application security patterns).
- **Uses:** [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (isolation the platform gives); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (hosting responsibilities); [[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md) (sign-in and sessions); [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) (access control); [[[default:security-global/threat-models/sec-payment-manipulation]]](C:/dev/project-library-global/security-global/threat-models/sec-payment-manipulation.md) (payment manipulation); [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) (exposed secrets); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (what Anvil protects).
- **Topics:** security; hosting.
