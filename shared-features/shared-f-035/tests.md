---
title: "shared-f-035-tests"
updated: "2026-12-28"
doc-id: "mb-21efe78c"
type: test
tags: ["payments", "testing"]
aliases: ["mb-21efe78c"]
---
# shared-f-035 — Acceptance tests

Shared by every product that uses f-035. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-035-AT-01 | Invoices, payments and expenses | Compare every report figure with its records | Each figure equals the sum of its source rows | 1 | DM |
| f-035-AT-02 | A EUR invoice in a GBP business, paid | Run profit and loss | Income at the payment's GBP `system_amount` less tax | 2 | BR |
| f-035-AT-03 | A new expense with a phone photo | Save it | Receipt in `expenses/receipts/`; expense in the system currency | 3 | LG |
| f-035-AT-04 | A recorded expense | Void it; try to delete it | Void, left out of reports and exports; deletion impossible | 3 | BR |
| f-035-AT-05 | A month with payments, a refund, fees, expenses and an FX gain | Run profit and loss | Income, costs by category, fees, FX line and result are correct | 4 | BR |
| f-035-AT-06 | Invoices 10, 45 and 100 days past due | Run outstanding | Bands 0–30, 31–60 and over 90 with correct totals | 5 | LG |
| f-035-AT-07 | An invoice and a partial credit note in one month | Run the tax report | Tax collected = invoice tax less credit note tax; reverse-charge sales listed apart | 6 | BR |
| f-035-AT-08 | A customer with two invoices and a payment | Email a statement | PDF with opening, running and closing balance, in the customer's language | 7 | LG |
| f-035-AT-09 | A bank transfer recorded without a system amount | Open Awaiting conversion; enter the amount | Listed until entered; then `succeeded` with its gain or loss | 8 | BR |
| f-035-AT-10 | A UK client, one month | Download for Xero | ZIP with `contacts.csv`, `sales-invoices.csv`, `bank-statement.csv` and `README.txt`; headers match Xero's templates | 9 | IN |
| f-035-AT-11 | 150 invoices in a month | Download for QuickBooks | `invoices.csv` split into files of at most 100 invoices and 1,000 rows | 9 | BR |
| f-035-AT-12 | A month | Download for Wave | A blank row between invoices in `invoices.csv` | 9 | BR |
| f-035-AT-13 | A EUR payment in a GBP business | Export | The bank statement line is the GBP `system_amount` | 9 | DM |
| f-035-AT-14 | A US client | Export | Dates `MM/DD/YYYY`; elsewhere `DD/MM/YYYY` | 9 | BR |
| f-035-AT-15 | A month | Download ledger CSV | Every journal balances; invoice rows carry `exchange_rate`, payment rows `actual_rate` | 9 | DM |
| f-035-AT-16 | Sample rows, a draft, a cancelled invoice and a void expense | Export; then open the reports on screen | None of them is in the export; the screen shows the sample rows and none of the other three | 9 | DM |
| f-035-AT-17 | A refund and a currency setting change | Do both | Each writes one `financial_audit_log` row with user, role, before and after | 10 | SC |
| f-035-AT-18 | An audit row | Try to change or delete it | Impossible | 10 | SC |
| f-035-AT-19 | A Staff user; an Admin | Open Accounts; record an expense | Staff refused; the Admin records the expense but cannot open Accounts | 11 | SC |
| f-035-AT-20 | A Mybizz-Subs membership charge registered as a sales document | Export | Exported as an invoice under Stripe's invoice number | 1 | IN |
| f-035-AT-21 | A refund made 40 days ago, its audit row moved by the nightly run | The Owner opens Audit trail for that date | The row is shown, read from `financial-audit/` in the bucket | 10 | DM |
| f-035-AT-22 | An expense with its receipt, 9 years 11 months old; archived audit rows over 10 years old | Run the nightly run | The expense and its receipt are kept and open; every audit row, however old, is still in the bucket and opens in the audit trail | 12 | DM |

## Links

- **Built from:** [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md); [[[default:shared-features/shared-f-035/specification]]](C:/dev/project-library-global/shared-features/shared-f-035/specification.md).
- **Topics:** payments; testing.
