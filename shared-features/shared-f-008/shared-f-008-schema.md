---
title: "shared-f-008-schema"
updated: "2026-12-28"
doc-id: "mb-98d44ed7"
type: feature
tags: ["database", "hosting"]
aliases: ["mb-98d44ed7"]
---
# shared-f-008 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `storage_runs`
One row per step of each nightly run, pre-release copy and restore.

| Column | Type | Notes |
|---|---|---|
| `run_date` | date | The business's local date |
| `kind` | string | `backup_daily` / `backup_weekly` / `pre_release` / `archive` / `history_delete` / `restore` |
| `table_name` | string | For `archive`, `history_delete` and `restore`: the table concerned |
| `status` | string | `running` / `done` / `failed` |
| `rows` | number | Rows copied, moved or restored |
| `bytes` | number | |
| `r2_key` | string | The copy's folder or the archive file |
| `error_message` | string | |
| `started_at` | datetime | |
| `finished_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `data_exports`

| Column | Type | Notes |
|---|---|---|
| `requested_by` | link → users | Empty for the exit export |
| `kind` | string | `full` / `exit` |
| `status` | string | `running` / `ready` / `failed` |
| `r2_key` | string | The zip file or the exit folder in `exports/` |
| `ready_at` | datetime | |
| `link_expires_at` | datetime | 24 hours after the last link was given |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code).
- **Built from:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md).
- **Topics:** database; hosting.
