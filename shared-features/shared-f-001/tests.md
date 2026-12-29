---
title: "shared-f-001-tests"
updated: "2026-12-28"
doc-id: "mb-58e059ec"
type: test
tags: ["testing", "access and roles", "security"]
aliases: ["mb-58e059ec"]
---
# shared-f-001 — Acceptance tests

Shared by every product that uses f-001. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-001-AT-01 | A Customer with no account | Books or buys as a guest | The booking or order completes and no `users` row is created | 1 | BR |
| f-001-AT-02 | An instance with one active Owner | That Owner tries to remove own Owner role or deactivate own account; a Manager tries to make someone an Owner | All refused; one active Owner remains | 2, 16, 17 | IN |
| f-001-AT-03 | One user per role | Every callable function is called as each role | Each call succeeds or is refused exactly as its feature's role list says; a refused call writes nothing | 3, 5 | IN |
| f-001-AT-04 | A Staff member and a record assigned to another Staff member | The first Staff member lists and opens records | Only own and assigned records are returned; the other record is refused | 3 | IN |
| f-001-AT-05 | A team member with a permission flag, and one without | Both call the function the flag guards | Only the flagged member succeeds; no flag grants Vault access | 4 | IN |
| f-001-AT-06 | A signed-in Staff member | Calls an Owner-only function directly, bypassing the screen | Refused by the server with `not_allowed` | 5 | SC |
| f-001-AT-07 | The sign-in screen | A visitor looks for a way to sign up | None exists; a direct sign-up call is refused | 6 | SC |
| f-001-AT-08 | Mgmt's New client action in test | Creates a client instance | The Owner row is `invited` and the welcome email holds a set-password link and no password | 6, 7 | IN |
| f-001-AT-09 | An invitation and a new Customer account | The emails are read; a used link is opened again | No email contains a password; the used link is refused | 7 | IN |
| f-001-AT-10 | A user who has not confirmed the email | Tries to sign in | Refused until the email is confirmed | 8 | SC |
| f-001-AT-11 | A set-password form | Tries 7 characters, a 64-character password, a breached password and one holding the business name | Only the 64-character password is accepted | 9 | SC |
| f-001-AT-12 | One user of each role with no second factor | Signs in | Refused for every role; succeeds once a second factor is enrolled | 10 | SC |
| f-001-AT-13 | An Owner with an authenticator app as well as FIDO2 | Calls an Owner-only function | Refused until only FIDO2 remains | 11 | SC |
| f-001-AT-14 | A user who lost the second factor | Requests a reset; uses the link after 11 minutes, then a fresh link with the password | The late link is refused; the fresh one works; `mfa_reset` is in the audit trail | 12 | SC |
| f-001-AT-15 | A user's email address | Five wrong passwords within 15 minutes, then the right one | The sixth attempt is refused for 15 minutes with the wrong-password message; the user is emailed; `login_locked` is written | 13 | SC |
| f-001-AT-16 | A signed-in user on a form | 31 minutes pass with the clock advanced; the user acts | The user must sign in again and returns to the same form; the browser holds no remembered sign-in | 14 | SC |
| f-001-AT-17 | A user signed in 6 minutes ago | Starts an action of rule 15 | Refused until the user signs in again; then accepted | 15 | SC |
| f-001-AT-18 | A Manager | Invites an Admin, then tries to invite a Manager, change own role and change an Admin's role without a fresh second factor | Only the Admin invitation succeeds | 16 | IN |
| f-001-AT-19 | An active Staff member signed in | The Owner deactivates the account | The next call of that session is refused; sign-in is refused; the user's records and audit rows remain | 17 | IN |
| f-001-AT-20 | A Manager signed in on two devices | The Owner ends the Manager's sessions | Both sessions are refused at their next call; the Manager can sign in again | 18 | SC |
| f-001-AT-21 | An Owner and a Manager | The Owner makes the Manager an Owner with a fresh second factor; the new Owner calls an Owner-only function before and after enrolling FIDO2; the new Owner then removes the first Owner's role | Two Owners exist; Owner-only functions are refused until FIDO2 is enrolled; every Owner is emailed; Mgmt receives each change of Owners; after the removal one Owner remains | 19 | IN |
| f-001-AT-22 | A role change, a deactivation and a Vault access | The audit trail is read | Each has one row with actor, role, action, object, before and after, UTC time and IP address | 20 | SC |
| f-001-AT-23 | Audit rows and a signed-in Owner | Searches rows for secrets; tries to change or delete a row through any function | No password, code, key, card data, prompt or AI text is found; no function changes or deletes a row | 21 | SC |
| f-001-AT-24 | Audit rows aged 31 days in a client instance | The nightly history task runs | The rows are in the client's R2 bucket and no longer in `activity_log` | 22 | IN |
| f-001-AT-25 | A team member signs in, then a Customer signs in | The heartbeat is sent | `last_active` equals the team member's sign-in time | 23 | IN |
| f-001-AT-26 | A Staff user signed in 10 minutes ago, with a second session open | Changes the sign-in email: first without, then with a fresh second factor; opens the link from the new address and confirms | The first attempt is refused as `fresh_second_factor_needed`; after confirming, sign-in uses the new address, the old address receives a notice, the other session ends and an audit row is written | 15, 20, 24 | SC |
| f-001-AT-27 | A Manager | Looks for a way to change a Staff user's sign-in email | There is none; `request_email_change` changes only the caller's own account | 24 | SC |
| f-001-AT-28 | A visitor holding an account's password and second factor | Signs in by calling the Users service directly from the browser, not through `sign_in`, then calls a server function that needs sign-in | Refused; the same call succeeds after signing in through `sign_in` | 13 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-001/specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md).
- **Topics:** testing; access and roles; security.
