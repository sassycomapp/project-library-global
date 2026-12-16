---
title: "shared-f-030-schema"
updated: "2026-12-16"
doc-id: "mb-532cc87d"
---
# shared-f-030 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `blog_categories`

| Column | Type | Notes |
|---|---|---|
| `category_id` | string | Unique id |
| `name` | string | |
| `slug` | string | |
| `description` | string | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `blog_posts`

| Column | Type | Notes |
|---|---|---|
| `post_id` | string | Unique id |
| `title` | string | |
| `slug` | string | Unique |
| `content` | string | |
| `excerpt` | string | |
| `featured_image` | media | |
| `author_id` | link → users | |
| `category_id` | link → blog_categories | |
| `tags` | simpleObject | List of tags |
| `template` | string | `classic` / `two_column` / `full_width` |
| `pullquote` | string | |
| `video_url` | string | Empty hides the video |
| `video_type` | string | `youtube` / `vimeo` / `dailymotion` / `direct` |
| `meta_title` | string | |
| `meta_description` | string | |
| `keywords` | string | |
| `status` | string | `draft` / `scheduled` / `published` / `archived` |
| `scheduled_at` | datetime | For `scheduled` |
| `published_at` | datetime | |
| `view_count` | number | |
| `share_captions` | simpleObject | One caption per platform: `facebook`, `linkedin`, `whatsapp`, `instagram` (`spec-sm-syndication.md`) |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `blog_comments`

| Column | Type | Notes |
|---|---|---|
| `post_id` | link → blog_posts | |
| `commenter_name` | string | |
| `commenter_email` | string | |
| `comment_text` | string | |
| `status` | string | `pending` / `approved` / `spam` / `deleted`; only `approved` is public |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
