---
title: "shared-f-035-schema"
updated: "2026-12-28"
doc-id: "mb-f24d6b7c"
type: feature
tags: ["database", "payments", "reports"]
aliases: ["mb-f24d6b7c"]
---
# shared-f-035 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `financial_audit_log`
Append-only trail of financial actions (specification 1.5); rows older than 30 days move to the client's private bucket (f-008).

| Column | Type | Notes |
|---|---|---|
| `actor_id` | link → users | Empty for the system |
| `role` | string |  |
| `entity` | string | Table name |
| `entity_id` | string |  |
| `action` | string |  |
| `before_state` | simpleObject |  |
| `after_state` | simpleObject |  |
| `created_at` | datetime |  |

## `expenses`
Expenses of the business (f-035).

| Column | Type | Notes |
|---|---|---|
| `expense_id` | string | Unique id |
| `expense_date` | date | |
| `supplier` | string | |
| `category_id` | link → expense_categories | |
| `description` | string | |
| `amount` | number | Total paid, tax included |
| `tax_amount` | number | Tax included in `amount`; `0` when none |
| `currency` | string | The system currency |
| `payment_method` | string | `card` / `bank_transfer` / `cash` / `other` |
| `receipt_r2_key` | string | The receipt image or PDF in the client's private bucket (`expenses/receipts/`) |
| `status` | string | `recorded` / `void`; a void expense is left out of every report and export |
| `recorded_by` | link → users | |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `expense_categories`
Expense categories, seeded with common categories and editable.

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `description` | string | |
| `is_active` | bool | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md).
- **Built from:** [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md).
- **Topics:** database; payments; reports.
