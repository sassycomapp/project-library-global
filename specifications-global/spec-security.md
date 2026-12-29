---
title: "spec-security"
doc-id: "mb-d16f800e"
updated: "2026-12-28"
type: specification
tags: ["security", "access and roles"]
aliases: ["mb-d16f800e"]
---
# Security Specification

**Location:** `C:\dev\project-library-global\specifications-global\spec-security.md`
**Vault System:** [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) — the single authoritative Vault document.
**Scope:** Project-agnostic security patterns. A project's specific roles, regulatory
posture, and implementation details belong in that project's own canonical security document.

---

**The Vault System:** The two-level secrets model, enforcement/masking pattern, and Vault implementation are now the single authoritative document [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md). This file does not duplicate that content — reference [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) for all Vault-related patterns.

## 1. RBAC and Data Access

- Every server function operating on application data carries an RBAC decorator.
- Role enforcement is always server-side. Client-side navigation visibility is a UX convenience
  only.
- All Data Tables are set to "No access" for client code — all data access goes through server
  functions.

## 2. Rate Limiting

Enforce via a Data Table, not an in-memory counter, so limits survive server restarts and work
across a multi-server environment.

## 3. Shared Numeric Security Standards

Passwords, second factors and sessions are f-001 ([[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md)); how long audit rows are kept is in [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md).

| Standard | Value |
|---|---|
| Vault second factor | f-002 rules 7 to 9 ([[[default:shared-features/shared-f-002/scope\|The Vault]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md)) |
| Rate limit — unauthenticated | 10 requests/minute/IP, except an endpoint whose feature sets a limit of its own, and an endpoint that has already checked its caller's token or signature (f-009) |
| Rate limit — authenticated | 100 requests/minute/user |

## Links

- **Governs:** [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (regulatory duties).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (the Vault document); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:anvil-docs/server/_index]]](C:/dev/project-library-global/anvil-docs/server/_index.md) (checks in server functions).
- **Topics:** security; access and roles.
