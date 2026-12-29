---
title: "shared-f-015-schema"
updated: "2026-12-28"
doc-id: "mb-562409f6"
type: feature
tags: ["database"]
aliases: ["mb-562409f6"]
---
# shared-f-015 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `sample_rows`

Every row of sample data (rule 5). Empty once the Owner clears the sample data.

| Column | Type | Notes |
|---|---|---|
| `table_name` | string | |
| `row_id` | string | The row's Anvil id |
| `created_at` | datetime | |

f-015 also uses the `config` key `sample_set` (f-004).

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (the sample_set key).
- **Built from:** [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md).
- **Topics:** database.
