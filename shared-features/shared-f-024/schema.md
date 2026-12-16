---
title: "shared-f-024-schema"
updated: "2026-12-16"
doc-id: "mb-6f72de3a"
---
# shared-f-024 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `reviews`
Customer reviews (f-024).

| Column | Type | Notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `booking_id` | link → bookings | |
| `practitioner_id` | link → users | |
| `service_id` | link → services | |
| `request_token` | string | Unique; public address `/review/{token}` |
| `rating` | number | `1` to `5` |
| `comment` | string | |
| `status` | string | `requested` / `awaiting_approval` / `approved` / `declined`; only `approved` can be public |
| `show_on_homepage` | bool | |
| `requested_at` | datetime | |
| `submitted_at` | datetime | |
| `approved_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `testimonials`
Testimonials typed in by the business (f-024).

| Column | Type | Notes |
|---|---|---|
| `author_name` | string | |
| `text` | string | |
| `rating` | number | `1` to `5`; optional |
| `photo` | media | Optional |
| `show_on_homepage` | bool | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

At most 10 reviews and testimonials together have `show_on_homepage` set.
