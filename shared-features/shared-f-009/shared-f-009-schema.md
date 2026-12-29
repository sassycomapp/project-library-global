---
title: "shared-f-009-schema"
updated: "2026-12-28"
doc-id: "mb-d6856dfc"
type: feature
tags: ["database", "security", "personal data and law"]
aliases: ["mb-d6856dfc"]
---
# shared-f-009 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `rate_limits`
Counters for rate limiting, sign-in lockout and the Vault lock.

| Column | Type | Notes |
|---|---|---|
| `identifier` | string | e.g. `signin:{email}`, `ip:{address}`, `user:{user row id}`, `vault:{user row id}` |
| `count` | number | Attempts in the current window |
| `reset_time` | datetime | When the counter or lock ends; for `vault:` 15 minutes after the 5th wrong code |
| `last_request` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `data_requests`
One row per request about a person's data (scope rules 7 to 13). A closed request is kept for 2 years, the Baseline's period for data protection requests, then deleted by f-008's nightly run.

| Column | Type | Notes |
|---|---|---|
| `kind` | string | `access` / `rectification` / `erasure` / `restriction` / `objection` / `portability` |
| `subject_email` | string | The person's email address, lower-case; emptied when the erasure is done |
| `subject_email_hash` | string | HMAC-SHA-256 of the lower-case address with the instance's `encryption_key`; set when the erasure is done |
| `subject_name` | string | Emptied when the erasure is done |
| `subject_rows` | simpleObject | The person's rows found, as table name and row ids; emptied when the erasure is done |
| `received_at` | datetime | |
| `received_via` | string | `email` / `portal` / `phone` / `letter` / `in_person` |
| `due_at` | datetime | One month after `received_at`; up to two further months when extended |
| `extension_reason` | string | Why the deadline was extended, and when the person was told |
| `status` | string | `open` / `done` / `refused` |
| `outcome` | string | What was done, or the reason for refusal |
| `export_r2_key` | string | For access and portability |
| `restricted` | bool | For a restriction: True until lifted |
| `completed_by` | link → users | |
| `completed_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (how long a data request is kept).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md).
- **Built from:** [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md).
- **Topics:** database; security; personal data and law.
