---
title: "sec-broken-access-control-within-instance"
doc-id: "mb-c5a79f1e"
updated: "2026-12-28"
type: security-rule
tags: ["security", "access and roles"]
aliases: ["mb-c5a79f1e"]
---
# Threat Model — Broken Access Control Within a Client Instance

**Scope note, stated first, to avoid confusion with a different, already-solved problem:** this is NOT cross-client data exposure. Cross-client isolation is structural — separate Anvil app, separate database, per client instance, per [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md). Architecturally impossible to breach from application code. This document concerns a different, real risk: one user seeing or changing another user's own role-scoped data *within the same client instance*.

## Applicable Threat

An AI-implemented server function omits, or incorrectly implements, the ownership check for role-scoped data. Example: a Staff member's own-bookings query returns another Staff member's bookings too. A Customer's own-invoices query returns another Customer's invoice. The vulnerability class is Broken Access Control (OWASP #1) — not a secrets leak, not a platform gap. It is application logic, written by an agent that does not personally verify its own output.

## Security Requirement

Every server function returning or modifying role-scoped data must derive the scope from the authenticated user's own server-side identity, never from a client-supplied identifier. Client-side filtering is a UX convenience only — per [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1, all data access goes through server functions, and role enforcement is always server-side.

## Approved Pattern

```python
@anvil.server.callable
@require_role('staff')
def get_my_bookings():
    user = anvil.users.get_user()
    return app_tables.bookings.search(practitioner_id=user)
```

Scope is derived from `anvil.users.get_user()`, server-side, not from any argument the client passed in.

## Prohibited Pattern

```python
@anvil.server.callable
@require_role('staff')
def get_bookings(staff_id):
    return app_tables.bookings.search(practitioner_id=staff_id)
```

`staff_id` is accepted directly from the client and used to filter data, with no check that it matches the requesting user's own identity. Any Staff-role user could pass another Staff member's ID and receive their bookings.

**Exception:** this pattern is correct, not prohibited, for roles the RBAC table explicitly grants broader access — Owner (full access), Manager (day-to-day management) and Admin (bookings and customers), per [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) rule 3. The prohibition applies to roles scoped to their own data only (Staff, Customer).

## Implementation Guidance

- Every server function handling role-scoped data carries the RBAC decorator per [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1, AND derives ownership server-side via `anvil.users.get_user()`.
- A function accepting a client-supplied identifier for "whose data" is a signal to check: does this role's own RBAC entry actually permit accessing other users' data? If not, the identifier should not exist as a parameter at all — scope comes from the authenticated user, not an argument.

## Verification Requirements

For each RBAC-scoped Data Table: log in as User A (a role scoped to own-data-only), attempt to access or modify User B's own-scoped record via the relevant server function, confirm the call is rejected or returns nothing. Repeat for every role scoped to own-data-only (Staff, Customer) against every table it touches.

## Authoritative Sources

- [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1 — RBAC and Data Access
- [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) rule 3 — RBAC roles
- [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) — confirms cross-client isolation is a separate, already-solved problem; this document does not duplicate that scope

## Known Exceptions

Owner, Manager and Admin roles' broader access, per the RBAC table, is by design — not a violation of this document's rule.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (role checks).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:anvil-docs/users/the-users-table]]](C:/dev/project-library-global/anvil-docs/users/the-users-table.md) (the signed-in user's role); [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (isolation between clients).
- **Topics:** security; access and roles.
