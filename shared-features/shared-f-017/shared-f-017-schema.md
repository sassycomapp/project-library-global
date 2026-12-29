---
title: "shared-f-017-schema"
updated: "2026-12-28"
doc-id: "mb-a1afd8bb"
type: feature
tags: ["database", "payments"]
aliases: ["mb-a1afd8bb"]
---
# shared-f-017 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `companies`
Business customers (rule 4).

| Column | Type | Notes |
|---|---|---|
| `company_id` | string | Unique id |
| `name` | string | |
| `website` | string | |
| `phone` | string | |
| `email` | string | |
| `address` | simpleObject | |
| `tax_number` | string | Checked by Stripe (f-033 specification 1.3) |
| `tax_number_status` | string | `verified` / `pending` / `unverified` / `unavailable` (f-033) |
| `stripe_customer_id` | string | The company's Stripe Customer, holding its tax ID (f-033) |
| `industry` | string | |
| `notes` | string | One standing note |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `quotes`
Priced offers (rules 6 to 12).

| Column | Type | Notes |
|---|---|---|
| `quote_id` | string | Unique id |
| `quote_number` | string | `QT-{year}-{sequence}` |
| `contact_id` | link → contacts | |
| `company_id` | link → companies | Optional |
| `lead_id` | link → leads | Optional; the sale the quote belongs to (f-016) |
| `replaces_quote_id` | link → quotes | The quote this one revises |
| `issue_date` | date | The business's local date of sending |
| `valid_until` | date | At most 90 days after `issue_date` (rule 6) |
| `subtotal` | number | Sum of `quote_items.amount` |
| `tax_calculation_id` | string | Stripe Tax (f-033) |
| `tax_amount` | number | |
| `total_amount` | number | |
| `currency` | string | The customer's currency; every amount of the quote is in this currency |
| `status` | string | `draft` / `sent` / `accepted` / `declined` / `expired` / `superseded` |
| `accept_token` | string | 32 random bytes, URL-safe, unique; set on sending; public address `/quote/{token}` |
| `accepted_at` | datetime | |
| `declined_at` | datetime | |
| `invoice_id` | link → invoice | Created on acceptance (f-032) |
| `decline_reason` | string | Given by the customer, optional |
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
| `service_key` | string | The service's key, with no link (`adr-common-and-trade-modules` decision 2). Optional |
| `item_type` | string | `service` / `physical` / `digital`; copied to the invoice line when the quote is accepted |
| `description` | string | |
| `quantity` | number | |
| `unit_price` | number | |
| `amount` | number | `quantity` × `unit_price` |
| `tax_code` | string | Stripe tax code (f-033) |
| `tax_rate` | string | From the calculation at sending |
| `tax_amount` | number | From the calculation at sending |
| `sort_order` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md) (contacts and leads linked to); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (the invoice link); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax number and calculation columns).
- **Built from:** [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md).
- **Topics:** database; payments.
