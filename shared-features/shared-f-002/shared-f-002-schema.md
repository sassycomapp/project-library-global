---
title: "shared-f-002-schema"
updated: "2026-12-28"
doc-id: "mb-181c640c"
type: feature
tags: ["database", "security", "outside services"]
aliases: ["mb-181c640c"]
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
| `openrouter_api_key` | The client's own OpenRouter key | `owner` | f-022.2 |
| `google_calendar_refresh_token_{user id}` | A team member's Google Calendar refresh token, one entry per connected team member | `instance` | f-031.2 |
| `easyship_api_token` | The client's Easyship API token | `owner` | f-042 |
| `easyship_webhook_secret` | The client's Easyship webhook secret | `owner` | f-042 |
| `whatsapp_token` | The client's WhatsApp business token | `instance` | f-046 |
| `smsgate_username` | SMSGate username | `owner` | f-047 |
| `smsgate_password` | SMSGate password | `owner` | f-047 |
| `smsgate_signing_key` | SMSGate webhook signing key | `owner` | f-047 |
| `smsgate_passphrase` | SMSGate encryption passphrase | `owner` | f-047 |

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
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

An enrolment in progress keeps its unconfirmed secret in `anvil.server.session` until the first code confirms it.

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/workflows/security/encrypting-secret-data]]](C:/dev/project-library-global/anvil-docs/workflows/security/encrypting-secret-data.md) (how the stored values are encrypted); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (registers the OpenRouter key); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (registers calendar tokens); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (registers the Stripe keys); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md) (registers the Easyship keys); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (registers the WhatsApp token); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) (registers the SMSGate keys).
- **Built from:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md).
- **Topics:** database; security; outside services.
