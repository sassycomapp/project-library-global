---
title: "shared-f-015-schema"
updated: "2026-12-16"
doc-id: "mb-562409f6"
---
# shared-f-015 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `sample_rows`
Every row of sample data (`spec-ai-implementation.md`, Sample Data). Empty once the Owner clears the sample data.

| Column | Type | Notes |
|---|---|---|
| `table_name` | string | |
| `row_id` | string | The row's Anvil id |
| `created_at` | datetime | |
