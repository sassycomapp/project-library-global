---
title: "shared-f-034-schema"
updated: "2026-12-16"
doc-id: "mb-5fe76c7e"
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
