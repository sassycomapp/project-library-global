---
title: "shared-f-017-specification"
updated: "2026-12-28"
doc-id: "mb-07340b6f"
type: feature
tags: ["payments", "contacts", "database"]
aliases: ["mb-07340b6f"]
---
# shared-f-017 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The sales board

1. `get_sales_board(filters)` returns f-016's open leads grouped by stage, with each stage's count and total `value` in the system currency, and the same leads as a list; Staff receive only leads assigned to them. Filters: assignee, company, expected close month, source.
2. Moving a card calls f-016's `move_lead_stage`; moving to `lost_not_fit` asks for the reason, stored in `leads.lost_reason`. `set_lead_value(lead_id, value, expected_close_date, company_id)` sets the sales fields.

### 1.2 Companies

1. `save_company` creates or edits a company; `set_contact_company(contact_id, company_id)` links a contact.
2. `get_company(company_id)` returns the company with its contacts, leads, quotes and invoices. An invoice links to a company when its contact's `company_id` is that company, or when a quote of the company has it as `invoice_id`.
3. `delete_company` refuses with `has_links` while any contact, lead, quote or invoice links to it.

### 1.3 Quotes

1. `save_quote` saves a `draft` with its lines; each line's `amount` is `quantity` × `unit_price`, `subtotal` their sum. Tax is calculated by f-033 when the quote is sent, and `total_amount` is `subtotal` plus `tax_amount`. `currency` is the contact's or company's customer currency (f-034); every amount is in it.
2. `send_quote(quote_id)` gives a draft its number with f-004's `next_sequence("quote_sequence")`, sets `issue_date` (the business's local date) and `valid_until` (`issue_date` plus `quote_valid_days` unless set; refused with `validity_too_long` when more than 90 days after `issue_date`, the life of a Stripe Tax calculation), creates `accept_token` (32 random bytes, URL-safe), writes the PDF to the private bucket (`pdf_r2_key`), emails it with the link `/quote/{token}` (f-018), sets `sent`, moves a linked lead to `proposal_quote` when its stage is `new_enquiry`, `responded` or `meeting_booked`, and calls f-016's `add_contact_event` with type `quote`.
3. `revise_quote(quote_id)` copies a sent quote into a new draft linked by `replaces_quote_id`; when the new quote is sent, the old one becomes `superseded`.
4. The page `/quote/{token}` shows the quote laid out like its PDF, with the links to whichever of the client's Terms and Conditions and Privacy Policy is published (f-026 rule 7). It answers a superseded quote with "A newer quote has been sent", and an expired or unknown one without detail. Calls to it count against `ip:{address}` (f-009).
5. `accept_quote(token, acceptances)` runs in one transaction: it calls f-026 `record_acceptance`, and refuses with `acceptance_needed` when a policy is published and its box is not ticked; when the quote is `sent` and not past `valid_until` by the business's local date, it sets `accepted` and `accepted_at`, creates the invoice from the quote's lines, tax and currency (f-032 `create_invoice_from_quote`), sets `invoice_id`, moves a linked lead to `won`, records the acceptance with the network address in the audit trail, and adds a timeline event; it then emails the invoice with its payment link and notifies the lead's assignee, or the Owner. When the quote is already `accepted`, it returns the same invoice and changes nothing.
6. `decline_quote(token, reason)` sets `declined`, notifies as above, and leaves the lead's stage unchanged.
7. The portal's My Quotes lists the signed-in Customer's sent, accepted and declined quotes and calls the same functions; f-017 registers it at start-up with f-025 `register_portal_section`, with open quotes as its dashboard summary ([[[default:shared-features/shared-f-025/specification]]](C:/dev/project-library-global/shared-features/shared-f-025/specification.md) 1.2).
8. The hourly task `expire_quotes`, run in UTC, sets `expired` on every `sent` quote whose `valid_until` is before the business's local date.

### 1.4 Personal data

