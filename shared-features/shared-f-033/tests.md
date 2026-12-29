---
title: "shared-f-033-tests"
updated: "2026-12-28"
doc-id: "mb-b2a1b001"
type: test
tags: ["payments", "testing"]
aliases: ["mb-b2a1b001"]
---
# shared-f-033 — Acceptance tests

Shared by every product that uses f-033. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-033-AT-01 | Any instance | Search the schema and code for tax rates | No rate, threshold or nexus table exists | 1 | DM |
| f-033-AT-02 | A new service | Save it | `item_type` `service`, code `txcd_20030000` | 2 | LG |
| f-033-AT-03 | A product with a specific code chosen | Sell it | The line and the Stripe line item carry that code | 2 | IN |
| f-033-AT-04 | A Stripe account with a preset code | Sell any item | The preset code is never used | 2 | IN |
| f-033-AT-05 | A service of meeting type `at_business` | Calculate tax | The performance location is the business address | 3 | IN |
| f-033-AT-06 | A digital item | Calculate tax | The customer's address is used; no performance location | 3 | IN |
| f-033-AT-07 | An invoice issued before payment, then paid by card | Pay it | One Stripe Tax transaction (at issue) | 4 | IN |
| f-033-AT-08 | A credit note against an instance-recorded sale | Issue it | A reversal is created for its lines | 4 | IN |
| f-033-AT-09 | A company with a valid EU VAT number | Save it | Status `verified` | 5 | IN |
| f-033-AT-10 | A UK business selling a service to that company in another EU country | Issue the invoice | Stripe returns reverse charge; the invoice prints "Reverse charge" and the tax number; `reverse_charge` set | 5 | BR |
| f-033-AT-11 | A company with an `unverified` number | Issue an invoice | The number is not sent; the sale is taxed as to a consumer | 5 | SC |
| f-033-AT-12 | A Checkout session for a business customer | Open the payment page; then pay with the company's number still `pending` | No tax number field is offered; the sale is taxed as to a consumer | 5 | SC |
| f-033-AT-13 | A UK consumer visitor | View a price | Tax included, from the cache | 6 | LG |
| f-033-AT-14 | A US visitor | View a price | Tax excluded | 6 | LG |
| f-033-AT-15 | The cache refreshed today | Run the hourly task through the day | One refresh per local date | 6 | BR |
| f-033-AT-16 | Country confirmed as FR | Pay with a German billing address | The record is flagged; the Owner is alerted before fulfilment | 7 | BR |
| f-033-AT-17 | A visitor changes the display country | Pay | The charge follows the locked Checkout country, not the display | 7 | SC |
| f-033-AT-18 | A quote sent 91 days ago | Accept it | Acceptance is refused as `expired` (f-017 rules 6 and 10); no expired calculation is used | 8 | BR |
| f-033-AT-19 | Onboarding with `home_tax_registered` `yes` and no registration | Finish onboarding | Refused until an active registration exists | 9 | LG |
| f-033-AT-20 | Settings → Tax | Open it | Status, registrations and warnings are read-only; N-13 shows | 9 | LG |
| f-033-AT-21 | An issued invoice | Open its PDF | Tax label, registration number, and each line's rate and amount show | 10 | LG |
| f-033-AT-22 | Stripe Tax unreachable | Issue an invoice | `tax_failed`; the draft stays | 1 | BR |
| f-033-AT-23 | Sample rows in an instance | Run calculations and the usage figure | No sample row reaches Stripe or the figure | 1 | DM |
| f-033-AT-24 | One pair calculated 29 days ago and one 30 days ago | Run the daily refresh; then change a tax registration and run it again | First only the second pair is calculated; after the change both are | 6 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-033/specification]]](C:/dev/project-library-global/shared-features/shared-f-033/specification.md).
- **Topics:** payments; testing.
