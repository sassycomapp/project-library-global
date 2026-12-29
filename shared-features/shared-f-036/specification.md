---
title: "shared-f-036-specification"
updated: "2026-12-28"
doc-id: "mb-8491b6e7"
type: feature
tags: ["payments", "personal data and law"]
aliases: ["mb-8491b6e7"]
---
# shared-f-036 — Specification

Rule numbers are those of `scope.md`. Stripe's events, key permissions and webhook handling are in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) sections 3.3 and 4; webhook verification and de-duplication are f-032's (specification 1.4 step 1).

## 1. Behaviour

### 1.1 Receiving disputes

1. f-032's webhook passes `charge.dispute.created`, `charge.dispute.updated`, `charge.dispute.closed` and `radar.early_fraud_warning.created` to `apply_dispute_event(event)`. An early fraud warning is not a dispute: it makes its own row with `gateway_dispute_ref` the warning's id, `status` `early_warning`, `is_inquiry` True, `reason` its `fraud_type`, the payment's amount and no deadline; it cannot be answered or accepted (`not_open`), the team may refund the payment (f-032), and the alert shows it for 30 days. For a dispute it upserts the `disputes` row by `gateway_dispute_ref`: the payment (found by the charge's PaymentIntent), `reason`, `amount` and `currency`, `status`, `evidence_due_at` and `is_inquiry` (Stripe statuses `warning_needs_response`, `warning_under_review`, `warning_closed`).
2. On creation the Owner and Managers are emailed (f-018) and a dashboard alert is raised (f-005 `register_alert("dispute_open")`) with the customer, amount, reason and deadline; the disputed record shows a dispute banner through the registered handler (1.2 step 1).
3. The task `remind_disputes` runs hourly in UTC and, once per dispute, sends the reminder when `evidence_due_at` is within 2 days and the status is still `needs_response` or `warning_needs_response`.

### 1.2 Evidence pack and response

1. `register_dispute_evidence(record_type, fn, on_closed)` is called at start-up by each feature that sells, which states its evidence in its own specification: f-031 (`booking`, specification 1.12), f-040 (`order`: items, shipping address, carrier, tracking and delivery confirmation, or collection), membership features (`membership`: plan, start, the charges and the cancellation terms). `fn(record)` returns texts and files for Stripe's evidence fields.
2. `build_evidence_pack(dispute)` gathers: the record's evidence; the invoice PDF (f-032); the acceptance records of the Terms and the Privacy Policy with versions and times (f-026); the customer's name, email and billing address; and the email messages with the customer about the sale (f-018). Finance & Reports → Disputes shows the pack beside the dispute, mapped to Stripe's evidence fields, with an editable explanation and room for added files (PDF, PNG or JPEG, together at most 4.5 MB and under 50 pages, Stripe's limits).
   A Direct Debit claim other than an ACH authorisation inquiry shows no pack and cannot be submitted (`not_open`).
3. `submit_dispute_evidence(dispute, fields, files)` (Owner, Manager) runs after a confirmation that states Stripe's further fee for a response (£20 on a UK account), returned if the dispute is won. It uploads each file to Stripe (`POST /v1/files`, purpose `dispute_evidence`) and submits the evidence (`POST /v1/disputes/{id}` with `submit=true`); a draft is saved without `submit` until then. The status follows Stripe to `under_review`.
4. `accept_dispute(dispute)` (Owner, Manager, after a confirmation) closes it at Stripe (`POST /v1/disputes/{id}/close`); Stripe marks it `lost`.
5. The submitted pack is kept in the client's private bucket (f-008 `disputes/{dispute_id}/`), deleted after 10 years with the payment records (decision 34). f-036 registers with f-009 `register_personal_data("disputes", …)` with erase mode `keep` for 10 years, its bucket function naming the pack's folder.

### 1.3 Outcomes in the books

1. When Stripe takes the funds, f-036 calls f-032 to record a `payments` row of `kind` `chargeback` linked to the original payment, with `amount` the disputed amount in the payment's currency and `system_amount` and `fee` from the dispute's balance transaction; f-035's realised gain or loss is computed as for a refund ([[[default:shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md)).
2. A won dispute records a `chargeback_reversal` from its reinstating balance transaction, with any fee Stripe returns. The response fee is recorded from its balance transaction with the chargeback, and its return on a win with the reversal.
3. A lost or accepted dispute issues f-032 `issue_credit_note` for the disputed amount against the invoice and calls f-033 `reverse_tax` for the sale's tax transaction, unless that transaction already carries a reversal for the dispute ([[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md)).
4. A dispute created already `lost` (rule 7) runs steps 1 and 3 at once.
5. Each step calls f-035 `log_financial_action` in its own transaction, and the registered handler's `on_closed(record, outcome)` lets the selling feature update its record (for example a membership paused or an order marked disputed).

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_disputes`, `get_dispute` | Owner, Manager | Filters, dispute | Disputes with pack | `not_allowed` |
| `save_dispute_draft`, `submit_dispute_evidence` | Owner, Manager | Dispute, fields, files | Dispute | `invalid`, `file_too_large`, `too_many_pages`, `not_open`, `past_deadline`, `stripe_failed` |
| `accept_dispute` | Owner, Manager | Dispute | Dispute | `not_open`, `stripe_failed` |

Server-only: `apply_dispute_event`, `register_dispute_evidence` (with `on_closed`), `build_evidence_pack`, the task `remind_disputes` (hourly).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `disputes` | Disputes screen, alerts | Webhooks, responses |
| `payments` (f-032) | The disputed payment | Chargeback and reversal rows |
| `credit_notes` (f-032) | — | Lost and accepted disputes |
| `disputes/` (f-008) | Pack history | Submission |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Stripe Disputes and Files | Status, evidence upload and submission, acceptance | `stripe_failed`; the draft stays; the deadline reminder continues |

## 5. Security

- Disputes and their packs are shown only to the Owner and Managers; packs hold personal data and are kept with the financial records (10 years, decision 34; f-009 `keep`).
- Only the server calls Stripe, with the restricted key (Disputes and Files write, [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 3.3).

## 6. Text and languages

The Disputes screen, alerts and reminders are in the reader's language; evidence text goes to Stripe as the team member writes it, and Stripe's reason codes are shown with translated labels in all five languages.

## Links

- **Governs:** [[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md) (credit notes and tax reversal); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (keeping dispute packs 10 years); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (events, key permissions and webhooks); [[[default:shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md) (chargeback gain or loss); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (calling Stripe Disputes); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (deadline reminders); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md).
- **Built from:** [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md); [[[default:shared-features/shared-f-036/shared-f-036-schema]]](C:/dev/project-library-global/shared-features/shared-f-036/shared-f-036-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-036/tests]]](C:/dev/project-library-global/shared-features/shared-f-036/tests.md).
- **Topics:** payments; personal data and law.
