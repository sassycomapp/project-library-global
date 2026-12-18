---
title: "shared-f-020-schema"
updated: "2026-12-18"
doc-id: "mb-5ea1073a"
---
# shared-f-020 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `lead_captures`
Lead capture forms (f-020.2, rule 8).

| Column | Type | Notes |
|---|---|---|
| `capture_id` | string | Unique id |
| `capture_name` | string | |
| `heading` | string | |
| `offer_text` | string | |
| `fields` | simpleObject | Optional fields asked: `phone`, `company`, `message` |
| `thank_you_text` | string | |
| `download_key` | string | Bucket key of the file to download, or empty |
| `campaign_id` | link → email_campaigns | Sequence to join (f-019), or empty |
| `status` | string | `draft` / `active` / `inactive` |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `capture_metrics`
Figures per form per day (rule 12).

| Column | Type | Notes |
|---|---|---|
| `capture_id` | link → lead_captures | Empty = the enquiry form (f-020.1) |
| `date` | date | |
| `views` | number | |
| `submissions` | number | |
| `spam_blocked` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

