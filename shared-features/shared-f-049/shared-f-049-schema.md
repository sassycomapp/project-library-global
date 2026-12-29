---
title: "shared-f-049-schema"
updated: "2026-12-28"
doc-id: "mb-3616406f"
type: feature
tags: ["database", "messages"]
aliases: ["mb-3616406f"]
---
# shared-f-049 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `action_queue`

| Column | Type | Values / notes |
|---|---|---|
| `item_type` | string | `approve_reply` / `urgent_enquiry` / `new_question` / `ai_error` / `ai_ceiling_reached` / `send_failed` / `channel_disconnected` / `webhook_refused` / `template_paused` / `number_quality` / `device_stale` / `voice_note_failed` / `booking_changed` / `backup_failed` (specification 1.3 step 3) |
| `dedupe_key` | string | One open item per type and key |
| `detail` | string | |
| `priority` | string | `high` / `normal` |
| `title` | string | |
| `contact_id` | link → contacts | |
| `lead_id` | link → leads | |
| `message_id` | link → messages | |
| `assigned_to_id` | link → users | |
| `status` | string | `open` / `snoozed` / `done` / `dismissed` |
| `snoozed_until` | datetime | |
| `closed_by_id` | link → users | Empty when closed by the system |
| `close_note` | string | Dismiss note or rejection reason |
| `escalated_at` | datetime | |
| `closed_at` | datetime | |
| `created_at`, `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code).
- **Built from:** [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md).
- **Topics:** database; messages.
