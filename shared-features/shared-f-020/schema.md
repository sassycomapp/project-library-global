---
title: "shared-f-020-schema"
updated: "2026-12-16"
doc-id: "mb-5ea1073a"
---
# shared-f-020 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `contact_submissions`
Enquiries: messages sent through the contact form (f-027, UF-19).

| Column | Type | Notes |
|---|---|---|
| `submission_id` | string | Unique id |
| `name` | string | |
| `email` | string | |
| `phone` | string | |
| `message` | string | Up to 1,000 characters |
| `status` | string | `new` / `responded` / `archived` |
| `auto_reply_sent` | bool | |
| `submitted_date` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `lead_captures`
Lead capture forms.

| Column | Type | Notes |
|---|---|---|
| `capture_id` | string | Unique id |
| `capture_name` | string | |
| `capture_type` | string | `lead_form` / `event_registration` / `vsl` |
| `trigger_settings` | simpleObject | |
| `form_fields` | simpleObject | |
| `offer_text` | string | |
| `status` | string | `draft` / `active` / `inactive` |
| `captures_count` | number | |
| `conversions_count` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
