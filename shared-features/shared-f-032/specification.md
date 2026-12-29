---
title: "shared-f-032-specification"
updated: "2026-12-28"
doc-id: "mb-c1d8442d"
type: feature
tags: ["payments", "security", "personal data and law"]
aliases: ["mb-c1d8442d"]
---
# shared-f-032 — Specification

Rule numbers are those of `scope.md`. Stripe's settings, events, keys and status conditions are in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md); the Stripe sequences are in [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md). This specification states the invoicing and payment behaviour around them.

## 1. Behaviour

### 1.1 Connecting Stripe

1. Settings → Payment Gateway follows [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) 3.1, 3.2, 3.8 and 3.9: the restricted key with a fresh second factor into the Vault (f-002), the webhook endpoint created by the instance, status read from Stripe, and conditions A-1 to A-7 evaluated into `card_payment_available`.
2. The onboarding payment gateway step (f-003) is complete when A-1 to A-7 pass: the Stripe connection, settlement currency equal to the system currency, and Stripe Tax active.
3. In demo mode the instance uses the test keys Mybizz entered once in the demo's Vault (f-014 specification 1.3); an Enterprise test copy uses only test-mode keys (f-011).

4. Settings → Invoicing takes the client's bank details (Owner, fresh second factor), saved to `payment_config.bank_details` with `save_bank_details`, printed on every invoice and the pay page, and written to the audit trail.

### 1.2 Invoices

