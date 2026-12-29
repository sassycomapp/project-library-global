---
title: "shared-f-013-schema"
updated: "2026-12-28"
doc-id: "mb-8676b549"
type: feature
tags: ["payments", "database"]
aliases: ["mb-8676b549"]
---
# shared-f-013 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `plan_summary`
One row, or none for an instance with no subscription, written only by Mgmt through the management endpoint's `plan_summary` action (f-012), daily and after every change; read by the Plan and billing tab. Its amounts are display text in the subscription's currency, as Paddle states them, and are not money records of the client's business ([[[default:shared-features/shared-f-013/decisions/adr-plan-summary-display-text]]](C:/dev/project-library-global/shared-features/shared-f-013/decisions/adr-plan-summary-display-text.md)).

| Column | Type | Notes |
|---|---|---|
| `plan` | string | `monthly` / `annual` |
| `enterprise` | bool | True on the Enterprise plan |
| `renews_on` | date | The next renewal date |
| `currency` | string | The subscription's currency, such as `GBP` |
| `lines` | simpleObject | The mock-up invoice's lines: label and amount text, in order |
| `total` | string | The next renewal total, before tax, as Paddle previews it |
| `pending` | simpleObject | The business names of pending referrals |
| `reserve` | number | Confirmed referral credits in reserve |
| `referral_link` | string | `https://mybizz.live/r/{code}`; empty on the monthly plan |
| `requested_change` | simpleObject | A plan change requested and not yet applied: the new plan and when it applies; empty otherwise |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## Used from other features

| Table | Column or key | Owner |
|---|---|---|
| `business_profile` | `referral_banner_in_emails`, `referral_badge_on`, `referral_popup_on` | f-004 |
| `config` | `account_state` | f-004, registered by f-012 |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (referral switches and config keys used); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (the plan_summary action that writes it).
- **Built from:** [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md).
- **Topics:** payments; database.
