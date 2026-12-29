---
title: "shared-f-041-schema"
updated: "2026-12-28"
doc-id: "mb-97b118fa"
type: feature
tags: ["database", "media"]
aliases: ["mb-97b118fa"]
---
# shared-f-041 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md). f-041 also writes the download and handover columns of f-040's `order_items` and the `files` rows of `kind` `download`.

## `collections`
One collection of an order's goods at a pickup point (f-041). An order may have several.

| Column | Type | Notes |
|---|---|---|
| `order_id` | link → sales_orders | |
| `location_id` | link → stock_locations | A pickup point |
| `status` | string | `preparing` / `ready` / `collected` / `cancelled` |
| `ready_at` | datetime | |
| `collected_at` | datetime | |
| `handed_over_by` | link → users | |
| `checked_name` | string | The name the team member confirmed |
| `uncollected_alerted_at` | datetime | |
| `cancelled_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `collection_items`
The order lines and quantities in one collection (f-041).

| Column | Type | Notes |
|---|---|---|
| `collection_id` | link → collections | |
| `order_item_id` | link → order_items | |
| `quantity` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `download_events`
One download of a digital line (f-041). Never changed.

| Column | Type | Notes |
|---|---|---|
| `order_item_id` | link → order_items | |
| `file_id` | link → files | |
| `ip_hash` | string | SHA-256 of the address with the instance's salt |
| `user_agent` | string | First 200 characters |
| `created_at` | datetime | |
| `updated_at` | datetime | Equal to `created_at` |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-040/shared-f-040-schema]]](C:/dev/project-library-global/shared-features/shared-f-040/shared-f-040-schema.md) (the order and line tables it writes).
- **Built from:** [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md).
- **Topics:** database; media.
