---
title: "shared-f-005-schema"
updated: "2026-12-28"
doc-id: "mb-c97528a3"
type: feature
tags: ["database", "reports"]
aliases: ["mb-c97528a3"]
---
# shared-f-005 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `daily_summary`
One row per day, by the business's time zone. Each figure column is written by the registered summary function of the feature marked beside it (scope rule 3); a product that does not use that feature leaves the column empty.

| Column | Type | Notes |
|---|---|---|
| `date` | date | Unique |
| `total_revenue` | number | Payments received less refunds, excluding tax, in cents of the system currency (f-032) |
| `booking_count` | number | Bookings made that day (f-031) |
| `meetings_attended` | number | Bookings that day marked completed (f-031) |
| `meetings_no_show` | number | Bookings that day marked no-show (f-031) |
| `new_contacts` | number | (f-016) |
| `stage_moves` | simpleObject | Contacts moved, per stage reached (f-016) |
| `enquiries_by_channel` | simpleObject | (f-048) |
| `answered_within` | simpleObject | Counts within 5, 15 and 60 minutes (f-048) |
| `followups_sent` | number | (f-021.1) |
| `website_views` | number | Public website views that day, crawlers left out (f-027) |
| `approvals_total` | number | Drafts approved (f-049) |
| `approvals_unedited` | number | Drafts approved without major edit (f-049) |
| `ai_outcomes` | simpleObject | Successes and failures, per reason (f-022.1, f-022.2) |
| `errors` | simpleObject | Channel and backup errors, per source (f-008, f-044 to f-047) |
| `activity_by_user` | simpleObject | Actions per team member (f-001) |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## `dashboard_alerts`
One open row per alert key.

| Column | Type | Notes |
|---|---|---|
| `key` | string | A key of specification 1.3 |
| `status` | string | `open` / `dismissed` / `closed` |
| `records` | simpleObject | Table name and row ids concerned |
| `count` | number | |
| `dismissed_by` | link → users | |
| `dismissed_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `report_schedules`

| Column | Type | Notes |
|---|---|---|
| `user` | link → users | The only recipient |
| `view` | string | A key of specification 1.4 |
| `frequency` | string | `daily` / `weekly` / `monthly` |
| `last_sent_at` | datetime | |
| `active` | bool | False when cancelled or the user is deactivated |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table); [[[default:adr-global/adr-data-access-patterns]]](C:/dev/project-library-global/adr-global/adr-data-access-patterns.md) (summary rows keyed by their period).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contact figures); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (booking figures); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (revenue figures); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (enquiry figures); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md).
- **Built from:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md).
- **Topics:** database; reports.
