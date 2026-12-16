---
title: "shared-f-010-schema"
updated: "2026-12-16"
doc-id: "mb-5e9557b1"
---
# shared-f-010 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `theme_config`
One row: the public website's header style (Settings → Theme). Colours come from the palette.

| Column | Type | Notes |
|---|---|---|
| `header_style` | string | |
| `updated_at` | datetime | |
| `created_at` | datetime | When the row was created |
