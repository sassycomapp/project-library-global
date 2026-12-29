---
title: "shared-f-039-scope"
updated: "2026-12-28"
doc-id: "mb-c57209f0"
type: feature
tags: ["database", "payments"]
aliases: ["mb-c57209f0"]
---
# shared-f-039 — Scope

## Purpose

Counts the goods the client holds at each of its locations, so a product is never sold twice, the team knows what to reorder, and every change to stock has a reason and a history.

## Parts

- .1 Locations and stock levels
- .2 Reservations
- .3 Stock changes and history
- .4 Low-stock alerts

## Rules

1. Stock is counted per variant at each active location (shop, store room, warehouse) for every variant with `manage_stock` set. A variant without it is always available: made to order, digital or service-like goods.
2. Available stock is units on hand less units reserved. A sale never takes more than the available stock, unless the variant allows backorder; then the line shows as awaiting stock.
3. Stock is reserved for a customer while payment is made, for the checkout's hold time (31 minutes by default), and committed when the order is placed; an expired or failed payment releases it. Reserving is done in one database transaction, so the last unit is never sold twice.
4. A placed order's stock stays reserved until the goods leave: handed over, collected or shipped, when units on hand fall. A cancelled order releases it.
5. A reservation is taken at the default location when it holds enough, else at the active location with most available, and for a collection order at the pickup location.
6. Units on hand change only through a stock movement with a reason: received, shipped, handed over, returned, written off, count correction, transfer in or out. Movements are never edited or deleted; a mistake is corrected by a new movement.
7. A stock count records the counted figure per variant and writes the difference as a count correction.
8. A transfer moves units between two locations as one pair of movements.
9. When available stock falls to or below the variant's threshold (or the shop default), the Owner and Managers receive one alert, not repeated until stock rises above it.
10. The Owner and Managers manage locations, counts, receipts, write-offs and transfers; Admin and Staff view stock and record goods received.

## Limits

- No purchase orders, supplier records, stock valuation or batch and expiry tracking; `incoming` is a figure the client enters. Mybizz-FDA does not use f-039.

## Depends on

- f-005 alerts; f-001 roles; f-038 variants; f-040 orders and selling settings; f-041 collection; f-042 shipments; returns features.

## Links

- **Uses:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (alerts); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (variants); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (orders and selling settings); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md) (collection); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md) (shipments).
- **Tested by:** [[[default:shared-features/shared-f-039/tests]]](C:/dev/project-library-global/shared-features/shared-f-039/tests.md).
- **Topics:** database; payments.
