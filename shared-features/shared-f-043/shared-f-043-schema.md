---
title: "shared-f-043-schema"
updated: "2026-12-28"
doc-id: "mb-650a2ab5"
type: feature
tags: ["database", "AI and voice"]
aliases: ["mb-650a2ab5"]
---
# shared-f-043 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `faqs`
An FAQ the AI and the team may use once approved (f-043).

| Column | Type | Notes |
|---|---|---|
| `question` | string | |
| `answer` | string | At most 2,000 characters |
| `category` | string | |
| `status` | string | `draft` / `approved` / `archived` |
| `replaces_id` | link → faqs | A draft edit of an approved FAQ |
| `source` | string | `team` / `ai_assist` / `enquiry` |
| `source_message_id` | link → messages | For `enquiry` (f-048) |
| `created_by` | link → users | |
| `approved_by_id` | link → users | |
| `approved_at` | datetime | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `saved_replies`
An approved message for reuse (f-043).

| Column | Type | Notes |
|---|---|---|
| `title` | string | |
| `body` | string | At most 2,000 characters; placeholders in braces |
| `channels` | simpleObject | List of `email` / `webchat` / `whatsapp` / `sms`; empty for all |
| `category` | string | |
| `status` | string | `draft` / `approved` / `archived` |
| `replaces_id` | link → saved_replies | A draft edit of an approved reply |
| `use_count` | number | |
| `created_by` | link → users | |
| `approved_by_id` | link → users | |
| `approved_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md).
- **Built from:** [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md).
- **Topics:** database; AI and voice.
