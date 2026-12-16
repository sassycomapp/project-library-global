---
title: "shared-f-001-schema"
updated: "2026-12-16"
doc-id: "mb-23373611"
---
# shared-f-001 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `activity_log`
The audit trail (f-001, f-008). The last 30 days stay here; older rows are moved to R2 nightly.

| Column | Type | Notes |
|---|---|---|
| `actor` | string | `user` / `ai` / `system` |
| `user_id` | link → users | Who acted, when `actor` is `user` |
| `action_type` | string | e.g. `login`, `role_changed`, `vault_opened`, `payment_recorded`, `booking_created`, `booking_cancelled`, `reply_approved`, `reply_sent`, `contact_opted_out`, `setting_changed` |
| `object_type` | string | The kind of record acted on, e.g. `contact` / `lead` / `message` / `booking` / `invoice` / `setting` / `channel` / `user` |
| `object_id` | string | |
| `description` | string | Readable description; redacted; never prompt or AI text |
| `metadata` | simpleObject | Row ids and context; never credentials or personal data beyond ids |
| `created_at` | datetime | |
| `ip_address` | string | |

## `users`
Every user: team members and customers. Extends the Anvil Users service.

| Column | Type | Notes |
|---|---|---|
| `email` | string | Unique; Anvil-managed |
| `enabled` | bool | Anvil-managed |
| `password_hash` | string | Anvil-managed |
| `n_password_failures` | number | Anvil-managed |
| `confirmed_email` | bool | Anvil-managed |
| `email_confirmation_key` | string | Anvil-managed |
| `signed_up` | datetime | Anvil-managed |
| `last_login` | datetime | Anvil-managed |
| `remembered_logins` | simpleObject | Anvil-managed |
| `mfa` | simpleObject | Anvil-managed; the user's two-factor sign-in methods |
| `full_name` | string | |
| `phone` | string | |
| `role` | string | `owner` / `manager` / `admin` / `staff` / `customer` |
| `account_status` | string | `active` / `deactivated`; a deactivated user cannot sign in |
| `is_practitioner` | bool | Delivers services and has a calendar (Staff, and an Owner or Manager who also delivers) |
| `photo` | media | Practitioner photo, shown in the booking flow |
| `specialisations` | string | Practitioner specialisations, shown in the booking flow |
| `contact_id` | link → contacts | For a customer: the customer's contact record |
| `permissions` | simpleObject | Extra permission flags within the role |
| `preferences` | simpleObject | `{"tooltips": bool, "morning_briefing": bool}` |
| `is_demo_visitor` | bool | A demo app sign-in, removed at the nightly reset (f-014) |
| `language` | string | Screen language code, default `en` |
| `tooltips_on` | bool | f-018 |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
