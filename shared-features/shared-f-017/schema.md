---
title: "shared-f-017-schema"
updated: "2026-12-16"
doc-id: "mb-a1afd8bb"
---
# shared-f-017 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `companies`
Business customers (f-017).

| Column | Type | Notes |
|---|---|---|
| `company_id` | string | Unique id |
| `name` | string | |
| `website` | string | |
| `phone` | string | |
| `email` | string | |
| `address` | simpleObject | |
| `tax_number` | string | |
| `industry` | string | |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `deals`
The sales pipeline (f-017).

| Column | Type | Notes |
|---|---|---|
| `deal_id` | string | Unique id |
| `title` | string | |
| `contact_id` | link → contacts | |
| `company_id` | link → companies | Optional |
| `owner_id` | link → users | The salesperson; Staff see only their own deals |
| `stage` | string | `lead` / `qualified` / `proposal` / `negotiation` / `won` / `lost` |
| `value` | number | |
| `expected_close_date` | date | |
| `quote_id` | link → quotes | Optional |
| `lost_reason` | string | For `lost` |
| `won_at` | datetime | |
| `lost_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `quotes`
Quotes (f-017).

| Column | Type | Notes |
|---|---|---|
| `quote_id` | string | Unique id |
| `quote_number` | string | `QT-{year}-{sequence}` |
| `contact_id` | link → contacts | |
| `company_id` | link → companies | Optional |
| `deal_id` | link → deals | Optional |
| `issue_date` | datetime | |
| `valid_until` | datetime | |
| `subtotal` | number | Sum of `quote_items.amount` |
| `tax_calculation_id` | string | Stripe Tax |
| `tax_amount` | number | |
| `total_amount` | number | |
| `currency` | string | The customer's currency; every amount of the quote is in this currency |
| `status` | string | `draft` / `sent` / `accepted` / `declined` / `expired` |
| `accept_token` | string | Unique; public address `/quote/{token}` |
| `accepted_at` | datetime | |
| `declined_at` | datetime | |
| `invoice_id` | link → invoice | Created on acceptance |
| `pdf_r2_key` | string | Private R2 |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `quote_items`
Quote lines.

| Column | Type | Notes |
|---|---|---|
| `quote_id` | link → quotes | |
| `service_id` | link → services | Optional |
| `item_type` | string | `service` / `physical` / `digital`; copied to the invoice line when the quote is accepted |
| `description` | string | |
| `quantity` | number | |
| `unit_price` | number | |
| `amount` | number | `quantity` × `unit_price` |
| `sort_order` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
