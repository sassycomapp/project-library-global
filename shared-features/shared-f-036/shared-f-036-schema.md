---
title: "shared-f-036-schema"
updated: "2026-12-28"
doc-id: "mb-17943781"
type: feature
tags: ["database", "payments"]
aliases: ["mb-17943781"]
---
# shared-f-036 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `disputes`
A dispute, chargeback, Direct Debit claim or inquiry Stripe opened against a payment (specification 1.1). It links to the payment only; the sold record is found through the payment.

| Column | Type | Notes |
|---|---|---|
| `payment_id` | link → payments | The disputed payment |
| `gateway_dispute_ref` | string | Stripe's dispute id (`dp_…`), or the early fraud warning's (`issfr_…`); unique |
| `reason` | string | Stripe's reason code, or an early warning's fraud type |
| `amount` | number | Minor units of `currency` |
| `currency` | string | ISO 4217 |
| `status` | string | Stripe's status: `warning_needs_response` / `warning_under_review` / `warning_closed` / `early_warning` / `needs_response` / `under_review` / `won` / `lost` |
| `is_inquiry` | bool | True for the `warning_` statuses: no money taken |
| `evidence_due_at` | datetime | Stripe's deadline |
| `reminder_sent_at` | datetime | |
| `evidence_draft` | simpleObject | Saved evidence fields and file keys until submitted |
| `submitted_at` | datetime | |
| `handled_by` | link → users | Who submitted or accepted |
| `outcome_recorded_at` | datetime | When the books followed the outcome (specification 1.3) |
| `opened_at` | datetime | |
| `closed_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code).
- **Built from:** [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md).
- **Topics:** database; payments.
