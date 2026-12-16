---
title: "shared-f-028-schema"
updated: "2026-12-16"
doc-id: "mb-90a2e590"
---
# shared-f-028 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `landing_pages`

| Column | Type | Notes |
|---|---|---|
| `page_id` | string | Unique id |
| `title` | string | |
| `slug` | string | Unique; public address `/landing/{slug}` |
| `template_type` | string | `lead_capture` / `event_registration` / `vsl` |
| `config` | simpleObject | Template content |
| `status` | string | `draft` / `published` |
| `views_count` | number | |
| `conversions_count` | number | |
| `published_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
