---
title: "shared-f-030-schema"
updated: "2026-12-28"
doc-id: "mb-532cc87d"
type: feature
tags: ["database", "website pages"]
aliases: ["mb-532cc87d"]
---
# shared-f-030 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `blog_categories`

| Column | Type | Notes |
|---|---|---|
| `category_id` | string | Unique id |
| `name` | string | |
| `slug` | string | Unique |
| `description` | string | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `blog_posts`

| Column | Type | Notes |
|---|---|---|
| `post_id` | string | Unique id |
| `title` | string | |
| `slug` | string | Unique; fixed after `first_published_at` |
| `content` | string | Sanitised HTML; written by the editor and edit mode |
| `excerpt` | string | |
| `featured_image` | link → files | An image of the media library (f-029) |
| `author_id` | link → users | |
| `category_id` | link → blog_categories | |
| `tags` | simpleObject | List of tags |
| `template` | string | `classic` / `two_column` / `full_width` |
| `pullquote` | string | |
| `video_url` | string | Empty hides the video (f-029) |
| `audio_url` | string | Empty hides the audio (f-029) |
| `meta_title` | string | |
| `meta_description` | string | |
| `keywords` | string | |
| `status` | string | `draft` / `scheduled` / `published` / `archived` |
| `scheduled_at` | datetime | For `scheduled` |
| `published_at` | datetime | |
| `first_published_at` | datetime | |
| `share_captions` | simpleObject | One caption per platform: `facebook`, `linkedin`, `whatsapp`, `instagram` (specification 1.4) |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `blog_comments`

| Column | Type | Notes |
|---|---|---|
| `post_id` | link → blog_posts | |
| `commenter_name` | string | |
| `commenter_email` | string | Never shown |
| `comment_text` | string | Plain text, up to 2,000 characters |
| `status` | string | `pending` / `approved` / `spam` / `deleted`; only `approved` is public |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `post_share_visits`
One row per post, platform and day (specification 1.5).

| Column | Type | Notes |
|---|---|---|
| `post_id` | link → blog_posts | |
| `platform` | string | `facebook` / `linkedin` / `whatsapp` / `instagram` / `other` |
| `date` | date | The local date |
| `visits` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md).
- **Built from:** [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md).
- **Topics:** database; website pages.
