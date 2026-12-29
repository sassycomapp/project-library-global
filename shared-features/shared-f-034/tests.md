---
title: "shared-f-034-tests"
updated: "2026-12-28"
doc-id: "mb-49fc95d1"
type: test
tags: ["payments", "testing"]
aliases: ["mb-49fc95d1"]
---
# shared-f-034 — Acceptance tests

Shared by every product that uses f-034. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-034-AT-01 | Onboarding, country PL | Confirm | `PLN`, `ecb_daily`, `previous_working_day` fixed | 1 | LG |
| f-034-AT-02 | A confirmed tax country | Try to change it or the system currency | Refused `locked` | 1 | SC |
| f-034-AT-03 | A new service | Save its price | Stored in the system currency, excluding tax, in minor units | 2 | DM |
| f-034-AT-04 | ECB rates published | Run the fetch twice | Each rate stored once, exactly as published | 3 | DM |
| f-034-AT-05 | GBP system currency, ECB not the source; a USD invoice | Value it | HMRC monthly rate of the month of issue | 3 | BR |
| f-034-AT-06 | EUR source, a CAD to USD pair | Get the rate | Triangulated through EUR in exact decimal | 3 | BR |
| f-034-AT-07 | Mode `single`, USD, margin 3 %, rounding `ninety_nine` | Refresh prices | For a US customer (exclusive), price = system price × rate × 1.03, up to .99 | 5 | BR |
| f-034-AT-08 | System currency GBP, mode `single` EUR, rounding `ninety_nine` | A German consumer views and pays | Shown €23.99 including VAT; Checkout charges €23.99 with `tax_behavior` `inclusive` | 5 | BR |
| f-034-AT-09 | Mode `region`, a visitor from Japan | View and pay | Price in JPY with no minor unit; Checkout charges that amount | 4 | IN |
| f-034-AT-10 | Mode `region`, a country whose currency Stripe does not support | View | Price in the system currency | 4 | BR |
| f-034-AT-11 | Any Checkout | Inspect the session | Adaptive Pricing is off; amount and currency are the displayed ones | 5 | IN |
| f-034-AT-12 | The refresh ran today | Run the hourly task through the day | One refresh per local date | 5 | BR |
| f-034-AT-13 | A EUR quote for a French contact in `region` mode | Send it | `currency` EUR; every amount in cents | 6 | DM |
| f-034-AT-14 | A USD invoice | Issue it | Rate, source, `system_amount` and `tax_amount_system` locked | 7 | DM |
| f-034-AT-15 | The rate for the issue date not yet published | Issue | Refused with the retry notice; the draft stays | 7 | BR |
| f-034-AT-16 | A USD invoice paid by card | The balance transaction arrives | Received system amount stored; gain or loss equals received less locked value | 8 | DM |
| f-034-AT-17 | A EUR payment | Refund half | Refunded in EUR | 9 | LG |
| f-034-AT-18 | A Staff user | Open storefront currency settings | Not allowed | 10 | SC |
| f-034-AT-19 | No new ECB rate for 3 days | The task runs | The Owner is alerted | 3 | BR |
| f-034-AT-20 | Checkout requested with an amount altered in the browser | Pay | The server's `price_in` amount is charged | 5 | SC |
| f-034-AT-21 | System currency SEK, a sample set | Load it | Amounts are the EUR amounts × the table's SEK factor, in whole units | 1 | DM |

## Links

- **Built from:** [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-034/specification]]](C:/dev/project-library-global/shared-features/shared-f-034/specification.md).
- **Topics:** payments; testing.
