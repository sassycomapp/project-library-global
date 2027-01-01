---
title: "sec-requirements-server-function"
doc-id: "mb-db1f93bd"
updated: "2027-01-01"
type: security-rule
tags: ["security", "access and roles"]
aliases: ["mb-db1f93bd"]
---
# Requirement — New Server Function

Maps to Sentinel's own step-intensity table, Step 35 (Build Tickets) — Very High scrutiny.

## Applicable Threat

A new server function is written without the baseline security checks any function touching real data must have, because those checks were never made an explicit, checkable requirement.

## Security Requirement

Before a new server function handling application data is considered complete, all of the following are explicitly true:

1. It carries the RBAC decorator appropriate to the roles allowed to call it, per [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1.
2. If it returns or modifies role-scoped data, its scope is derived server-side, per [[[default:security-global/principles/sec-server-side-authority]]](C:/dev/project-library-global/security-global/principles/sec-server-side-authority.md) and [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) — never from a client-supplied identifier, unless the calling role is explicitly permitted broader access.
3. If it reads a secret, it reads it via `get_vault_secret()` (a client key) or `get_platform_secret()` (a platform credential), never hardcoded, per [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md).
4. Any exception handler within it does not log the raw exception if the function touches a secret, per [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md).

## Approved Pattern

Each of the four items above checked explicitly, item by item, before the function is treated as done — not inferred from "it looks right."

## Prohibited Pattern

Marking a server function complete because it runs correctly in the happy-path case, without the four items above being explicitly confirmed.

## Implementation Guidance

This requirement is the concrete, checkable form of [[[default:security-global/threat-models/sec-ai-agent-introduced-vulnerabilities]]](C:/dev/project-library-global/security-global/threat-models/sec-ai-agent-introduced-vulnerabilities.md)'s own general warning — a specific checklist, not just an abstract caution.

## Verification Requirements

For each new server function touching application data, confirm items 1–4 explicitly, individually.

## Authoritative Sources

- `mb-sentinel-review` step-intensity table — Step 35
- [[[default:security-global/principles/sec-server-side-authority]]](C:/dev/project-library-global/security-global/principles/sec-server-side-authority.md), [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md), [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md), [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md)

## Known Exceptions

Functions that touch no application data and no secret (e.g. a pure utility function) are exempt from items 2–3.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (role decorator).
- **Uses:** [[[default:security-global/principles/sec-server-side-authority]]](C:/dev/project-library-global/security-global/principles/sec-server-side-authority.md) (server decides); [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) (secrets in code); [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) (access threats); [[[default:security-global/threat-models/sec-ai-agent-introduced-vulnerabilities]]](C:/dev/project-library-global/security-global/threat-models/sec-ai-agent-introduced-vulnerabilities.md) (agent-written code risks); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (secret handling); [[[default:anvil-docs/server/_index]]](C:/dev/project-library-global/anvil-docs/server/_index.md) (server functions in Anvil).
- **Topics:** security; access and roles.
