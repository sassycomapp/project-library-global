---
title: "shared-f-042-schema"
updated: "2026-12-28"
doc-id: "mb-2fad4394"
type: feature
tags: ["database", "outside services"]
aliases: ["mb-2fad4394"]
---
# shared-f-042 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## f-042.1

### `courier_connections`
The client's own Easyship account (f-042). One row. The API token is in the Vault.

| Column | Type | Notes |
|---|---|---|
| `platform` | string | `easyship` |
| `test_mode` | bool | |
| `connected` | bool | |
| `default_parcel_weight_grams` | number | Used when a variant has no weight |
| `label_format` | string | `a4_pdf` / `a6_pdf` / `4x6_pdf` |
| `connected_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### `shipments`
One parcel sent (f-042). An order may have several; collections are f-041's.

| Column | Type | Notes |
|---|---|---|
| `order_id` | link → sales_orders | |
| `location_id` | link → stock_locations | Where the parcel left from |
| `status` | string | `preparing` / `shipped` / `delivered` / `cancelled` / `lost` |
| `courier_shipment_ref` | string | Easyship's shipment id; empty for a shipment entered by hand |
| `courier_service` | string | Easyship's courier service for the label |
| `label_status` | string | `none` / `pending` / `bought`; the once-only guard on Buy label |
| `label_claimed_until` | datetime | While `pending`: when an unfinished claim may be taken again |
| `label_file_id` | link → files | The shipping label, a `files` row of `kind` `delivery` |
| `label_cost` | number | In minor units of `label_currency`; what Easyship charged the client |
| `label_currency` | string | ISO 4217 |
| `carrier_name` | string | |
| `tracking_number` | string | |
| `tracking_url` | string | From Easyship, built from the option's template, or typed |
| `tracking_status` | string | Easyship's latest tracking status |
| `last_tracking_at` | datetime | |
| `packed_by` | link → users | |
| `shipped_at` | datetime | |
| `delivered_at` | datetime | |
| `cancelled_at` | datetime | |
| `lost_at` | datetime | |
| `lost_resolution` | string | `resend` / `refund`; empty unless `lost` |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### `shipment_items`
The order lines and quantities in one shipment (f-042).

| Column | Type | Notes |
|---|---|---|
| `shipment_id` | link → shipments | |
| `order_item_id` | link → order_items | |
| `quantity` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## f-042.2

### `shipping_options`
A delivery choice offered before payment (f-042).

| Column | Type | Notes |
|---|---|---|
| `countries` | simpleObject | ISO 3166-1 alpha-2 codes the option serves; unused where a product feature filters options (specification 1.4 step 1) |
| `name` | string | Shown at checkout, e.g. `Standard delivery (2–4 days)` |
| `kind` | string | `flat` / `weight_band` / `live_rate` (Easyship's price for the parcel) / `collection` (f-041) |
| `price` | number | In minor units of the system currency, shown through f-034; `0` for free; for `live_rate`, an amount added to Easyship's price |
| `free_over_amount` | number | Optional, in the system currency; the option is free when the order's items total reaches this amount |
| `min_weight_grams` | number | For `weight_band` |
| `max_weight_grams` | number | For `weight_band` |
| `pickup_location_id` | link → stock_locations | For `collection` |
| `courier_service_code` | string | Easyship's code for a fixed courier service, e.g. Royal Mail Tracked 48 |
| `carrier_name` | string | e.g. `Royal Mail`; shown with tracking |
| `tracking_url_template` | string | e.g. `https://track.example.com/{tracking_number}` |
| `is_active` | bool | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md).
- **Built from:** [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md).
- **Topics:** database; outside services.
