---
title: "shared-f-005-schema"
updated: "2026-12-16"
doc-id: "mb-c97528a3"
---
# shared-f-005 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `daily_summary`

| Column | Type | Notes |
|---|---|---|
| `date` | date | |
| `total_revenue` | number | |
| `revenue_by_service` | simpleObject | |
| `booking_count` | number | |
| `new_contacts` | number | |
| `enquiries_by_channel` | simpleObject | |
| `answered_within` | simpleObject | Counts within 5, 15 and 60 minutes |
| `meetings_booked` | number | |
| `meetings_attended` | number | |
| `followups_sent` | number | |
| `stage_moves` | simpleObject | |
| `approvals_unedited` | number | |
| `ai_outcomes` | simpleObject | |
| `activity_by_user` | simpleObject | Actions per team member |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## `service_performance`

| Column | Type | Notes |
|---|---|---|
| `service_id` | link → services | |
| `date` | date | |
| `revenue` | number | |
| `booking_count` | number | |
| `completed_count` | number | For the completion rate |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## `practitioner_performance`

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | |
| `date` | date | |
| `revenue` | number | |
| `booking_count` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
