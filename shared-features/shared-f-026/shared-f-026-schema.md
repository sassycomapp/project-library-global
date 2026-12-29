---
title: "shared-f-026-schema"
updated: "2026-12-28"
doc-id: "mb-47f5c1d4"
type: feature
tags: ["database", "personal data and law"]
aliases: ["mb-47f5c1d4"]
---
# shared-f-026 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## f-026.1

### `policies`
One row per policy of the client.

| Column | Type | Notes |
|---|---|---|
| `policy_key` | string | `privacy` / `terms` / `cookies` / a product's own key (`returns`, `delivery`) / `custom`; unique except `custom` |
| `name` | string | Shown as the page title |
| `slug` | string | Unique; the page address `/legal/{slug}` |
| `version` | number | `0` until first published; raised by one at each publish |
| `published_html` | string | The text of the published version, shown on the public page |
| `published_at` | datetime | |
| `values_hash` | string | SHA-256 of the placeholder values at the last publish (specification 1.2 step 5) |
| `is_published` | bool | The page and its links show |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### `policy_clauses`
The client's own clauses.

| Column | Type | Notes |
|---|---|---|
| `policy_id` | link → policies | |
| `category` | string | |
| `title` | string | |
| `text` | string | Plain text |
| `sort_order` | number | |
| `is_active` | bool | Included at the next publish |
| `feature_key` | string | `maps` / `video` / `payments` / `webchat` for a cookie clause about that feature; empty otherwise |
| `library_key` | string | The suggestion it was copied from; empty for the client's own clause |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### `clause_library`
Mybizz's suggested clauses; shipped with each release, read-only to every role.

| Column | Type | Notes |
|---|---|---|
| `library_key` | string | Unique |
| `policy_key` | string | The policy the suggestion belongs to |
| `category` | string | |
| `title` | simpleObject | One text per language: `en`, `fr`, `de`, `es`, `it` |
| `text` | simpleObject | One text per language, with placeholders such as `{business_name}` |
| `feature_key` | string | As in `policy_clauses` |
| `sort_order` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## f-026.3

### `consents`
Every acceptance, every notice shown on a form and every cookie choice. The last 30 days stay here; older rows are moved to the private bucket nightly.

| Column | Type | Notes |
|---|---|---|
| `consent_id` | string | A random record number; for a cookie record, the same as in the visitor's `mb_consent` cookie |
| `policy_key` | string | The policy concerned: `cookies` / `privacy` / `terms` / `renewal_terms`, `early_start`, `early_access` (f-037; `policy_version` 0) / another key |
| `choice` | string | `accepted` / `refused` / `item:{service}` / `shown` |
| `policy_version` | number | The version shown; `0` for a cookie choice while no Cookie Policy is published |
| `contact_id` | link → contacts | The contact who accepted or was shown the notice; empty for a cookie record |
| `created_at` | datetime | UTC |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (how long consent records are kept).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md).
- **Built from:** [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md).
- **Topics:** database; personal data and law.
