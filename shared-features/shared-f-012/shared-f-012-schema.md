---
title: "shared-f-012-schema"
updated: "2026-12-28"
doc-id: "mb-440629ec"
type: feature
tags: ["database", "hosting"]
aliases: ["mb-440629ec"]
---
# shared-f-012 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `mgmt_outbox`
Events waiting to reach Mgmt (scope rule 5).

| Column | Type | Notes |
|---|---|---|
| `kind` | string | The event's registered name, e.g. `vault_opened`, `onboarding_completed`, `owners_changed`, `task_failed`, `error_threshold` |
| `data` | simpleObject | The event's content: row ids, counts and codes, and only where a feature names them the business name and the Owners' emails (scope rule 7) |
| `occurred_at` | datetime | |
| `attempts` | number | |
| `last_attempt_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

A row is deleted when Mgmt accepts the event, or after 7 days.

## Used from other features

| Table | Column or key | Owner |
|---|---|---|
| `config` | `account_state`, `usage_last_sent` and `import_pause` (registered by f-012) | f-004 |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (the config keys registered here).
- **Built from:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md).
- **Topics:** database; hosting.
