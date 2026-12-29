---
title: "shared-f-001-schema"
updated: "2026-12-28"
doc-id: "mb-23373611"
type: feature
tags: ["database", "access and roles"]
aliases: ["mb-23373611"]
---
# shared-f-001 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md). Failed sign-ins are counted in `rate_limits`, owned by f-009.

## `activity_log`
The audit trail (scope rules 20 to 22). Written by server functions only; no role can change or delete a row.

| Column | Type | Notes |
|---|---|---|
| `actor` | string | `user` / `ai` / `system` |
| `user_id` | link → users | Who acted, when `actor` is `user` |
| `actor_role` | string | The user's role at the time: `owner` / `manager` / `admin` / `staff` / `customer`; empty when `actor` is `ai` or `system` |
| `action_type` | string | e.g. `login`, `logout`, `login_failed`, `login_locked`, `mfa_reset`, `user_invited`, `role_changed`, `user_deactivated`, `user_reactivated`, `sessions_ended`, `owner_appointed`, `vault_opened`, `payment_recorded`, `refund_issued`, `price_changed`, `data_exported`, `gateway_changed`, `setting_changed`; each feature names its own |
| `object_type` | string | The kind of record acted on, e.g. `user` / `contact` / `booking` / `invoice` / `setting` / `channel` |
| `object_id` | string | |
| `changes` | simpleObject | `{"field": [before, after]}` for each changed field; secrets shown as `***` |
| `description` | string | Readable description; never prompt or AI text |
| `metadata` | simpleObject | Row ids and context; never credentials or personal data beyond ids |
| `created_at` | datetime | |
| `ip_address` | string | |

## `users`
Every user: team members and Customers with a portal account. Extends the Anvil Users service.

| Column | Type | Notes |
|---|---|---|
| `email` | string | Unique; Anvil-managed |
| `enabled` | bool | Anvil-managed; false while `account_status` is `deactivated` |
| `password_hash` | string | Anvil-managed |
| `n_password_failures` | number | Anvil-managed |
| `confirmed_email` | bool | Anvil-managed |
| `pending_email` | string | The new sign-in email awaiting confirmation (rule 24) |
| `email_change_token_hash` | string | SHA-256 of the change link's token; cleared once used |
| `email_change_expires_at` | datetime | 24 hours after the request |
| `email_confirmation_key` | string | Anvil-managed |
| `signed_up` | datetime | Anvil-managed |
| `last_login` | datetime | Anvil-managed |
| `remembered_logins` | simpleObject | Anvil-managed; stays empty, as sign-in is never remembered |
| `mfa` | simpleObject | Anvil-managed; the user's second factors |
| `full_name` | string | |
| `phone` | string | |
| `role` | string | `owner` / `manager` / `admin` / `staff` / `customer` |
| `account_status` | string | `invited` / `active` / `deactivated` |
| `sessions_valid_after` | datetime | Sessions that began before this time are refused (scope rules 17 and 18) |
| `permissions` | simpleObject | Permission flags a feature defines and the Owner grants (scope rule 4) |
| `contact_id` | link → contacts | For a Customer: the Customer's contact record (`contacts` is owned by f-016) |
| `is_practitioner` | bool | Delivers services and has a calendar (f-031) |
| `photo` | media | Practitioner photo, shown in the booking flow (f-031) |
| `specialisations` | string | Practitioner specialisations, shown in the booking flow (f-031) |
| `meeting_link` | string | The practitioner's own video meeting address, used when no Google Calendar is connected (f-031) |
| `is_demo_visitor` | bool | A demo app sign-in, removed at the nightly reset (f-014) |
| `language` | string | Screen language code, set when the account is created: the business language; for a Customer, the browser's language when offered (f-006 rule 3) |
| `voice_answers` | string | `text` / `voice` / `both`, default `both` (f-023) |
| `briefing_on` | bool | Morning briefing offered, default true (f-023) |
| `last_briefing_at` | datetime | (f-023) |
| `tooltips_on` | bool | Tooltips switch (f-006) |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table); [[[default:adr-global/adr-single-contacts-table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md) (a Customer's account links to the one contacts table).
- **Uses:** [[[default:anvil-docs/users/the-users-table]]](C:/dev/project-library-global/anvil-docs/users/the-users-table.md) (the users table and its Anvil-managed columns); [[[default:anvil-docs/data-tables/links-between-tables]]](C:/dev/project-library-global/anvil-docs/data-tables/links-between-tables.md) (link columns); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md).
- **Built from:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md).
- **Topics:** database; access and roles.
