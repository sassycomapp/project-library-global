---
title: "shared-f-039-tests"
updated: "2026-12-28"
doc-id: "mb-b567ea07"
type: test
tags: ["database", "testing"]
aliases: ["mb-b567ea07"]
---
# shared-f-039 — Acceptance tests

Shared by every product that uses f-039. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-039-AT-01 | A variant without `manage_stock` | Sell 50 | Always available; no stock rows | 1 | LG |
| f-039-AT-02 | On hand 5, reserved 2 | Read availability | 3 | 2 | LG |
| f-039-AT-03 | Available 1 | Two customers pay for it at the same moment | One reservation succeeds; the other `out_of_stock` | 3 | BR |
| f-039-AT-04 | A held reservation | Let the checkout expire | Released; available restored, even before the 5-minute task runs | 3 | BR |
| f-039-AT-05 | Hold expired, stock sold to another | The first payment arrives late | Re-reserve fails; full refund | 3 | BR |
| f-039-AT-06 | Available 0, backorder allowed | Order 2 | Reserved; the line shows awaiting stock | 2 | LG |
| f-039-AT-07 | A placed order | Hand over at the counter | On hand falls; reservation released; `handed_over` movement | 4 | LG |
| f-039-AT-08 | A placed order | Cancel | Reservation released; on hand unchanged | 4 | LG |
| f-039-AT-09 | Default location short, a second location with stock | Reserve | Taken at the second location | 5 | BR |
| f-039-AT-10 | A collection order | Reserve | Taken at the pickup location | 5 | BR |
| f-039-AT-11 | A movement | Try to edit or delete it | Refused; a new movement corrects it | 6 | DM |
| f-039-AT-12 | On hand 3 | Write off 4 | `negative_stock` | 6 | BR |
| f-039-AT-13 | A count: on hand 10, counted 8 | Confirm | One `count_correction` of −2 | 7 | DM |
| f-039-AT-14 | 5 at the shop | Transfer 2 to the store room | Shop 3, store room 2; two movements | 8 | DM |
| f-039-AT-15 | Threshold 3, available 4 | Sell 1; sell 1 more | One alert at 3; none at 2 | 9 | LG |
| f-039-AT-16 | Alert sent | Receive stock to 10; fall to 3 again | A new alert | 9 | LG |
| f-039-AT-17 | A Staff member | Receive stock; write off | Receive allowed; write off refused | 10 | SC |
| f-039-AT-18 | A location with stock | Make it inactive | `has_stock` | 1 | BR |
| f-039-AT-19 | A visitor | Open a product page | Available or not, and "few left" at the threshold; no location counts | 2 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-039/specification]]](C:/dev/project-library-global/shared-features/shared-f-039/specification.md).
- **Topics:** database; testing.
