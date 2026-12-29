---
title: "shared-f-039-schema"
updated: "2026-12-28"
doc-id: "mb-73bf7a91"
type: feature
tags: ["database"]
aliases: ["mb-73bf7a91"]
---
# shared-f-039 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `stock_locations`
Places stock is kept: the shop, a store room, a warehouse (f-039).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `address` | simpleObject | Keys `address_line_1`, `address_line_2`, `city`, `region`, `postal_code`, `country` |
| `is_pickup_point` | bool | Customers may collect orders here |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `stock_levels`
Stock of one variant at one location (f-039). Available stock is `on_hand` − `reserved`.

| Column | Type | Notes |
|---|---|---|
| `variant_id` | link → product_variants | |
| `location_id` | link → stock_locations | One row per variant and location |
| `on_hand` | number | Units physically held |
| `reserved` | number | Units held at payment and for placed orders whose goods have not left |
| `incoming` | number | Units on order from suppliers, entered by the client |
| `low_stock_alerted_at` | datetime | When the last low-stock alert was sent; cleared when stock rises above the threshold |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `stock_reservations`
Units held for one sale line while payment is made, then for its order line (f-039).

| Column | Type | Notes |
|---|---|---|
| `variant_id` | link → product_variants | |
| `location_id` | link → stock_locations | |
| `quantity` | number | |
| `for_record` | string | The sale the hold is for, as `record_type:id` (for example the checkout's order); set on every row |
| `order_item_id` | link → order_items | Once the order is placed |
| `status` | string | `held` / `committed` / `released` |
| `expires_at` | datetime | For a `held` reservation: when the reservation is released if payment has not succeeded |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `stock_movements`
Every change to `on_hand`, with the reason for the change (f-039). The stock history of a variant.

| Column | Type | Notes |
|---|---|---|
| `variant_id` | link → product_variants | |
| `location_id` | link → stock_locations | |
| `change` | number | Positive adds stock, negative removes stock |
| `reason` | string | `received` / `shipped` / `handed_over` (taken by the customer at the counter or on collection) / `returned` / `written_off` (damaged, lost or expired stock) / `count_correction` / `transfer_in` / `transfer_out` |
| `order_item_id` | link → order_items | For `handed_over` |
| `shipment_id` | link → shipments | For `shipped` (f-042) |
| `return_id` | link → returns | For `returned` (Mybizz-Ecom returns) |
| `note` | string | |
| `user_id` | link → users | Who made the change; empty for automatic changes |
| `created_at` | datetime | |
| `updated_at` | datetime | Equal to `created_at`; movements are never changed |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md).
- **Built from:** [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md).
- **Topics:** database.
