---
title: "sec-authentication-session"
doc-id: "mb-e628fe60"
updated: "2026-12-28"
type: security-rule
tags: ["security", "access and roles"]
aliases: ["mb-e628fe60"]
---
# Threat Model — Authentication and Session Threats

## Applicable Threat

Weak password policy, session tokens that never expire, or a login/session mechanism an AI agent implements slightly wrong — e.g. a session check that passes when it shouldn't, or a password reset flow that leaks whether an email address exists in the system.

## Security Requirement

Real, existing numeric standards already apply and are binding, per f-001 ([[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md), rules 9 to 15). Every server function requiring a logged-in user must verify this server-side, never trust a client-side "is logged in" flag alone.

## Approved Pattern

```python
@anvil.server.callable
@require_role('customer')
def get_my_invoices():
    user = anvil.users.get_user()
    return app_tables.invoice.search(contact_id=user['contact_id'])
```

Session validity checked server-side, every call, by f-001's decorator — not cached or assumed from a prior check.

## Prohibited Pattern

```python
@anvil.server.callable
def get_my_invoices(is_logged_in, customer_id):  # trusts client-asserted state
    if is_logged_in:
        return app_tables.invoice.search(contact_id=customer_id)
```

Trusting a client-supplied flag or identifier for authentication state, instead of checking the real, server-side session.

## Implementation Guidance

- Never accept a boolean or identifier from the client as proof of authentication.
- Password reset and login-failure messages must not reveal whether a given email address has an account — use identical wording for "wrong password" and "no such account."
- The 30-minute idle limit and `sessions_valid_after` are enforced by f-001's decorator (f-001 specification 1.5), not by Anvil; confirm every callable carries it.

## Verification Requirements

- Attempt a role-scoped server call with no active session; confirm rejection.
- Attempt a password reset for a non-existent email; confirm the response is identical to a valid email's response.
- Confirm no server function accepts a client-supplied "am I logged in" or "which user am I" parameter as its sole authentication check.

## Authoritative Sources

- [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1, §3 — RBAC/data access, shared numeric security standards

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (password, session and sign-in rules); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server-side checks).
- **Uses:** [[[default:anvil-docs/users/authentication-choices]]](C:/dev/project-library-global/anvil-docs/users/authentication-choices.md) (Anvil sign-in settings); [[[default:anvil-docs/users/two-factor-authentication]]](C:/dev/project-library-global/anvil-docs/users/two-factor-authentication.md) (second factor); [[[default:anvil-docs/server/sessions-and-cookies]]](C:/dev/project-library-global/anvil-docs/server/sessions-and-cookies.md) (session handling); [[[default:anvil-docs/users/logging-in-using-code]]](C:/dev/project-library-global/anvil-docs/users/logging-in-using-code.md) (checking the signed-in user).
- **Topics:** security; access and roles.