1. Finance & Reports → Invoices lists invoices by status. `save_draft_invoice` builds lines (`line_type`, `item_type` and tax code per f-033), discount, terms and notes; the `invoice_message` assist (f-022) writes the message.
2. `issue_invoice(draft)` in one transaction: takes the next number (the year in `INV-{year}` and `CN-{year}` is the local year in `business_profile.timezone` at issue), sets `invoice_date`, `issued_at`, `due_date`; calculates tax with Stripe Tax and records it as a Tax Transaction ([[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) 3.6); locks `exchange_rate`, `system_amount` and `tax_amount_system` (f-034); builds the PDF (and the XML when `customer_tax_id` is set) into private storage (f-008); creates the pay link; sets `sent` and emails it (f-018 transactional) with the PDF and the pay link.
3. `create_invoice_from_quote(quote)` issues one invoice from the quote's lines, tax and currency inside the caller's transaction (f-017 specification 1.3).
4. `issue_paid_invoice(record, payment)` issues the Paid Invoice of an advance payment, already `paid`, dated at receipt (rule 2). For a Checkout payment with automatic tax it takes the tax from the session's `total_details` and line amounts and stores the session's Stripe Tax transaction as `tax_transaction_id`, read from the Tax Association of the session's PaymentIntent (`GET /v1/tax/associations/find`, beta header `payment_intent_with_tax_api_beta=v1`); it creates no Tax Calculation or Transaction, since Stripe Tax has recorded the sale. A manual advance payment (cash or bank transfer) follows step 2's Tax Calculation and Transaction. `issue_balance_invoice(record)` issues the balance at completion only when `contract_total − settled_payments > 0`. f-031 calls them for `on_the_day` and deposit balances at completion and for `invoice` terms at booking.
5. Invoices are also made from orders (f-040) and from product features' time entries and packages, through the same `save_draft_invoice` and `issue_invoice`.
6. The task `mark_overdue_invoices` runs hourly in UTC and acts once per local date, at the business's local 02:00 or later in `business_profile.timezone`, when `config.overdue_last_run` (f-004) is not that date, then sets it: it sets `overdue` on each `sent` or `partially_paid` invoice whose due date, a local date, is before today, sends one reminder (`overdue_reminder_sent_at`) and fires `invoice_overdue` with the invoice's id as the occurrence (f-021).

| From | To | When |
|---|---|---|
| `draft` | `sent` | Issued |
| `draft` | `cancelled` | Cancelled (drafts only) |
| `sent` | `partially_paid` | Part of the total recorded |
| `sent`, `partially_paid`, `overdue` | `paid` | The amount due reaches zero (1.5 step 2). An overdue invoice part-paid stays `overdue` until then |
| `sent`, `partially_paid` | `overdue` | The due date passed |

### 1.3 Paying online

1. `start_checkout(record_type, record, lines, currency, expires_at)` creates a Checkout Session as [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) 3.3 with `ui_mode=embedded_page`, returned to the page that mounts it; a booking passes `expires_at` equal to its `hold_expires_at` (f-031 specification 1.4). A session for an already-issued invoice has automatic tax off ([[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) 3.6). So does a session for a record part-paid by a prepaid voucher: f-033 `calculate_tax` works out the tax on the full lines, the session carries one line for the amount still due, and `issue_paid_invoice` takes the tax from that calculation and records it with f-033 `record_tax`, since a voucher pays for goods and does not reduce their taxable amount.
2. The pay link `/pay/{token}` (token stored only as `pay_token_hash`) opens a page on the instance that shows the invoice or held record and mounts its current session, creating a new one when the last has expired and the record can still be paid. Calls count against `check_rate("pay:"+IP hash, 30, 1 hour)` (f-009). The page carries the f-026 acceptance box where the record is an agreement point.
3. At the counter, a hosted session's `url` is shown as a QR code ([[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) 3.4).
4. `register_checkout_handler(record_type, on_paid, on_expired)` is called at start-up by each feature that sells: f-031 (`booking`: `on_booking_paid`, release), f-040 (`order`) and product features that sell packages or memberships (f-017 registers none: a quote is paid through its invoice). On `checkout.session.completed` or `async_payment_succeeded` f-032 records the payment, issues the Paid Invoice and calls `on_paid` in one transaction; on `checkout.session.expired` or `async_payment_failed` it calls `on_expired`.
5. A payment whose record was already released is refunded in full when `on_paid` refuses it, and the customer and the Owner are told (f-031 specification 1.4 step 2).

### 1.4 Recording payments

1. Every Stripe event is verified and de-duplicated by `event.id` before any write, and its payload kept by f-008; the actions are [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 4.1.
2. `record_manual_payment(invoice, method, amount, date, system_amount)` records `bank_transfer` or `cash` (Owner, Manager, Admin). For an invoice not in the system currency, `system_amount` is the amount received in the system currency; left empty, the payment is `awaiting_conversion` until it is entered in the accounts (f-035 specification 1.3).
3. Each payment and refund calls f-016 `record_contact_payment`, which fires `payment_received` (f-021), and `add_contact_event`; the payment confirmation email carries "Create your account" while the contact has no Customer account (f-025 specification 1.1 step 1).
4. `payment_intent.succeeded` fills `system_amount`, `fee` and `actual_rate` from the balance transaction, and `charge.updated` fills them where the balance transaction was not yet there; `payout.paid` stamps `payout_id` on the payments of an automatic payout.
5. `record_voucher_payment(invoice, amount, reference)`, called by a voucher feature (Mybizz-Ecom gift cards), records a `voucher` payment at the invoice's rate, settled at once; `register_voucher(refund_fn)` lets that feature restore the balance when `refund_payment` refunds a `voucher` payment.

### 1.5 Refunds and credit notes

1. `refund_payment(payment, amount, reason)` (Owner, Manager; and f-031 by rule) issues the Credit Note for the amount, refunds through Stripe or records a manual refund, and reverses tax as [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) 3.7, in one flow; `charge.refunded` completes the Stripe side.
2. `issue_credit_note(invoice, lines, reason)` corrects an issued invoice without money moving (a post-issue discount or error), up to the invoice total less its earlier credit notes, whether or not anything is paid. An invoice's amount due is `total_amount` less all its credit notes less `amount_paid`, never below zero. The pay page, Checkout, reminders, `record_manual_payment` and f-035 use the amount due.
3. Credit notes keep the original invoice's currency, tax rates and exchange rate and are numbered `CN-{year}-{sequence}`.

### 1.6 Customer access

1. My Invoices in the portal is registered with f-025 `register_portal_section("my_invoices", …)`: each invoice with its status, PDF and Pay now; invoices due are its dashboard summary.
2. `get_invoice_pdf(invoice)` checks the Owner or Manager role, or that the invoice belongs to the signed-in Customer, then serves the PDF from private storage.

### 1.7 Figures and registrations

Each invoice, credit note and payment written while Stripe is connected in test mode has `test_mode` True; in live mode, figures, f-035 reports and exports leave those rows out.

1. `payments_for_contacts(contacts, day)` returns the succeeded payments recorded on a day for the given contacts, each with the contact's lead creation date, for f-028's summary (f-028 specification 1.4 step 2).
2. f-032 registers: its revenue figures with f-005 `register_summary`; with f-023 the screen `invoices`, filtered to unpaid (`register_voice_screen`), the payments, revenue and outstanding-invoice voice questions, the invoice voice form, the insights `revenue_comparison`, `revenue_by_service` and `revenue_progress`, as the product has them, and outstanding invoices in the briefing; with f-022 the `invoice_message` assist; with f-016 `register_contact_link` for `invoice` and `payments`; with f-009 `register_personal_data` for `invoice`, `credit_notes` and `payments` with erase mode `keep` for 10 years (the Baseline's Transactions row); with f-021 the event `invoice_overdue`; with f-012 `register_usage("card_payments", fn)`: the previous day's card payments that succeeded and that failed, as counts only.
3. Outside demo mode, the portal, the reminders, every charge and the usage figures leave out sample rows (f-015 `is_sample`). The team's lists and figures show them while sample data exists (f-015 rule 11).

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `save_draft_invoice`, `cancel_draft_invoice` | Owner, Manager | Fields | Invoice | `invalid`, `not_draft` |
| `issue_invoice` | Owner, Manager | Draft | Invoice | `invalid`, `tax_failed`, `storage_failed` |
| `record_manual_payment` | Owner, Manager, Admin | Invoice, method, amount, date, system amount | Payment | `invalid`, `overpaid` |
| `refund_payment`, `issue_credit_note` | Owner, Manager | Payment or invoice, amount, reason | Credit note | `invalid`, `exceeds_paid`, `stripe_failed` |
| `get_invoice_pdf` | Owner, Manager; the invoice's Customer | Invoice | PDF | `not_allowed` |
| `get_pay_page`, `start_pay_session` | Anyone with the link | Token | Invoice and session | `not_found`, `paid`, `card_unavailable`, `rate_limited` |
| `save_bank_details` | Owner (fresh second factor) | Bank details | — | `invalid`, `fresh_second_factor_needed` |
| `connect_stripe`, `refresh_stripe_status`, `switch_mode`, `disconnect_stripe` | Owner (fresh second factor, except `refresh_stripe_status`) | Key, mode | Status | Notices N-02 to N-09 |

Server-only: `start_checkout`, `register_checkout_handler`, `record_voucher_payment`, `register_voucher`, `create_invoice_from_quote`, `issue_paid_invoice`, `issue_balance_invoice`, `payments_for_contacts`, the webhook endpoint `/_/api/webhooks/stripe`, the tasks `mark_overdue_invoices` (hourly, once per local date), `refresh_stripe_status` (daily) and `retry_stripe_events` (every 5 minutes: processes unprocessed Stripe rows of `webhook_log`).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `payment_config`, the Vault | Availability, Checkout | Connect, status refresh |
| `invoice`, `invoice_items` | Invoices, portal, pay page, accounts (f-035) | Drafts, issue, payment status |
| `credit_notes`, `credit_note_items` | Accounts, portal | Refunds, corrections |
| `payments` | Accounts, figures, f-028 | Webhooks, manual payments, refunds |
| `webhook_log` and the payloads (f-008) | De-duplication | Webhook endpoint |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Stripe Payments, Checkout, Refunds | Card payment and refunds | Card payment stops with its notice; manual methods stay; webhooks are retried by Stripe |
| Stripe Tax | Tax calculation and recording | Issue is refused with `tax_failed`; the draft stays |

## 5. Security

- The restricted key and webhook secrets live only in the Vault ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 3.1); full-access keys are refused.
- Webhooks are verified on the raw body before any write and de-duplicated.
- Pay tokens are random, stored as a hash and rate-limited; PDFs are served only after the role or ownership check.
- All money arithmetic is on the server in `Decimal` with exact minor units.
- Every issue, payment, refund, credit note and payment setting change calls f-035 `log_financial_action` in its own transaction.

## 6. Text and languages

Invoices, credit notes, the pay page and payment emails are in the customer's own language when the customer has an account, else in the business language (decision 26); the business's own texts on them are in the business language.

## Links

- **Governs:** [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md) (payment and tax behaviour); [[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md) (issued invoices never change); [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (exact money and repeat webhooks); [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (keys only in the Vault); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (usage figures); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (Stripe settings, events and conditions); [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (Stripe call sequences); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the Stripe webhook endpoint); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (issuing invoices in one transaction); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (marking overdue invoices); [[[default:anvil-docs/other-concepts/creating-pdf-files/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/creating-pdf-files/quickstart.md) (invoice and credit note PDFs); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md); [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md).
- **Built from:** [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-032/shared-f-032-schema]]](C:/dev/project-library-global/shared-features/shared-f-032/shared-f-032-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-032/tests]]](C:/dev/project-library-global/shared-features/shared-f-032/tests.md).
- **Topics:** payments; security; personal data and law.
