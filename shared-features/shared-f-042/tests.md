---
title: "shared-f-042-tests"
updated: "2026-12-28"
doc-id: "mb-37359201"
type: test
tags: ["outside services", "testing"]
aliases: ["mb-37359201"]
---
# shared-f-042 — Acceptance tests

Shared by every product that uses f-042. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-042-AT-01 | No connection | Connect with a valid token and secret, fresh second factor | Stored in the Vault; Ready; webhook address shown | 1 | IN |
| f-042-AT-02 | No connection | Connect with a bad token | `token_invalid`; nothing stored | 1 | BR |
| f-042-AT-03 | Easyship not connected | Ship by hand with carrier and tracking number | Shipped; email with the typed tracking | 2 | LG |
| f-042-AT-04 | An order line of 3 | Create two shipments of 2 each | The second refused `exceeds_quantity` | 3 | BR |
| f-042-AT-05 | A shipment with a bought label | Mark shipped | Stock `shipped`; reservation released; shipped quantity raised; email with tracking link | 4 | DM |
| f-042-AT-06 | A shipment ready for a label | Two Buy label clicks at the same moment | One label bought; the other `label_in_progress` | 3 | BR |
| f-042-AT-07 | Easyship times out after creating the label | Buy label again | The existing Easyship shipment is found by `platform_order_number` and stored; no second label | 3 | BR |
| f-042-AT-08 | Last parcel of an order | Mark shipped then delivered | Order completed | 4 | LG |
| f-042-AT-09 | A shipped parcel | A signed tracking webhook reports delivery | Delivered; portal shows it | 5 | IN |
| f-042-AT-10 | Any | A webhook with a bad signature | 401; nothing processed | 5 | SC |
| f-042-AT-11 | A processed webhook | The same event again | Ignored | 5 | SC |
| f-042-AT-12 | A parcel shipped 4 days ago, no webhooks; Easyship shows it in transit | Run `check_tracking` | One `easyship_webhook` alert to the Owner | 5 | IN |
| f-042-AT-13 | Shipped 14 days ago, no delivery event | Run `check_tracking` | Marked delivered | 5 | LG |
| f-042-AT-14 | Options: flat 4.00 to GB, free over 50.00 | A GB order of 60.00 | Delivery 0.00 | 6 | BR |
| f-042-AT-15 | A live-rate option plus 1.00 | Ask for choices | Easyship's price plus 1.00, in the customer's currency | 6 | IN |
| f-042-AT-16 | Easyship unreachable | Ask for choices | Live rates hidden; other options shown | 6 | IN |
| f-042-AT-17 | A paid order with delivery | Read the Checkout and the invoice | Shipping line with tax code `txcd_92010001` | 7 | IN |
| f-042-AT-18 | A UK client posting to the US | Buy label | HS codes, origin and values sent; label stored | 8 | IN |
| f-042-AT-19 | An approved Ecom return with a prepaid label | Buy the return label | Label emailed; cost on the return | 9 | IN |
| f-042-AT-20 | A Staff member | Change delivery options | Refused; creating a shipment allowed | 10 | SC |
| f-042-AT-21 | A sample order | Buy label | No Easyship call | 1 | DM |
| f-042-AT-22 | A shipped parcel the customer did not receive | Mark lost, resend | Status `lost`; a `replacement` order of the same lines at no charge; customer emailed | 3 | LG |
| f-042-AT-23 | The only shipment of a paid order, delivered | Mark lost, refund | The lines and the delivery charge refunded with a Credit Note | 3 | DM |
| f-042-AT-24 | A shipment `preparing` | Mark lost | `invalid_transition` | 3 | BR |
| f-042-AT-25 | A Staff member | Mark lost | Refused | 10 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md); [[[default:shared-features/shared-f-042/specification]]](C:/dev/project-library-global/shared-features/shared-f-042/specification.md).
- **Topics:** outside services; testing.
