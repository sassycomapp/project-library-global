---
title: "shared-f-013-schema"
updated: "2026-12-16"
doc-id: "mb-8676b549"
---
# shared-f-013 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `plan_summary`
One row, written only by Mgmt through `/management/plan-summary` (`spec-api-specification`), daily and after every change; read by the Owner's Plan and billing page (f-013). Its amounts are display text in the subscription's currency, as Paddle states them, and are not money records of the client's business.

| Column | Type | Notes |
|---|---|---|
| `plan` | string | `monthly` / `annual` |
| `renews_on` | date | The next renewal date |
| `currency` | string | The subscription's currency, such as `GBP` |
| `lines` | simpleObject | The mock-up invoice's lines: label and amount text, in order |
| `total` | string | The next renewal total, before tax, as Paddle previews it |
| `pending` | simpleObject | The business names of pending referrals |
| `reserve` | number | Confirmed referral credits in reserve |
| `referral_link` | string | `https://mybizz.live/r/{code}`; empty on the monthly plan |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
