---
title: "shared-f-037-schema"
updated: "2026-12-28"
doc-id: "mb-0c2ff673"
type: feature
tags: ["database", "personal data and law"]
aliases: ["mb-0c2ff673"]
---
# shared-f-037 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `consumer_rule_sets`
The minimum consumer rules of a zone, written from the release's `consumer_rules.json` (specification 1.1). Read-only to the client.

| Column | Type | Notes |
|---|---|---|
| `zone` | string | `GB` / `EU` / `US` / `CA`; unique |
| `name` | string | e.g. `United Kingdom` |
| `version` | string | The release version of the values |
| `rules` | simpleObject | Each value of specification 1.1 with its `applies_from` and `source` |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `consumer_rule_overrides`
The client's more generous values (specification 1.3 step 2).

| Column | Type | Notes |
|---|---|---|
| `zone` | string | |
| `rule_key` | string | A key of `rules` |
| `value` | simpleObject | Never below the supplied value |
| `set_by` | link → users | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `consumer_rights`
The rights given at one sale, and what happened under them.

| Column | Type | Notes |
|---|---|---|
| `record_type` | string | `booking` / `order` / `membership` / `digital` |
| `record_id` | string | |
| `contact_id` | link → contacts | |
| `zone` | string | Empty for a business customer |
| `rule_set_version` | string | |
| `rights` | simpleObject | The merged rights of `consumer_terms` |
| `period_ends_at` | datetime | End of the cancellation or cooling-off period |
| `early_start_consent_id` | string | The `consent_id` of the f-026 acceptance, when given; the row moves to the bucket after 30 days |
| `notices` | simpleObject | Reminders and cooling-off notices sent, with times |
| `withdrawn_at` | datetime | |
| `withdrawal_via` | string | `withdraw_page` / `portal` / `manage_link` / `team` |
| `confirmed_at` | datetime | Withdrawal confirmation sent |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md).
- **Built from:** [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md).
- **Topics:** database; personal data and law.
