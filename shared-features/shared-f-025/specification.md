---
title: "shared-f-025-specification"
updated: "2026-12-28"
doc-id: "mb-b9ffa87b"
type: feature
tags: ["screens", "access and roles", "security"]
aliases: ["mb-b9ffa87b"]
---
# shared-f-025 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Getting access

1. The confirmation email of a contact's first booking, order, payment, accepted quote or membership carries the link "Create your account" to `/portal/access`, with the email filled in, when the contact has no Customer account.
2. On `/portal/access` a person enters an email. `request_portal_access(email)` checks `check_rate("portal_access:" + client IP hash, 5, 1 hour)` (f-009); when the address belongs to a contact with at least one booking, order, payment, accepted quote or membership and no Customer account, it calls f-001 `create_customer_account(contact_id, browser_language)`, which sends the set-password link. The page always says "If this address can have an account, an email is on its way."
3. `invite_to_portal(contact_id)` (Owner, Manager, Admin) does the same from the contact record.
4. A contact with an account that is `invited` receives the set-password link again; an `active` account receives nothing new.
5. A Customer then sets a password and a second factor and signs in as f-001 sets out, and lands on My Dashboard.

### 1.2 Sections

1. At start-up each feature calls `register_portal_section(key, label_key, order, form, summary_fn)`; `summary_fn(contact)` returns the section's lines for My Dashboard, or nothing.
2. The common sections, in order: My Dashboard (f-025), My Invoices (f-032: view, download PDF, pay online), My Quotes (f-017: view, download PDF, accept or decline), My Reviews (f-024: requested and written reviews, submit, delete), Account (f-025). Product features add theirs between My Dashboard and My Invoices, as each product's architecture reference lists.
3. `get_portal_sections()` returns the registered sections for the navigation drawer; `get_portal_dashboard()` gathers every section's summary for the signed-in Customer.

### 1.3 Account

1. `get_my_account()` and `update_my_details(name, phone, address)` read and change the Customer's contact through f-016. The sign-in email is changed through f-001 `request_email_change` (f-001 specification 1.9), which also changes the contact's email. In a product with f-017 companies, `update_my_company(name, tax_number)` sets the name and tax number of the Customer's company, creating it when absent, and calls f-033 `verify_tax_number`; a business customer's tax number is entered only here or by the team, never at Checkout (f-033 specification 1.3).
2. Language: f-006 `users.language`. Password and second factor: f-001.
3. Marketing email: `set_my_marketing(on)` sets f-016 `email_opt_out`, or records consent with `source` `portal`, confirmed at once because the Customer's email is already confirmed at sign-in (f-016 rule 4).
4. Data: `request_my_data(kind)` (f-009) for a copy or erasure.

### 1.4 Contacting the business

1. "Contact us" opens the enquiry form of f-020.1 with the Customer's name and email filled in; the enquiry reaches the team as an f-048 message.

### 1.5 Ownership and states

1. Every portal function is decorated with the Customer role check and takes the contact from `users.contact_id` on the server, never from the browser; a record of another contact returns `not_found`.
2. While `account_state.public` is `closed` (f-013 specification 1.8), every portal page shows "temporarily unavailable" and every portal function returns `unavailable`.
3. Outside demo mode every section leaves out sample rows (f-015).

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `request_portal_access` | Anyone | `email`, `browser_language` | — (same answer every time) | `rate_limited` |
| `invite_to_portal` | Owner, Manager, Admin | `contact_id` | — | `not_found`, `no_email`, `already_active` |
| `get_portal_sections`, `get_portal_dashboard` | Customer | — | Sections, summaries | `unavailable` |
| `get_my_account`, `update_my_details` | Customer | Fields | Details | `invalid`, `unavailable` |
| `update_my_company` | Customer | Name, tax number | Company with `tax_number_status` | `invalid`, `unavailable` |
| `set_my_marketing` | Customer | `on` | — | `unavailable` |

Server-only: `register_portal_section` (features at start-up).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `users` (f-001) | Sign-in, `contact_id` | `create_customer_account` |
| `contacts` (f-016) | Account, ownership checks | `update_my_details`, `set_my_marketing` |
| Each section's tables | That feature's functions | That feature's functions |

## 4. Integrations

None of its own; payments open Stripe-hosted pages through the owning feature.

## 5. Security

- The Customer role check and the contact ownership check run on the server in every function (rule 7).
- Access requests answer the same for every address and are rate-limited, so the portal does not reveal who is a customer.
- Sign-in, second factor, session end after 30 minutes and lockout are f-001's, the same as for the team.

## 6. Text and languages

Every portal screen, email and message exists in English, French, German, Spanish and Italian, in the Customer's language (f-006).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (Customer role and ownership checks); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every portal server function); [[[default:security-global/threat-models/sec-insecure-direct-object-reference]]](C:/dev/project-library-global/security-global/threat-models/sec-insecure-direct-object-reference.md) (a Customer reaches only own records); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/client/navigation/routing/_index]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/_index.md) (portal page addresses); [[[default:anvil-docs/users/logging-in-using-code]]](C:/dev/project-library-global/anvil-docs/users/logging-in-using-code.md) (set password and second factor); [[[default:shared-features/shared-f-001/specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md) (account creation and email change); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits and data requests); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contact details and consent); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (My Quotes); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (the enquiry form); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md) (My Reviews); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (My Invoices); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (company tax number check); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md).
- **Built from:** [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md); [[[default:shared-features/shared-f-025/shared-f-025-schema]]](C:/dev/project-library-global/shared-features/shared-f-025/shared-f-025-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-025/tests]]](C:/dev/project-library-global/shared-features/shared-f-025/tests.md).
- **Topics:** screens; access and roles; security.
