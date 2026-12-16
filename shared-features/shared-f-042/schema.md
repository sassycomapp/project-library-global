---
title: "shared-f-042-schema"
updated: "2026-12-16"
doc-id: "mb-2fad4394"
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
One parcel sent, or one collection handed over (f-041, f-042). An order may have several.

| Column | Type | Notes |
|---|---|---|
| `order_id` | link → sales_orders | |
| `location_id` | link → stock_locations | Where the parcel left from |
| `status` | string | `preparing` / `shipped` / `delivered` / `cancelled` |
| `courier_connection_id` | link → courier_connections | When the label was bought through a courier practitioner |
| `courier_shipment_ref` | string | The courier practitioner's shipment id |
| `label_file_id` | link → files | The shipping label |
| `label_cost` | number | In cents of the system currency; what the courier provider charged the client |
| `carrier_name` | string | |
| `tracking_number` | string | |
| `tracking_url` | string | Built from the option's template, or typed |
| `packed_by` | link → users | |
| `shipped_at` | datetime | |
| `delivered_at` | datetime | |
| `cancelled_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### `shipment_items`
The order lines and quantities in one shipment (f-041, f-042).

| Column | Type | Notes |
|---|---|---|
| `shipment_id` | link → shipments | |
| `order_item_id` | link → order_items | |
| `quantity` | number | |
| `created_at` | datetime | |

## f-042.2

### `shipping_options`
A delivery choice offered at checkout in one zone (f-041, f-042).

| Column | Type | Notes |
|---|---|---|
| `zone_id` | link → sales_zones | |
| `name` | string | Shown at checkout, e.g. `Standard delivery (2–4 days)` |
| `kind` | string | `flat` / `weight_band` / `live_rate` (the courier practitioner's price for the parcel) / `collection` |
| `price` | number | In cents of the system currency, converted for display; `0` for free; for `live_rate`, an amount added to the courier's price |
| `free_over_amount` | number | Optional, in the system currency; the option is free when the cart's items total reaches this amount |
| `min_weight_grams` | number | For `weight_band` |
| `max_weight_grams` | number | For `weight_band` |
| `pickup_location_id` | link → stock_locations | For `collection` |
| `courier_connection_id` | link → courier_connections | For a courier-practitioner option: the courier practitioner that buys the label |
| `courier_service_code` | string | The courier practitioner's code for the courier service, e.g. Royal Mail Tracked 48 |
| `carrier_name` | string | e.g. `Royal Mail`; shown with tracking |
| `tracking_url_template` | string | e.g. `https://track.example.com/{tracking_number}` |
| `is_active` | bool | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
