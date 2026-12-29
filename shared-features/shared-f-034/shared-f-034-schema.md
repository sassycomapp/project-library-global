---
title: "shared-f-034-schema"
updated: "2026-12-28"
doc-id: "mb-5fe76c7e"
type: feature
tags: ["database", "payments"]
aliases: ["mb-5fe76c7e"]
---
# shared-f-034 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `exchange_rates`
Published official rates. Append-only.

| Column | Type | Notes |
|---|---|---|
| `source` | string | `hmrc_monthly` / `boc_daily` / `ecb_daily` |
| `rate_date` | date |  |
| `currency` | string | ISO 4217 |
| `rate` | string | Exactly as published |
| `fetched_at` | datetime |  |
| `created_at` | datetime |  |

## `storefront_prices`
Each item's price in a storefront currency, recalculated once per local day (specification 1.3 step 3).

| Column | Type | Notes |
|---|---|---|
| `item_type` | string | `service` / `package` / `variant` (f-038 prices each variant) / `plan` (Mybizz-Subs membership plans) |
| `item_id` | string | The item's id |
| `currency` | string | ISO 4217 |
| `tax_country` | string | ISO 3166-1 alpha-2 for an inclusive-display country; empty for exclusive |
| `tax_behavior` | string | `inclusive` / `exclusive` |
| `amount` | number | Minor units, margin and rounding applied; tax included when `inclusive` |
| `rate` | string | The rate used |
| `rate_date` | date | The rate's publication date |
| `calculated_on` | date | Local date |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md).
- **Built from:** [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md).
- **Topics:** database; payments.
