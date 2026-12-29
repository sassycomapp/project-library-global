---
title: "shared-f-032-tests"
updated: "2026-12-28"
doc-id: "mb-21dacbaa"
type: test
tags: ["payments", "testing"]
aliases: ["mb-21dacbaa"]
---
# shared-f-032 — Acceptance tests

Shared by every product that uses f-032. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md). The Stripe connection's own checks are in `stripe-config` and `stripe-reference`.

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-032-AT-01 | A restricted test key | Connect Stripe | The key is in the Vault only; the webhook endpoint exists; A-1 to A-7 evaluated | 1 | LG |
| f-032-AT-02 | A full-access `sk_` key | Enter it | Refused | 1 | SC |
| f-032-AT-03 | Stripe Tax pending | Open a pay page | Card payment is not offered; bank transfer and cash details show | 1 | BR |
| f-032-AT-04 | A deposit booking paid online | The payment succeeds | A Paid Invoice dated at receipt exists, `paid` | 2 | LG |
| f-032-AT-05 | A booking paid by Checkout with automatic tax | Issue its Paid Invoice | Exactly one Stripe Tax transaction exists for the sale; the invoice holds the session's tax | 7 | IN |
| f-032-AT-06 | Deposit £30 of £100 paid | Complete the booking | A Balance Invoice for £70; none when the total was paid | 2 | BR |
| f-032-AT-07 | An accepted quote | Accept it twice | Exactly one invoice from its lines, tax and currency | 2 | BR |
| f-032-AT-08 | Default terms 30 days | Issue an invoice on 1 March | Due 31 March; number `INV-{year}-{n}` follows the last | 3 | LG |
| f-032-AT-09 | An issued invoice | Try to edit its lines or cancel it | Refused; a credit note is offered | 4 | BR |
| f-032-AT-10 | An invoice due yesterday (local date), unpaid | Run the hourly task through a local day | `overdue`; one reminder; `invoice_overdue` fired once | 5 | LG |
| f-032-AT-11 | An overdue invoice | Record part of it | Stays `overdue`; paying the rest makes it `paid` | 5 | BR |
| f-032-AT-12 | A booking page | Pay by card | Checkout is embedded in the page; card details never reach the instance | 6 | SC |
| f-032-AT-13 | A counter order | Choose Card by QR and pay on a phone | The order shows Paid; Paid Invoice issued | 6 | LG |
| f-032-AT-14 | An invoice issued before payment | Pay it by card | Tax recorded once (at issue); the session had automatic tax off | 7 | IN |
| f-032-AT-15 | A Stripe payment in EUR, system GBP | The balance transaction arrives | `system_amount`, `fee` and `actual_rate` recorded; amounts in whole minor units | 8 | DM |
| f-032-AT-16 | A JPY sale | Create Checkout | `unit_amount` is not multiplied by 100 | 8 | BR |
| f-032-AT-17 | A paid £100 Stripe payment | Refund £40 | A £40 Credit Note; Stripe refund made; tax reversed as the sale was recorded | 9 | LG |
| f-032-AT-18 | A cash payment | Refund it | Recorded by hand with its Credit Note | 9 | LG |
| f-032-AT-19 | A customer without an account | Open the emailed pay link and pay | Paid; "Create your account" in the confirmation | 10 | LG |
| f-032-AT-20 | A pay link | Use it 31 times in an hour; use a changed token | `rate_limited`; `not_found` | 10 | SC |
| f-032-AT-21 | A Customer signed in | Request another customer's invoice PDF | `not_allowed` | 11 | SC |
| f-032-AT-22 | A customer with invoices asks for erasure | Run the erasure | Invoices, credit notes and payments remain, each with an end date 10 years on | 12 | DM |
| f-032-AT-23 | Test mode with test records | Switch to live | Test records stay marked test and never reach live figures or accounts | 13 | BR |
| f-032-AT-24 | The same Stripe event delivered twice | Process both | One payment row | 8 | BR |
| f-032-AT-25 | An event with a bad signature | Post it | Rejected and logged; nothing written | 8 | SC |
| f-032-AT-26 | A booking hold expired and the slot taken | The late payment completes | Refunded in full; customer and Owner told | 6 | BR |
| f-032-AT-27 | Sample invoices, outside demo mode | Run the overdue task and the usage figure; open the invoice list and the dashboard | No reminder; no sample invoice in the usage figure; the list and dashboard show the sample invoices | 5 | BR |
| f-032-AT-28 | Timezone Pacific/Auckland, 31 December 23:30 local (UTC still 31 December 10:30) and 1 January 00:30 local | Issue an invoice at each time | Numbers carry the local year of each | 3 | BR |
| f-032-AT-29 | Owner saves the bank details | Issue an invoice and open its pay page; an Admin calls `save_bank_details` | Both show the details; the Admin is refused | 1 | SC |
| f-032-AT-30 | An unpaid £100 invoice | Issue a £40 credit note, open the pay page; then credit the remaining £60 | £60 is asked; the invoice becomes `paid` and no reminder is sent | 4 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-032/specification]]](C:/dev/project-library-global/shared-features/shared-f-032/specification.md).
- **Topics:** payments; testing.
