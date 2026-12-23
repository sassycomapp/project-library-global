---
title: "shared-f-027-schema"
updated: "2026-12-23"
doc-id: "mb-ae21ae20"
---
# shared-f-027 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `theme_config`
One row: the public website's header style (Settings → Theme). Colours come from the palette (f-010).

| Column | Type | Notes |
|---|---|---|
| `header_style` | string | `standard` / `centered` / `minimal` |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | |

## `pages`
Home, About, Contact and the client's own pages.

| Column | Type | Notes |
|---|---|---|
| `page_key` | string | `home` / `about` / `contact` / `custom` |
| `name` | string | Internal name |
| `page_name` | string | Public name, shown in the menu |
| `page_title` | string | SEO title |
| `description` | string | SEO description |
| `slug` | string | Unique; the address `/p/{slug}` of a custom page |
| `components` | simpleObject | The ordered sections and their editable elements (specification 1.2) |
| `in_menu` | bool | |
| `menu_order` | number | |
| `updated_by` | link → users | |
| `is_published` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `page_views`
Page views per route per day, counted on the server (specification 1.6 step 3).

| Column | Type | Notes |
|---|---|---|
| `route` | string | The page's route, for example `/`, `/about`, `/p/our-team` |
| `date` | date | The local date |
| `views` | number | Views that day, crawlers left out |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

One row per route and date.
