---
title: "shared-f-040-tests"
updated: "2026-12-28"
doc-id: "mb-0a22ea21"
type: test
tags: ["payments", "testing"]
aliases: ["mb-0a22ea21"]
---
# shared-f-040 — Acceptance tests

Shared by every product that uses f-040. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-040-AT-01 | A counter order | Add a product, a service and a package | One order, three lines, each with its own tax code | 1 | LG |
| f-040-AT-02 | A placed order | Change the product's price and title | The order's line is unchanged | 2 | DM |
| f-040-AT-03 | A completed order | Try to change its status | `invalid_transition` | 3 | BR |
| f-040-AT-04 | A team draft | Leave it a day | No stock held | 3 | BR |
| f-040-AT-05 | A visitor buys a product for collection | Pay by Checkout | Order placed on the webhook; number `ORD-{year}-n`; stock committed; Paid Invoice; contact created; confirmation email | 4 | IN |
| f-040-AT-06 | An online draft | Let the Checkout expire | Draft cancelled; stock released | 4 | BR |
| f-040-AT-07 | The hold expired and the last unit sold elsewhere | The first payment arrives | Order cancelled; full refund; customer and Owner emailed | 4 | BR |
| f-040-AT-08 | A counter order | Card by QR; the customer pays on the phone | The screen shows Paid; lines handed over; order completed | 5 | IN |
| f-040-AT-09 | A counter QR order with a physical line | Let the QR expire unpaid | On hand unchanged; hold released; draft cancelled | 5 | BR |
| f-040-AT-10 | A counter order | Pay in cash, recorded by Staff | Payment recorded; invoice issued with tax recorded once | 5 | LG |
| f-040-AT-11 | A trade contact allowed pay on invoice | Place an order on invoice | Invoice issued with the contact's terms; `unpaid` until paid | 5 | LG |
| f-040-AT-12 | A visitor in France, a UK client | Buy | The order in euros with the `price_in` amounts and tax behaviour | 6 | IN |
| f-040-AT-13 | A Checkout order | Read Stripe Tax | One transaction only; none from the invoice | 6 | IN |
| f-040-AT-14 | A paid order | Refund half | Credit Note for half; `partially_refunded`; tax reversed in proportion | 7 | DM |
| f-040-AT-15 | A paid order, goods not left | Cancel | Stock released; full refund; customer emailed | 8 | BR |
| f-040-AT-16 | An order with goods handed over | Cancel | `goods_left` | 8 | BR |
| f-040-AT-17 | An order with a digital line and a collected line | Collect | Completed | 9 | LG |
| f-040-AT-18 | A contact without a Customer account | Place an order | The email carries "Create your account" | 10 | LG |
| f-040-AT-19 | A Customer with two orders; another contact's order id | Open My Orders; request the other order | Own orders shown; the other refused | 10 | SC |
| f-040-AT-20 | A Staff member | Refund an order | Refused | 11 | SC |
| f-040-AT-21 | A crafted request with a lower price | Start a checkout | The server price is charged | 6 | SC |
| f-040-AT-22 | A UK consumer's delivered order | Withdraw within 14 days | Withdrawal recorded; refund after return within f-037's deadline | 8 | BR |
| f-040-AT-23 | A disputed order | Build the evidence pack | Lines, addresses and the handover or tracking record included | 7 | IN |
| f-040-AT-24 | 21 checkouts from one address in an hour | Start another | `rate_limited` | 4 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-040/specification]]](C:/dev/project-library-global/shared-features/shared-f-040/specification.md).
- **Topics:** payments; testing.
