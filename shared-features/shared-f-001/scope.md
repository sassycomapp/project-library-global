---
title: "shared-f-001-scope"
updated: "2026-12-28"
doc-id: "mb-cac8704c"
type: feature
tags: ["access and roles", "security"]
aliases: ["mb-cac8704c"]
---
# shared-f-001 — Scope

The feature's name, number and the products that use it are in [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md).

## Purpose

Gives every person who works in or buys from a client's instance a personal account with one role, protects each sign-in with a password and a second factor, ends sessions that are left idle, and records every significant action in the audit trail. It serves the client's team members (Owner, Manager, Admin, Staff) and the client's Customers who hold a portal account, and it gives Mgmt the Owner account of each new client and the time of the team's latest sign-in. Every other feature checks its users' roles through this feature.

## Parts

f-001 has no parts. Every product the register names uses it whole.

## Rules

### Accounts and roles

1. Every person who signs in holds one user account with exactly one role: Owner, Manager, Admin, Staff or Customer. A Visitor has no account. A Customer who only books or buys does so as a guest, without an account.
2. Each instance has at least one active Owner and may have several; every Owner holds the whole Owner role. Manager, Admin and Staff may number any amount, and every team member is included in the price; Customer accounts are unlimited.
3. What each role may do, in every product:
   1. **Owner:** everything, including the Vault (f-002), financial settings and user management.
   2. **Manager:** day-to-day management (bookings, customers, marketing, reporting) and the user management of rule 16. No Vault, no financial settings.
   3. **Admin:** bookings and customers. No financial reporting, no settings, no Vault.
   4. **Staff:** the daily work each feature gives the role, limited to the Staff member's own calendar and the records assigned to that Staff member.
   5. **Customer:** the Customer's own records, in the customer portal (f-025).

   Each feature's specification names the roles allowed to call each of its functions, within these limits.
4. A feature may define a permission flag that an Owner grants to a named team member. A flag never gives more than the Owner role holds and never gives access to the Vault.
5. Every server function checks the caller's role, and any permission flag, on the server before it does anything. The screens hide what a role cannot use, but the server is the only enforcement.

### Creating accounts

6. Accounts are created only by the server; nobody signs up alone.
   1. The first Owner account of a client instance is created by Mgmt's New client action (`mb-5-mgmt` f-071), with a welcome email holding a link to set a password.
   2. Team members are created by invitation (rule 16).
   3. Customer accounts are created by the feature that gives the Customer portal access (f-025, and `mb-2-subs` f-051 when a Visitor joins a plan).
7. No password is ever sent by email. Every new account sets its own password from an emailed single-use, time-limited link.
8. A user confirms the email address before the first sign-in.

### Passwords and second factors

9. A password has at least 8 characters, and at least 64 are allowed. No mix of upper case, lower case, numbers or symbols is required. A password found in a breach list is refused, as is one containing the application's name, the business's name or the user's email address.
10. Every account holder signs in with a password and a second factor: an authenticator app, a security key or the device's passkey. Demo sign-ins (f-014 rule 4) are the only sign-ins without a second factor; they exist only where `demo_mode` is on.
11. Every Owner's second factor is FIDO2 only (a security key or the device's passkey), which resists phishing. While any other kind of second factor is enrolled on an Owner's account, every Owner-only function is refused to that Owner. The Vault's own code (f-002) is not a sign-in second factor.
12. A user who loses a second factor resets it alone, through an emailed link valid for 10 minutes; the reset asks for the password. Mybizz never resets a user's password or second factor.

### Sign-in and sessions

13. Five failed sign-ins for one email address within 15 minutes lock sign-in for that address for 15 minutes, and the user is emailed that sign-in was locked.
14. A session ends after 30 minutes without activity; the user signs in again and returns to the same place. Sign-in is never remembered between sessions.
15. An action that needs a fresh second factor is accepted only within 5 minutes of a sign-in with password and second factor; otherwise the user signs in again first. The actions that need it are at least: Vault access, refunds above the set limit, role changes, Owner appointment, exports, payment gateway changes, price changes and a change of sign-in email (rule 24). The feature that owns each action names it in its specification.

