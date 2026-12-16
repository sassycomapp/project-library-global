---
title: "shared-f-026-schema"
updated: "2026-12-16"
doc-id: "mb-47f5c1d4"
---
# shared-f-026 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `privacy_policy`, `t_and_c` and `cookie_policy`
Clauses of the Privacy Policy, the Terms and Conditions and the Cookie Policy (f-026), as [[[default:shared-features/shared-f-026/specification|Legal Documents and Consent]]](C:/dev/project-library-global/shared-features/shared-f-026/specification.md) sets out. The three tables have the same columns; `cookie_policy` has one more, `feature_key`.

| Column | Type | Notes |
|---|---|---|
| `category` | string | |
| `title` | string | |
| `clause` | string | |
| `sort_order` | number | Order within the category |
| `is_seeded` | bool | Seeded clauses can be edited and switched off, not deleted |
| `is_active` | bool | Published |
| `feature_key` | string | `cookie_policy` only: `maps` / `video` / `payments`, the feature whose cookies the clause describes; empty for a general clause. The clause is active exactly while its feature is in use |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## f-026.3

### `consents`
Every cookie choice, every acceptance of the Terms and Conditions or the Privacy Policy, and every Privacy Policy notice shown on a form (f-026, f-009). The last 30 days stay here; older rows are moved to R2 nightly.

| Column | Type | Notes |
|---|---|---|
| `consent_id` | string | A random record number; for a cookie record, the same as in the visitor's `mb_consent` cookie |
| `document` | string | `cookie_policy` / `privacy_policy` / `t_and_c` |
| `choice` | string | `accepted` / `refused` / `item:{service}` / `shown` |
| `policy_version` | number | The version of the document shown |
| `contact_id` | link → contacts | The contact who accepted or was shown the notice; empty for a cookie record |
| `created_at` | datetime | |
