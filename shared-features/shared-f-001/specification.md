---
title: "shared-f-001-specification"
updated: "2026-12-28"
doc-id: "mb-11c348b8"
type: feature
tags: ["access and roles", "security", "messages", "database"]
aliases: ["mb-11c348b8"]
---
# shared-f-001 — Specification

How accounts, roles, sign-in and the audit trail work. The rules are in `scope.md`; rule numbers below are its numbers.

## 1. Behaviour

### 1.1 Anvil Users service settings

Held in `anvil.yaml`, in the Users service entry (`/runtime/services/anvil/users.yml`), and written by Claude with the `anvil-yaml` skill; David does only the Resolve step in Anvil. Only the Users service email templates are set in the Anvil editor ([[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md), section 7).

| Setting | Value | Rule |
|---|---|---|
| `use_email` | `true`: email and password | 10 |
| `allow_signup` | `false` | 6 |
| `confirm_email` | `true` | 8 |
| `allow_remember_me` | `false` | 14 |
| `require_mfa` | `true`; authenticator apps and security keys (FIDO2); two-factor reset by email allowed | 10, 12 |
| `mfa_timeout_days` | `0`: the second factor is never remembered | 14 |
| `require_secure_passwords` | `true` | 9 |
| `use_token`, `use_google`, `use_facebook`, `use_microsoft`, `use_saml` | `false` | Limits |
| `user_table` | `users` | — |

The sign-in, set-password and second-factor screens are the application's own, so they show the user's language (f-006); Anvil's built-in sign-in forms are not used.

### 1.2 Account states

`invited` → `active` ↔ `deactivated`.

1. **invited:** the row exists with `enabled` false; the set-password link has been sent.
2. **active:** the user has set a password, confirmed the email and enrolled a second factor; `enabled` true.
3. **deactivated:** `enabled` false and `sessions_valid_after` set to now. Reactivation sets `active` and `enabled` true; the user signs in again.

### 1.3 Creating an account

1. The caller (Mgmt's New client action, an invitation, or f-025 or `mb-2-subs` f-051 through `create_customer_account`) creates the `users` row with `role`, `account_status` `invited`, and `enabled` false.
2. The server sends the single-use, time-limited set-password link by email (rule 7).
3. The user opens the link, sets a password through `set_password`, which checks rule 9 before saving, confirms the email and enrols a second factor (FIDO2 for the Owner).
4. The account becomes `active`; an audit row is written.

### 1.4 Signing in

1. The user enters email and password, then the second factor. The form calls `sign_in`, which makes the check of step 2, calls `anvil.users.login_with_email` on the server and keeps the sign-in time of 1.5 step 2; a session that did not come through `sign_in` or `set_password` holds no sign-in time and is refused by every server function, so calling the Users service directly from a browser gains nothing.
2. Before the attempt, the server checks `rate_limits` (f-009) for `signin:{email}`. A locked address is refused with the same message as a wrong password, so the message never reveals whether the address exists.
3. A failed attempt adds one to the counter and writes `login_failed`. The fifth failure within 15 minutes sets `reset_time` 15 minutes ahead, writes `login_locked` and emails the user (rule 13).
4. A success clears the counter and writes `login`. A team member lands on the product's home screen (the Dashboard, or the action queue of f-049 where the product makes it the home screen); a Customer lands in the customer portal (f-025).
5. For an Owner, the server checks that only FIDO2 factors are enrolled; otherwise every Owner-only function is refused to that Owner, who is shown how to remove the other factor (rule 11).

### 1.5 Every server call

1. The decorator reads `anvil.users.get_user()`. No user, or a role not allowed, or a missing permission flag: the call raises `not_allowed` and writes nothing (rule 5).
2. The session is refused, and the user signed out, when this session's sign-in time, kept in `anvil.server.session` at sign-in, is earlier than `sessions_valid_after` (rules 17 and 18), or when the last activity time the decorator keeps in `anvil.server.session` is more than 30 minutes old (rule 14); otherwise the decorator sets that time to now. This works the same on Anvil's hosted service and the App Server. After signing in again the user returns to the same form.
3. A function marked as needing a fresh second factor is refused unless this session's sign-in time is within the last 5 minutes; the screen asks the user to sign in again with password and second factor, then repeats the action (rule 15).

### 1.6 Managing users

1. **Invite:** Owner, or Manager for Admin and Staff, gives name, email and role; the account is created as in 1.3.
2. **Change role:** with a fresh second factor; never one's own role; only an Owner sets or removes `manager` or `owner`; the last active Owner keeps the role. Making someone an Owner follows 1.7. Writes `role_changed` with before and after.
3. **Deactivate and reactivate:** as 1.2; never one's own account; never the last active Owner.
4. **End sessions:** an Owner sets the user's `sessions_valid_after` to now; writes `sessions_ended`.

### 1.7 Appointing an Owner

1. An Owner chooses a team member, or invites a new one, and gives the role `owner` with a fresh second factor (`change_role` or `invite_user`).
2. Until the person has FIDO2 enrolled, every Owner-only function is refused to that person (rule 11).
3. `owner_appointed` is written; every Owner is emailed.
4. A client instance pushes the emails of its active Owners to Mgmt at every change (f-012).
5. A replacement: the new Owner, once active, removes the departing Owner's role or deactivates the account (1.6).

### 1.8 Audit trail

1. `write_audit` writes one `activity_log` row per significant action, in the same transaction as the change it records (rules 20 and 21).
2. In a client instance, f-008's nightly history task moves rows older than 30 days to the client's R2 bucket (rule 22).

### 1.9 Changing the sign-in email

1. `request_email_change(new_email)` needs a fresh second factor (1.5 step 3). It refuses an address held by another user (`email_taken`) and, for a Customer, an address held by another contact (`email_taken`). It stores `pending_email`, the SHA-256 hash of a 32-byte token and its expiry 24 hours later, and sends the link to the new address through f-018 `send_email` with `kind` `system`.
2. A GET of the link, `/_/api/account/confirm-email`, is answered by the endpoint with a plain Confirm page; the POST `confirm_email_change(token)` checks the token is valid, unexpired and unused, then in one transaction sets `users.email` to `pending_email` with `confirmed_email` true, changes the linked contact's email for a Customer (f-016), clears the token, writes the audit row (rule 20) and ends every other session of the user; where the confirming session is the user's own, it takes a new sign-in time.
3. A notice goes to the old address with the time of the change and what to do if the user did not make it: contact the business, or Mybizz for an Owner.
4. Owners and Managers have no function that changes another user's sign-in email.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_users` | Owner, Manager | — | Team members: name, email, role, status, last sign-in | `not_allowed` |
| `invite_user` | Owner (any role; fresh second factor when `role` is `owner`); Manager for `admin`, `staff` | `email`, `full_name`, `role` | The new user's row id | `not_allowed`, `fresh_second_factor_needed`, `email_in_use`, `invalid_role`, `email_not_sent` |
| `resend_invitation` | Owner; Manager for Admin and Staff | `user_id` | — | `not_allowed`, `not_invited` |
| `change_role` | Owner (any role); Manager between `admin` and `staff` | `user_id`, `role` | — | `not_allowed`, `fresh_second_factor_needed`, `own_account`, `invalid_role`, `last_owner` |
| `set_account_status` | Owner; Manager for Admin and Staff | `user_id`, `status` | — | `not_allowed`, `own_account`, `last_owner` |
| `end_user_sessions` | Owner | `user_id` | — | `not_allowed` |
| `set_password` | The user signed in through the set-password link, or any signed-in user changing a password | `new_password`; `old_password` when changing | — | `password_too_short`, `password_breached`, `password_has_context_word`, `wrong_password` |
| `get_my_account` | Any signed-in user | — | Own name, phone, language, tooltips, preferences | — |
| `update_my_account` | Any signed-in user | `full_name`, `phone`, `language`, `tooltips_on` | — | `invalid_value` |
| `request_email_change` | Any signed-in user, own account, fresh second factor | `new_email` | — | `fresh_second_factor_needed`, `email_taken`, `invalid_value` |
| `confirm_email_change` | Anyone with the link | `token` | — | `not_found`, `expired`, `used`, `email_taken` |
| `list_audit` | Owner | filters: dates, user, action, object | Audit rows still in the instance | `not_allowed` |
| `sign_in` | Anyone | Email, password, second factor | The landing page, or the reason refused | `signin_failed`, `mfa_required`, `rate_limited` |
| `list_team_members` | Team members | — | `id`, `full_name`, `is_practitioner` | `not_allowed` |

Server-only functions, not callable from the browser:

| Function | Used by | Does |
|---|---|---|
| `require_role(*roles)`, `require_permission(flag)` | Every feature | The decorators of 1.5 |
| `require_fresh_second_factor` | Every feature with an action of rule 15 | The check of 1.5, step 3 |
| `create_customer_account(contact_id, browser_language)` | f-025, `mb-2-subs` f-051 | Creates a Customer account as in 1.3 |
| `create_owner_account(email, full_name)` | Mgmt's New client action, through the management endpoint (f-012) | Creates the first Owner account as in 1.3 |
| `write_audit(...)` | Every feature | Writes one `activity_log` row |
| `latest_team_sign_in()` | The heartbeat (f-012) | The latest `last_login` of any team member |
| `owner_emails()` | The event push to Mgmt (f-012) | The emails of every active Owner |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `users` | Every server call (role, status, sessions) | Account creation, sign-in (Anvil), role and status changes, ending sessions, Owner appointment, own account |
| `activity_log` | `list_audit`; f-008's history task | `write_audit` only |
| `rate_limits` (f-009) | Sign-in | Sign-in |
| `contacts` (f-016) | `create_customer_account` | — |

f-001 registers `users` with f-009 `register_personal_data`, found by `email`, erase mode `anonymise`: email, full name, phone and photo are emptied and the account is deactivated. An account that rule 17 does not allow to be deactivated is not erased while it is active.

## 4. Integrations

| Provider | Sent and received | On failure |
|---|---|---|
| Anvil Users service | Passwords, second factors, sign-in, the second-factor reset email | Sign-in is refused; the user tries again |
| Email through Amazon SES (f-018.2) | Set-password links, lock notices, Owner appointment notices | The account stays `invited`; the inviter sees "Email not sent" and can resend; the failure is in `error_log` |
| Mgmt (f-012) | `last_active` in the heartbeat; the Owners' emails after every change | The push is retried with the next heartbeat; the instance keeps working |

## 5. Security

- **Role scope:** as section 2; every function carries a decorator (rule 5).
- **Fresh second factor:** `change_role`, and `invite_user` with the role `owner` (rule 15).
- **Audited:** every function in section 2 that changes data, every sign-in event of 1.4, and every second-factor reset.
- **Level 3 controls:** user management and Owner appointment are administration paths (`ts-method.md` section 1): FIDO2 for every Owner, a fresh second factor, and an audit row with before and after for every change.

## 6. Text and languages

Every message below exists in English, French, German, Spanish and Italian, and is sent in the recipient's `language`, or in the application's language (f-006) where the user has none yet:

1. Welcome email to the first Owner, with the set-password link.
2. Invitation email to a team member, with the set-password link.
3. Set-password email to a new Customer.
4. Sign-in locked notice.
5. Owner appointment notice, to every Owner.
6. The screen messages for every error code of section 2.

Anvil's own emails (email confirmation, second-factor reset) use one template each, holding all five languages, English first ([[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md), section 7).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (role decorator and rate limits); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md) (sign-in and sessions); [[[default:security-global/threat-models/sec-privilege-escalation]]](C:/dev/project-library-global/security-global/threat-models/sec-privilege-escalation.md) (role changes and Owner appointment); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (Level 3 controls on administration paths); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts and Anvil emails in five languages).
- **Uses:** [[[default:anvil-docs/users/logging-in-using-code]]](C:/dev/project-library-global/anvil-docs/users/logging-in-using-code.md) (sign-in, passwords and second factor from the app's own forms); [[[default:anvil-docs/users/two-factor-authentication]]](C:/dev/project-library-global/anvil-docs/users/two-factor-authentication.md) (authenticator apps, FIDO2 and reset by email); [[[default:anvil-docs/users/the-users-table]]](C:/dev/project-library-global/anvil-docs/users/the-users-table.md) (the Users service table); [[[default:anvil-docs/users/configuring-emails]]](C:/dev/project-library-global/anvil-docs/users/configuring-emails.md) (the Users service email templates); [[[default:anvil-docs/server/sessions-and-cookies]]](C:/dev/project-library-global/anvil-docs/server/sessions-and-cookies.md) (sign-in and last activity times kept in the session); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the confirm-email endpoint); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (changing a Customer's contact email); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (the customer portal); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (action queue as the home screen); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md).
- **Built from:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-001/shared-f-001-schema]]](C:/dev/project-library-global/shared-features/shared-f-001/shared-f-001-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-001/tests]]](C:/dev/project-library-global/shared-features/shared-f-001/tests.md).
- **Topics:** access and roles; security; messages; database.