### Managing users

16. An Owner invites, changes the role of, deactivates and reactivates any team member, another Owner included. A Manager does the same for Admin and Staff only. Only an Owner makes or removes a Manager or an Owner. Nobody changes their own role. A role change needs a fresh second factor (rule 15).
17. Nobody deactivates their own account, and the last active Owner is never deactivated or removed from the Owner role. A deactivated user cannot sign in, and every session of that user ends at once. Accounts are deactivated, never deleted; erasure of a person's personal data on request follows f-009.
18. An Owner can end every current session of any user at once.
19. An Owner can make another team member an Owner, as a co-owner or a replacement (decision 24). Owner-only functions stay refused to the new Owner until FIDO2 is enrolled (rule 11); every Owner is emailed. A departing Owner is removed by a remaining Owner. A client instance tells Mgmt of every change to its Owners at once (f-012), and Mgmt's emails about the plan and the instance go to every Owner.

### Audit trail

20. Every significant action writes one audit row: who acted (a user, the AI or the system), the user's role, the action, the record acted on, the values before and after, the time in UTC and the IP address. The significant actions are at least: sign-in, sign-out, failed sign-in, sign-in lock, second-factor reset, invitation, role change, deactivation, reactivation, ending sessions, Owner appointment and sign-in email change; and, in the features that own them, Vault access, payments, refunds, price changes, exports, payment gateway changes and setting changes. Each feature names its own in its specification.
21. An audit row never holds a password, second-factor code, key, card data, prompt or AI text; personal data appears only as row ids. No role can change or delete an audit row.
22. In a client instance, audit rows stay in the instance for 30 days and are then moved to the client's R2 bucket (f-008). Audit rows are kept for the audit log period of [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md).

### Mgmt

23. A client instance reports the time of its latest team member sign-in to Mgmt in the heartbeat as `last_active` ([[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)).

### Changing the sign-in email

24. Only the user changes the user's own sign-in email: a team member in the user's own account settings, a Customer in the portal's Account (f-025). The change needs a fresh second factor (rule 15). A single-use link valid for 24 hours goes to the new address, and the email changes only when the link is confirmed. A notice then goes to the old address with the time and what to do if the user did not make the change; every other session of the user ends. For a Customer, the linked contact's email changes with it, and an address that another contact already holds is refused (f-016 rule 8 merges the two).

## Limits

- No self sign-up, no sign-in through Google, Facebook or other outside accounts, no single sign-on, and no sign-in by emailed link alone.
- No second factor by SMS or email code.
- No "remember me": sign-in never lasts beyond one session.
- Never fewer than one active Owner.
- Mybizz never resets a user's password or second factor, and never recovers an account whose owner has lost both the second factor and the email address.
- What each screen shows to each role is set by the feature that owns the screen, not here.
- Data exports and erasure requests are f-008 and f-009.

## Depends on

- f-006: the screen language and the tooltips switch held on each user.
- f-008: moving a client instance's audit rows to the client's R2 bucket.
- f-009: the `rate_limits` table that counts failed sign-ins.
- f-012: a client instance's heartbeat and event push to Mgmt.
- f-018.2: the emails this feature sends, through Amazon SES.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (role check on every server function); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (how long audit rows are kept); [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (the last_active heartbeat).
- **Uses:** [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (demo sign-ins without a second factor); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (the contact record behind a Customer account); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (the customer portal); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (screen language and tooltips switch); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (moving audit rows to the client's storage); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (the counter of failed sign-ins); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (heartbeat and events to Mgmt); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (the emails this feature sends); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-001/tests]]](C:/dev/project-library-global/shared-features/shared-f-001/tests.md).
- **Topics:** access and roles; security.
