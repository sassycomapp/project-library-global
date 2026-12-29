---
title: "sec-server-side-authority"
doc-id: "mb-39909683"
updated: "2026-12-28"
type: security-rule
tags: ["security", "access and roles"]
aliases: ["mb-39909683"]
---
# Principle — Server-Side Authority

## Statement

Client-supplied data is never trusted as the basis for a security decision. The server always independently determines identity, ownership, and permission — never accepts a client's assertion of any of these as fact.

## Real Precedent in This Project

- [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) — scope derived from `anvil.users.get_user()`, never a client-supplied identifier.
- [[[default:security-global/threat-models/sec-payment-manipulation]]](C:/dev/project-library-global/security-global/threat-models/sec-payment-manipulation.md) — amount computed server-side from the real record, never accepted as a client-supplied argument.
- [[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md) — session validity checked server-side every call, never trusted from a client-side flag.
- [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1 — role enforcement is always server-side; client-side navigation visibility is a UX convenience only.

## Why This Matters

Anything sent from the client can be altered by whoever controls that client — a browser, a direct API call, a manipulated request. If a security decision depends on client-supplied data, it depends on something the server cannot actually verify.

## Application

Before trusting any value in a security-relevant decision, ask: did this value originate on the server, or was it supplied by the client? If the client supplied it, it cannot be the basis for the decision.

## Known Exceptions

None — this principle applies universally to every security-relevant server function in this project.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server-side checks).
- **Uses:** [[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md) (sign-in threats); [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) (access control threats); [[[default:security-global/threat-models/sec-payment-manipulation]]](C:/dev/project-library-global/security-global/threat-models/sec-payment-manipulation.md) (payment threats); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:anvil-docs/server/_index]]](C:/dev/project-library-global/anvil-docs/server/_index.md) (server functions).
- **Topics:** security; access and roles.
