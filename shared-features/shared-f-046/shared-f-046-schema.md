---
title: "shared-f-046-schema"
updated: "2026-12-28"
doc-id: "mb-ab3b1362"
type: feature
tags: ["database", "messages"]
aliases: ["mb-ab3b1362"]
---
# shared-f-046 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `whatsapp_templates`
One of Mybizz's WhatsApp templates in one language, as submitted to the client's account (f-046).

| Column | Type | Notes |
|---|---|---|
| `template_key` | string | `reply_waiting` / `enquiry_follow_up` / `booking_confirmation` / `booking_reminder` |
| `language` | string | `en` / `fr` / `de` / `es` / `it` |
| `meta_template_id` | string | |
| `category` | string | As Meta records it; `utility` when submitted |
| `status` | string | `pending` / `approved` / `rejected` / `paused` / `disabled` |
| `status_reason` | string | Meta's reason, when given |
| `submitted_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code).
- **Built from:** [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md).
- **Topics:** database; messages.
