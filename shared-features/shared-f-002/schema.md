---
title: "shared-f-002-schema"
updated: "2026-12-17"
doc-id: "mb-181c640c"
---
# shared-f-002 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `vault`

The client's keys, one row per entry, each value encrypted by `vault_service` (f-002).

| Column | Type | Notes |
|---|---|---|
| `name` | string | Unique; a registered name (below) |
| `value` | string | Encrypted |
| `feature` | string | The feature that registered the name, e.g. `f-032` |
| `entered_by` | string | `owner` or `instance` |
| `created_at` | datetime | |
| `updated_at` | datetime | Starts the one-year age of an `owner` entry |
| `updated_by` | link → users | Empty when `entered_by` is `instance` |
| `age_warned_at` | datetime | Last age warning sent; empty when none |

**Registered names.** Each feature that keeps a credential adds its names here, marked with its number:

| Name | Holds | Entered by | Feature |
|---|---|---|---|
| `stripe_secret_key_live` | Live restricted key | `owner` | f-032 |
| `stripe_secret_key_test` | Test restricted key | `owner` | f-032 |
| `stripe_webhook_secret_live` | Live webhook signing secret | `instance` | f-032 |
| `stripe_webhook_secret_test` | Test webhook signing secret | `instance` | f-032 |

## `vault_codes`

One row per Owner who has enrolled a Vault authenticator (f-002).

| Column | Type | Notes |
|---|---|---|
| `user` | link → users | Unique; an Owner |
| `secret` | string | The authenticator's base32 secret, encrypted |
| `enrolled_at` | datetime | |
| `last_step` | number | Time step of the last accepted code; a code of that step or earlier is refused |
| `reset_token_hash` | string | SHA-256 of the pending reset link's token; empty when none |
| `reset_expires_at` | datetime | 10 minutes after the reset email |

An enrolment in progress keeps its unconfirmed secret in `anvil.server.session` until the first code confirms it.
