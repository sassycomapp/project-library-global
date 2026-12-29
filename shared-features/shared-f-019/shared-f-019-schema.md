---
title: "shared-f-019-schema"
updated: "2026-12-28"
doc-id: "mb-fffe220f"
type: feature
tags: ["database", "marketing"]
aliases: ["mb-fffe220f"]
---
# shared-f-019 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `email_campaigns`
Broadcasts and sequences (rule 1).

| Column | Type | Notes |
|---|---|---|
| `campaign_id` | string | Unique id |
| `campaign_name` | string | |
| `campaign_type` | string | `sequence` / `broadcast` |
| `status` | string | `draft` / `scheduled` / `sending` / `active` / `paused` / `completed` |
| `segment_id` | link → segments | Recipients; empty = every contact |
| `from_address` | string | An address on the client's verified domain (f-018) |
| `trigger_event` | string | Sequence: a registered event |
| `exit_event` | string | Sequence: a registered event, or empty |
| `send_hour` | number | Sequence: local hour, default 9 |
| `scheduled_at` | datetime | Broadcast: send time |
| `template_key` | string | Ready-made sequence it was loaded from, or empty |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `campaign_emails`
The emails of a campaign: one for a broadcast, one per step for a sequence.

| Column | Type | Notes |
|---|---|---|
| `id` | string | Unique id |
| `campaign_id` | link → email_campaigns | |
| `step` | number | 1 for a broadcast |
| `delay_days` | number | Days after the previous step, or after enrolment for step 1 |
| `subject` | string | |
| `body_html` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## `contact_campaigns`
Enrolment of a contact in a sequence (rule 4), and each recipient of a broadcast once it starts sending (rule 1).

| Column | Type | Notes |
|---|---|---|
| `id` | string | Unique id |
| `contact_id` | link → contacts | |
| `campaign_id` | link → email_campaigns | |
| `next_step` | number | |
| `next_send_at` | datetime | |
| `occurrence_id` | string | The business event occurrence that enrolled the contact (f-021); a second enrolment in the sequence with the same occurrence is refused |
| `claimed_until` | datetime | Set while a run sends this row's email (specification 1.4 step 2) |
| `status` | string | `enrolled` / `completed` / `exited` |
| `exit_reason` | string | `exit_event` / `unsubscribed` / `suppressed` / `do_not_contact` / `no_consent` / `restricted` / `manual` |
| `enrolled_at` | datetime | |
| `last_sent_at` | datetime | |
| `ended_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `campaign_clicks`
Each click on a link in a marketing email (rules 9 and 10).

| Column | Type | Notes |
|---|---|---|
| `campaign_id` | link → email_campaigns | |
| `contact_id` | link → contacts | |
| `url` | string | |
| `clicked_at` | datetime | |
| `created_at` | datetime | When the row was created |

## `campaign_metrics`
Figures per campaign per day (rule 9).

| Column | Type | Notes |
|---|---|---|
| `campaign_id` | link → email_campaigns | |
| `date` | date | |
| `emails_sent` | number | |
| `delivered` | number | |
| `clicks` | number | |
| `unsubscribes` | number | |
| `bounces` | number | |
| `complaints` | number | |
| `conversions` | number | |
| `revenue` | number | In the business currency |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md) (contacts and segments linked to); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (the occurrence that enrolled a contact); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md).
- **Built from:** [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md).
- **Topics:** database; marketing.
