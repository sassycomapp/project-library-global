---
title: "shared-f-028-schema"
updated: "2026-12-28"
doc-id: "mb-90a2e590"
type: feature
tags: ["database", "marketing"]
aliases: ["mb-90a2e590"]
---
# shared-f-028 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `landing_pages`

| Column | Type | Notes |
|---|---|---|
| `page_id` | string | Unique id |
| `title` | string | Internal title |
| `slug` | string | Unique; public address `/landing/{slug}`; fixed after `first_published_at` |
| `page_title` | string | SEO title |
| `description` | string | SEO description |
| `template_type` | string | `lead_capture` / `event_registration` / `vsl` |
| `config` | simpleObject | The template's sections and editable elements, written by edit mode (f-027) |
| `capture_id` | link → lead_captures | The capture form of the call to action (f-020) |
| `group_session_id` | link → group_sessions | `event_registration` only (f-031) |
| `cta_route` | string | A route registered with f-027 |
| `campaign_links` | simpleObject | Saved `utm_source`, `utm_medium`, `utm_campaign` sets |
| `status` | string | `draft` / `published` |
| `published_at` | datetime | |
| `first_published_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `landing_page_metrics`
One row per landing page and day, written by f-005's summary task (specification 1.4).

| Column | Type | Notes |
|---|---|---|
| `landing_page_id` | link → landing_pages | |
| `date` | date | The local date |
| `views` | number | From f-027 `page_views` |
| `leads` | number | |
| `customers_won` | number | |
| `revenue` | number | Revenue within 90 days of the lead, system currency (specification 1.4 step 2) |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-020/shared-f-020-schema]]](C:/dev/project-library-global/shared-features/shared-f-020/shared-f-020-schema.md) (the capture form link); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (group sessions); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md).
- **Built from:** [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md).
- **Topics:** database; marketing.
