---
title: "shared-f-002-schema"
updated: "2026-12-16"
doc-id: "mb-181c640c"
---
# shared-f-002 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `vault`
Every credential, encrypted with `encryption_key` by `vault_service` (f-002).

| Column | Type | Notes |
|---|---|---|
| `name` | string | Unique |
| `value` | string | Encrypted |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `updated_by` | link → users | |

**Names:** `stripe_secret_key_live`, `stripe_secret_key_test`, `stripe_webhook_secret_live`, `stripe_webhook_secret_test`, `aws_access_key_id`, `aws_secret_access_key`, `ses_smtp_password`, `r2_access_key_id`, `r2_secret_access_key`, `mgmt_bearer_token`, `vault_totp_secret`.
