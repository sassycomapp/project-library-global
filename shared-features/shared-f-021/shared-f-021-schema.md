---
title: "shared-f-021-schema"
updated: "2026-12-28"
doc-id: "mb-2f6d2f4f"
type: feature
tags: ["database", "business"]
aliases: ["mb-2f6d2f4f"]
---
# shared-f-021 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md). Follow-up (f-021.1) owns no table: it uses `leads.followup_due_at` and `followup_count` (f-016).

## f-021.2

### `tasks`
Tasks (rule 6).

| Column | Type | Notes |
|---|---|---|
| `task_id` | string | Unique id |
| `task_title` | string | |
| `contact_id` | link → contacts | Optional |
| `lead_id` | link → leads | Optional |
| `assigned_to` | link → users | |
| `due_at` | datetime | |
| `notes` | string | |
| `source` | string | `manual` / `automation` / `voice` / `system` |
| `completed_at` | datetime | Empty while open |
| `reminded_at` | datetime | When the due reminder was sent |
| `created_by` | link → users | Empty when not created by hand |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## f-021.3

### `automation_rules`
Automation rules (rule 11).

| Column | Type | Notes |
|---|---|---|
| `rule_id` | string | Unique id |
| `name` | string | |
| `trigger_event` | string | A registered business event (rule 10) |
| `conditions` | simpleObject | `service_id`, `segment_id`, `tag` |
| `wait_days` | number | 0 = at once |
| `actions` | simpleObject | List of `create_task` / `send_email` / `enrol_sequence` / `add_tag`, with settings |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### `automation_runs`
Each run of a rule for one event (rule 15).

| Column | Type | Notes |
|---|---|---|
| `automation_rule_id` | link → automation_rules | |
| `trigger_reference` | string | `{event}:{occurrence_id}`; unique with the rule (specification 1.3 step 3) |
| `contact_id` | link → contacts | |
| `due_at` | datetime | Event time plus the rule's wait |
| `status` | string | `pending` / `running` / `success` / `skipped` / `failed` |
| `detail` | simpleObject | Each action's outcome, or the reason skipped |
| `ran_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md) (contacts and leads columns); [[[default:shared-features/shared-f-019/shared-f-019-schema]]](C:/dev/project-library-global/shared-features/shared-f-019/shared-f-019-schema.md) (sequences a rule enrols in).
- **Built from:** [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md).
- **Topics:** database; business.
