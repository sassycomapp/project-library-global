---
title: "shared-f-021-schema"
updated: "2026-12-16"
doc-id: "mb-2f6d2f4f"
---
# shared-f-021 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## f-021.2

### `tasks`
Tasks (f-021).

| Column | Type | Notes |
|---|---|---|
| `task_id` | string | Unique id |
| `contact_id` | link → contacts | |
| `assigned_to` | link → users | |
| `task_title` | string | |
| `task_type` | string | `manual` / `auto` |
| `source` | string | `manual` / `automation` / `voice` / `system` |
| `due_date` | datetime | |
| `completed` | bool | |
| `completed_date` | datetime | |
| `notes` | string | |
| `auto_generated` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## f-021.3

### `automation_rules`
Automations (f-021).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `trigger_event` | string | `booking_completed` / `enquiry_received` / `invoice_overdue` / `no_booking_90_days` / `lead_captured` |
| `conditions` | simpleObject | Service, segment, tag |
| `actions` | simpleObject | List of `create_task` / `send_email` / `enrol_sequence` / `add_tag`, with settings |
| `is_active` | bool | |
| `last_run_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### `automation_runs`
Each run of an automation.

| Column | Type | Notes |
|---|---|---|
| `automation_rule_id` | link → automation_rules | |
| `trigger_reference` | string | The triggering event, e.g. `booking:{row id}`; one run per rule and reference |
| `contact_id` | link → contacts | |
| `result` | string | `success` / `skipped` / `failed` |
| `detail` | simpleObject | |
| `ran_at` | datetime | |
| `created_at` | datetime | When the row was created |
