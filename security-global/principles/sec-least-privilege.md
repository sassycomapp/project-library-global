---
title: "sec-least-privilege"
doc-id: "mb-c845ae9d"
updated: "2026-12-28"
type: security-rule
tags: ["security", "access and roles"]
aliases: ["mb-c845ae9d"]
---
# Principle — Least Privilege

## Statement

Every role, credential, and process is granted the minimum access it needs to do its actual job — never more, never "in case it's needed later."

## Real Precedent in This Project

- RBAC: Owner (full access), Manager (operational, no Vault/financial config), Admin (bookings/customers only), Staff (own calendar only) — each role's access is explicitly bounded, per [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) rule 3.
- Vault access restricted to Owner role only, with step-up authentication, per [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1.
- Database roles scoped per-instance, per-writer, per [[[default:security-global/infrastructure/sec-database-access-control]]](C:/dev/project-library-global/security-global/infrastructure/sec-database-access-control.md) — confirmed live, `ledger_writer` correctly blocked from an operation outside its scope.

## Why This Matters

A credential or role with more access than it needs is a larger target — its compromise causes more damage than necessary. Every excess privilege is risk carried for no benefit.

## Application

Before granting any new access, ask: what is the minimum this specific role/process/credential actually needs to do its real job. Grant exactly that, nothing broader.

## Known Exceptions

None — this principle has no legitimate exception; broader access is always a specific, justified grant (e.g. Owner's full access), never a default.

## Links

- **Uses:** [[[default:security-global/infrastructure/sec-database-access-control]]](C:/dev/project-library-global/security-global/infrastructure/sec-database-access-control.md) (role per database); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (application roles); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (the Vault).
- **Topics:** security; access and roles.
