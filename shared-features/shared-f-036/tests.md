---
title: "shared-f-036-tests"
updated: "2026-12-28"
doc-id: "mb-e44f6d28"
type: test
tags: ["payments", "testing"]
aliases: ["mb-e44f6d28"]
---
# shared-f-036 — Acceptance tests

Shared by every product that uses f-036. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-036-AT-01 | A paid card booking in test mode | Create a test dispute | One `disputes` row linked to the payment, status `needs_response`, deadline set | 1 | IN |
| f-036-AT-02 | The same dispute event delivered twice | Process both | One row; one chargeback | 1 | BR |
| f-036-AT-03 | A test early fraud warning or inquiry | Receive it | Row with `is_inquiry` (a warning with status `early_warning`); alert sent; no chargeback | 2 | BR |
| f-036-AT-04 | A new dispute | Receive it | Owner and Managers emailed and alerted with amount, reason and deadline | 3 | LG |
| f-036-AT-05 | A dispute due in 47 hours, no response | Run the hourly task twice | One reminder | 3 | BR |
| f-036-AT-06 | A disputed order with tracking | Open the dispute | Pack holds invoice PDF, acceptance records, tracking and delivery, and messages | 4 | LG |
| f-036-AT-07 | A pack | Submit it | Files uploaded with purpose `dispute_evidence`; evidence submitted; status `under_review` | 4 | IN |
| f-036-AT-08 | A dispute open for a day | Wait without acting | Nothing is submitted or accepted automatically | 4 | SC |
| f-036-AT-09 | A 6 MB file | Add it | `file_too_large` | 4 | BR |
| f-036-AT-10 | A new dispute on a EUR payment, GBP business | Funds are withdrawn | `chargeback` row with `system_amount` and fee from the balance transaction; realised gain or loss computed | 5 | DM |
| f-036-AT-11 | A submitted dispute | Stripe closes it won | `chargeback_reversal` recorded; no credit note | 5 | DM |
| f-036-AT-12 | A dispute | Accept it | Stripe status `lost`; Credit Note for the amount; tax reversed once | 6 | BR |
| f-036-AT-13 | A sale whose tax transaction already has a reversal for the dispute | Lose the dispute | No second reversal | 6 | IN |
| f-036-AT-14 | A SEPA Direct Debit claim opened as lost | Receive it | Chargeback and Credit Note at once; no evidence step | 7 | BR |
| f-036-AT-15 | A Staff user | Open Disputes | `not_allowed` | 4, 8 | SC |
| f-036-AT-16 | Submit, accept and an outcome | Do each | Each writes one `financial_audit_log` row | 9 | SC |
| f-036-AT-17 | A lost dispute on a membership | Close it | The membership feature's `on_closed` runs | 5 | IN |
| f-036-AT-18 | A dispute with a pack | Press Submit | The response fee and its return on a win are shown; nothing is sent until confirmed | 5 | LG |
| f-036-AT-19 | Evidence files of 50 pages together | Add them | `too_many_pages` | 4 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md); [[[default:shared-features/shared-f-036/specification]]](C:/dev/project-library-global/shared-features/shared-f-036/specification.md).
- **Topics:** payments; testing.
