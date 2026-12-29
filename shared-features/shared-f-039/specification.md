---
title: "shared-f-039-specification"
updated: "2026-12-28"
doc-id: "mb-151117f7"
type: feature
tags: ["database", "payments"]
aliases: ["mb-151117f7"]
---
# shared-f-039 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Locations and stock levels

1. Settings → Stock locations lists the client's locations; the first is created at onboarding from the business address (f-004) and set as `selling_settings.default_stock_location_id`. A location is marked `is_pickup_point` to offer collection there (f-041). A location holding stock cannot be made inactive (`has_stock`); the default location cannot be made inactive.
2. A `stock_levels` row is created for each variant with `manage_stock` and each active location the first time the pair is used; a missing row means zero.
3. Products → Stock shows, per variant and location, on hand, reserved, available and incoming, filtered by location, category and low stock, and the variant's history.

### 1.2 Reservations

1. `reserve(lines, location_hint, hold_until, for_record)` runs in one `anvil.tables` transaction: for each line of a variant with `manage_stock`, it reads the `stock_levels` rows, chooses the location (rule 5), checks available ≥ quantity unless `allow_backorder`, adds a `stock_reservations` row `held` with `expires_at` = `hold_until`, and raises `reserved`. A short line fails the whole call with `out_of_stock` and the lines concerned. A transaction conflict is retried up to 3 times.
2. The checkout passes `hold_until` equal to its own session expiry: f-032 `start_checkout` `expires_at`, from `selling_settings.cart_hold_minutes` (default 31, just over the shortest Stripe allows).
3. `commit_reservations(for_record, order)`: `held` → `committed`, linking each to its order line, in the transaction that places the order. A payment that arrives after expiry re-reserves inside that transaction; if the stock is gone, the selling feature refunds in full (f-032 `refund_payment`).
4. `release_reservations(for_record)`: `held` or `committed` → `released`, lowering `reserved`: on a failed or expired payment, on a cancelled order line, and on the line leaving (1.3 step 2).
5. A team member's order placed at the counter or by phone (f-040) reserves and commits at once.
6. `release_expired_stock_holds` runs every 5 minutes and releases `held` rows past `expires_at`; `available` also leaves expired holds out when read, so a late task never blocks a sale.

### 1.3 Stock changes and history

1. `move_stock(variant, location, change, reason, ref, note)` is the only writer of `on_hand`: it adds the `stock_movements` row and changes `on_hand` in one transaction. `on_hand` below zero is refused (`negative_stock`) except by a backorder line leaving.
2. Goods leaving: a handover at the counter or a collection (f-041) writes `handed_over` with the order line; a shipment (f-042) writes `shipped` with the shipment; each releases the line's reservation in the same transaction.
3. Products → Stock → Receive records goods in (`received`), optionally lowering `incoming`; Write off records `written_off` with a required note; Transfer writes `transfer_out` and `transfer_in` in one transaction; a return accepted back to stock writes `returned` with the return.
4. Stock count: choose a location and variants, enter the counted figures, review the differences, confirm; each difference is a `count_correction`. A count started while reservations change uses the figures at confirmation.
5. CSV import of received stock or counts uses the f-038 import checks (SKU match, all-or-nothing, 5,000 rows) and is refused while f-012 `imports_paused()`.

### 1.4 Low-stock alerts

1. Each `move_stock` and `reserve` checks the variant's available stock against `low_stock_threshold` (variant, else `selling_settings.low_stock_threshold`). At or below it with `low_stock_alerted_at` empty, it sets `low_stock_alerted_at` and notifies the Owner and Managers once (notification engine); above it, it clears the field.
2. f-039 registers `low_stock` with f-005 `register_alert`, so the dashboard lists the variants at or below their threshold.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_stock`, `stock_history` | Team members | Filters, variant | Levels, movements | — |
| `receive_stock` | Team members | Variant, location, quantity, note | Movement | `invalid` |
| `write_off`, `transfer_stock`, `start_count`, `confirm_count` | Owner, Manager | As 1.3 | Movements | `negative_stock`, `invalid` |
| `save_location` | Owner, Manager | Location | Location | `has_stock` |

Server-only: `reserve`, `commit_reservations`, `release_reservations`, `move_stock`, `available(variant, location)`, the task `release_expired_stock_holds` (every 5 minutes).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `stock_locations` | Orders, collection, shipping | Settings |
| `stock_levels` | Product pages, orders, dashboard | `reserve`, `release_reservations`, `move_stock` |
| `stock_reservations` | Orders, stock screens | `reserve`, `commit_reservations`, `release_reservations` |
| `stock_movements` | History, reports | `move_stock` only |

## 4. Integrations

No outside service.

## 5. Security

- Every stock change runs on the server inside a transaction; the client never sends a stock figure to be stored, only a counted figure or a quantity with a reason.
- `stock_movements` is append-only; the role and the user are recorded on each row.
- Public pages read only available-or-not (and a "few left" hint at or below the threshold), never the counts of each location.

## 6. Text and languages

Screens, reasons and alerts in all five languages.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (first location from the business address); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (imports paused); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (checkout hold and refunds); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (reserving without selling twice); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (releasing expired holds); [[[default:anvil-docs/data-tables/csv-and-excel]]](C:/dev/project-library-global/anvil-docs/data-tables/csv-and-excel.md) (importing received stock and counts); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md).
- **Built from:** [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-039/shared-f-039-schema]]](C:/dev/project-library-global/shared-features/shared-f-039/shared-f-039-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-039/tests]]](C:/dev/project-library-global/shared-features/shared-f-039/tests.md).
- **Topics:** database; payments.
