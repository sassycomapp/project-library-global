---
title: "shared-f-033-schema"
updated: "2026-12-28"
doc-id: "mb-9b6c3e34"
type: feature
tags: ["database", "payments"]
aliases: ["mb-9b6c3e34"]
---
# shared-f-033 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md). Tax columns on items, lines, companies and invoices belong to the tables of their own features.

## `tax_display_cache`
One nominal tax rate per customer country and tax code, for tax-included price display (specification 1.4 step 2).

| Column | Type | Notes |
|---|---|---|
| `customer_country` | string | ISO 3166-1 alpha-2 |
| `tax_code` | string | Stripe tax code |
| `rate` | string | Exact percentage as Stripe returns it |
| `calculated_on` | date | Local date of the calculation |
| `last_used_at` | datetime | Pairs unused for 30 days are not refreshed |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code).
- **Built from:** [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md).
- **Topics:** database; payments.
