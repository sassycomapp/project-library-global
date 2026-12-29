---
title: "shared-f-024-schema"
updated: "2026-12-28"
doc-id: "mb-6f72de3a"
type: feature
tags: ["database", "website pages"]
aliases: ["mb-6f72de3a"]
---
# shared-f-024 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `reviews`
Customer reviews (f-024.1).

| Column | Type | Notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `trigger_reference` | string | Unique; `{event}:{occurrence_id}` (specification 1.1 step 2) |
| `related_type` | string | `booking` / `membership` / `order` |
| `related_id` | string | The row the review is about |
| `subject` | string | The service, class or product name at the time |
| `team_member_id` | link → users | Optional; who delivered the service |
| `token_hash` | string | SHA-256 of the review link's token; cleared once used |
| `token_expires_at` | datetime | |
| `rating` | number | `1` to `5` |
| `comment` | string | Up to 2,000 characters |
| `language` | string | The language the review was written in |
| `status` | string | `requested` / `not_sent` / `awaiting_approval` / `approved` / `declined`; only `approved` can be public |
| `show_on_homepage` | bool | |
| `homepage_order` | number | |
| `request_due_at` | datetime | |
| `requested_at` | datetime | |
| `submitted_at` | datetime | |
| `approved_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `testimonials`
Testimonials typed in by the business (f-024.2).

| Column | Type | Notes |
|---|---|---|
| `author_name` | string | |
| `text` | string | |
| `rating` | number | `1` to `5`; optional |
| `photo` | media | Optional |
| `show_on_homepage` | bool | |
| `homepage_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

At most 10 reviews and testimonials together have `show_on_homepage` set.

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md) (the contacts link).
- **Built from:** [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md).
- **Topics:** database; website pages.
