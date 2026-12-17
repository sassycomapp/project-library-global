---
title: "shared-f-027-schema"
updated: "2026-12-17"
doc-id: "mb-ae21ae20"
---
# shared-f-027 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `theme_config`
One row: the public website's header style (Settings → Theme). Colours come from the palette (f-010).

| Column | Type | Notes |
|---|---|---|
| `header_style` | string | `standard` / `centered` / `minimal` |
| `updated_at` | datetime | |
| `created_at` | datetime | When the row was created |

## `pages`
Website pages (About, Contact and the others managed under Content & Website → Pages).

| Column | Type | Notes |
|---|---|---|
| `name` | string | Internal name |
| `page_name` | string | Public name |
| `page_title` | string | SEO title |
| `slug` | string | |
| `components` | simpleObject | Page content, one entry per editable element, keyed by element id; written by edit mode (f-027) |
| `updated_by` | link → users | |
| `is_published` | bool | |
| `view_count` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