f-017 registers with f-009: `quotes` and `quote_items` (`keep` for 10 years when `accepted`, the Baseline's Accepted quotes row; `delete` otherwise); `companies`, found through the person's contacts (`anonymise` when the erased person is the company's only contact: `email`, `phone`, `address` and `notes` emptied; `name` emptied too unless an invoice links to the company). An access request includes the person's company.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_sales_board` | Team member (Staff: own leads) | Filters | Stages with counts, totals and leads | `not_allowed` |
| `set_lead_value` | Owner, Manager, Admin; Staff own leads | `lead_id`, value, date, company | — | `not_allowed`, `field_invalid` |
| `save_company`, `set_contact_company` | Owner, Manager, Admin | Fields | The company | `not_allowed`, `field_invalid` |
| `get_company` | Owner, Manager, Admin | `company_id` | Company and links | `not_allowed`, `not_found` |
| `delete_company` | Owner, Manager | `company_id` | — | `not_allowed`, `has_links` |
| `save_quote`, `send_quote`, `revise_quote` | Owner, Manager, Admin; Staff for own leads | Quote and lines | The quote | `not_allowed`, `not_draft`, `no_lines`, `tax_failed`, `validity_too_long` |
| `accept_quote`, `decline_quote` | Anyone with the token; Customer in the portal | `token`; for `accept_quote`, the acceptances | Invoice payment link, or — | `acceptance_needed`, `not_found`, `expired`, `superseded`, `rate_limited` |
| `list_my_quotes`, `get_quote`, `download_quote_pdf` | Customer: own quotes; `get_quote` and `download_quote_pdf` also anyone with the token | `quote_id` or `token` | The quotes, the quote or its PDF | `not_allowed`, `not_found`, `expired`, `superseded`, `rate_limited` |

Server-only: `expire_quotes` (scheduled, hourly in UTC). At start-up f-017 registers the `quote_text` assist with f-022 `register_assist` on the quote editor ([[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) 1.2), and the quote voice form and the lead-sources insight with f-023 `register_voice_form` and `register_insight` ([[[default:shared-features/shared-f-023/specification]]](C:/dev/project-library-global/shared-features/shared-f-023/specification.md) 1.5, 1.6).

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `leads` (f-016): `value`, `expected_close_date`, `company_id`, `lost_reason` | `get_sales_board` | `set_lead_value`, `move_lead_stage` |
| `companies` | `get_company` | `save_company`, `delete_company` |
| `contacts` (f-016): `company_id` | `get_company` | `set_contact_company` |
| `quotes`, `quote_items` | Every quote function | `save_quote`, `send_quote`, `revise_quote`, `accept_quote`, `decline_quote`, `expire_quotes` |
| `invoice` (f-032) | `get_company` | `accept_quote` through f-032 |
| `config`: `quote_sequence`, `quote_valid_days` (f-004) | `send_quote` | `send_quote` |

## 4. Integrations

Stripe Tax through f-033; email through f-018.

## 5. Security

- The accept link carries an unguessable token; the page shows nothing for an unknown token and is rate limited.
- `accept_quote` is idempotent and transactional, so one quote never yields two invoices.
- Staff reach only their own leads and quotes, checked on the server.
- Companies are registered as personal data with f-009 (1.4).
- Quote PDFs are in the client's private bucket and served by short signed links.

## 6. Text and languages

Every screen text, the quote PDF, the accept page and the quote emails exist in English, French, German, Spanish and Italian; a quote's PDF and emails are in the contact's language (f-006).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions, roles and public links); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-insecure-direct-object-reference]]](C:/dev/project-library-global/security-global/threat-models/sec-insecure-direct-object-reference.md) (the private quote link); [[[default:security-global/threat-models/sec-business-logic-race-conditions]]](C:/dev/project-library-global/security-global/threat-models/sec-business-logic-race-conditions.md) (one quote, one invoice); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (quote retention); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/client/navigation/routing/_index]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/_index.md) (the public quote address); [[[default:anvil-docs/other-concepts/creating-pdf-files/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/creating-pdf-files/quickstart.md) (the quote PDF); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (acceptance in one transaction); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (expiring quotes hourly); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (number sequence); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (leads and timeline); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (the portal section); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (acceptance record); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (invoice creation); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax calculation); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (the customer's currency); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-017/shared-f-017-schema]]](C:/dev/project-library-global/shared-features/shared-f-017/shared-f-017-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-017/tests]]](C:/dev/project-library-global/shared-features/shared-f-017/tests.md).
- **Topics:** payments; contacts; database.
