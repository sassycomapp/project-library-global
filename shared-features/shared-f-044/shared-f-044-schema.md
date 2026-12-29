---
title: "shared-f-044-schema"
updated: "2026-12-28"
doc-id: "mb-b50a5d93"
type: feature
tags: ["database", "messages"]
aliases: ["mb-b50a5d93"]
---
# shared-f-044 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `webchat_sessions`
One webchat conversation on the client's website (f-044).

| Column | Type | Notes |
|---|---|---|
| `session_key_hash` | string | SHA-256 of the key held in the visitor's browser |
| `contact_id` | link → contacts | Once the visitor leaves contact details |
| `lead_id` | link → leads | |
| `origin` | string | The website domain the chat ran on |
| `language` | string | The window language |
| `voice_used` | bool | Set by f-045 |
| `team_replied_at` | datetime | First reply by a team member |
| `last_activity_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md).
- **Built from:** [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md).
- **Topics:** database; messages.
