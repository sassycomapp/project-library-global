---
title: "shared-f-019-schema"
updated: "2026-12-16"
doc-id: "mb-fffe220f"
---
# shared-f-019 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `email_campaigns`
Sequences and broadcasts (f-018).

| Column | Type | Notes |
|---|---|---|
| `campaign_id` | string | Unique id |
| `campaign_name` | string | |
| `campaign_type` | string | `sequence` / `broadcast` |
| `status` | string | `draft` / `scheduled` / `active` / `paused` / `completed` |
| `segment_id` | link → segments | Recipients; empty = all contacts not opted out |
| `from_address_id` | link → email_addresses | Sender, e.g. `marketing@` |
| `campaign_settings` | simpleObject | Emails, delays, trigger |
| `emails_sent` | number | |
| `opens` | number | |
| `clicks` | number | |
| `conversions` | number | |
| `unsubscribes` | number | |
| `revenue_generated` | number | |
| `created_at` | datetime | |
| `last_run_date` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `contact_campaigns`
Enrolment of a contact in a sequence.

| Column | Type | Notes |
|---|---|---|
| `id` | string | Unique id |
| `contact_id` | link → contacts | |
| `campaign_id` | link → email_campaigns | |
| `sequence_day` | number | |
| `status` | string | `enrolled` / `completed` / `paused` |
| `enrolled_date` | datetime | |
| `last_email_sent_date` | datetime | |
| `completed_date` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `campaign_metrics`

| Column | Type | Notes |
|---|---|---|
| `campaign_id` | link → email_campaigns | |
| `date` | date | |
| `emails_sent` | number | |
| `opens` | number | |
| `clicks` | number | |
| `conversions` | number | |
| `unsubscribes` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
