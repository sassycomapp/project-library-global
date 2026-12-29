---
title: "shared-f-003-schema"
updated: "2026-12-28"
doc-id: "mb-b3dbbf53"
type: feature
tags: ["database", "screens"]
aliases: ["mb-b3dbbf53"]
---
# shared-f-003 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `registrations` (held in Mgmt)

A registration until its first payment (f-003.1).

| Column | Type | Notes |
|---|---|---|
| `product` | string | `mb-1-fda` / `mb-2-subs` / `mb-3-cs` / `mb-4-ecom` |
| `business_name` | string | |
| `trade` | string | One of the product's trade groups (f-015 rule 1); empty for `mb-1-fda` |
| `country` | string | ISO 3166-1 alpha-2; one of Mybizz's markets (f-013) |
| `owner_full_name` | string | |
| `owner_email` | string | |
| `domain` | string | The client's domain; empty for `mb-1-fda` |
| `instance_name` | string | Unique among registrations and clients |
| `language` | string | `en` / `fr` / `de` / `es` / `it` |
| `referral_code` | string | Empty when none |
| `terms_accepted_at` | datetime | Mybizz's Terms of Service and Privacy Policy |
| `rehearsal` | bool | True when it was started through a private link |
| `state` | string | `email_sent` / `email_confirmed` / `cloudflare_ready` |
| `cloudflare_account_id` | string | Set when the invitation is accepted; empty before |
| `email_token_hash` | string | SHA-256 of the confirmation token |
| `email_token_expires_at` | datetime | 24 hours after sending |
| `created_at` | datetime | The row is deleted 7 days after this |
| `updated_at` | datetime | When the row was last changed |

## `onboarding_steps`

One row per wizard step of the instance's product (f-003.2).

| Column | Type | Notes |
|---|---|---|
| `key` | string | Unique; a key of specification 1.4 |
| `state` | string | `open` / `done` / `skipped` |
| `completed_at` | datetime | |
| `completed_by` | link → users | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## Settings (held in Mgmt)

Keys of Mgmt's `config` table (`mb-5-mgmt` f-070).

| `config` key | Notes |
|---|---|
| `registration_state` | Per product: `closed` / `rehearsal` / `open`. A product with no value, or any other value, is `closed` |
| `rehearsal_link` | Per product, at most one: the SHA-256 of the token, `expires_at` and `used_at` |

`business_profile.onboarding_status` and `onboarding_completed_at` (f-004) are written by f-003.

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (onboarding columns of business_profile); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (the markets a registration may name); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (the trade groups).
- **Built from:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md).
- **Topics:** database; screens.
