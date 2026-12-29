---
title: "authoritative-schema"
doc-id: "mb-8b83e940"
updated: "2026-12-28"
type: specification
tags: ["database", "documents"]
aliases: ["mb-8b83e940"]
---
# Mybizz — Authoritative Database Schema

The rules every table of every Mybizz application follows, the column types, and the tables no feature owns.

**Authority:** each table is defined once, in the `{folder}-schema.md` of the feature that owns it ([[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md)); an application applies every table of each feature and part the feature register gives it, whole, with all of its columns. This document holds the rules and column types every table follows, and the tables no feature owns. After go-live, a release only adds tables and optional columns (`spec-deployment.md`, section 5). The changes that bring each App 1's tables to the schema are in that application's `schema-migration-log.md`.

**Platform:** Anvil Data Tables. Every table has `client: none` and `server: full`: the browser never reads a table directly; server functions return rows and results.

---

## Rules

- **One instance, one client.** No table carries a client or instance column; isolation comes from the instance (reference section 3).
- **UTC.** Every `datetime` is stored in UTC and shown in `business_profile.timezone` (an IANA time zone).
- **Currencies (f-034).** One system currency (`business_profile.system_currency`), derived from `tax_country` at onboarding and fixed, for books, reports and tax returns. The client prices every service and package in the system currency, excluding tax. The storefront displays and charges in the system currency, one nominated currency, or the currency of the customer's region, converted daily at the official rate with the client's rounding and margin. Customer records (`bookings`, `service_orders`, `quotes`, `invoice`, `payments`) carry that currency in `currency`. Invoices and Credit Notes are valued in the system currency at the official rate on issue; payments at the amount actually received; the difference is a realised exchange gain or loss. Refunds are paid in the currency the customer paid in.
- **Money in minor units.** Every amount is stored as a whole number of minor units (ISO 4217) of the currency named on the record (the system currency where no currency is named), as [[[default:specifications-global/spec-anvil-platform-standards|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) requires: Anvil's `number` column is floating-point, so decimal amounts would round wrongly. Amounts are converted to the currency's units only for display. Exchange rates and tax rates are stored as exact strings.
- **Never deleted.** Rows of `bookings`, `sales_orders`, `work_orders`, `invoice`, `payments`, `quotes` and `expenses` are never deleted; their status changes. `credit_notes`, `credit_note_items`, `exchange_rates` and `financial_audit_log` are append-only.
- **One-way links.** No financial table links to a booking, order or package; those records link to the financial tables.
- **History outside the tables.** Backups, history, webhook payloads, audit entries older than 30 days, email bodies older than 90 days, email attachments and expense receipts are kept in the client's R2 bucket (f-008).
- **Credentials only in the Vault**, encrypted.
- **Names** follow [[[default:specifications-global/spec-nomenclature|Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md). A link column is named `{target}_id`, or in the plural for a multiple link. A link to a practitioner (a team member who delivers services) is always `practitioner_id`. A link to a bookable room or piece of equipment is always `resource_id`.
- **Links to a table the product does not apply.** The column is left out of that product's table; it is the only exception to applying a table whole.
- **Allowed values** are lowercase strings, written in this document as `value1` / `value2`. Code compares against these exact strings.
- **Standard columns.** Every table has `created_at`. Every table whose rows are edited after creation has `updated_at`. Every core table (one holding a business record a client works with) has `metadata`, a simpleObject for client-level attributes; `bookings.metadata` holds the client-defined intake answers.
- **Summary tables.** The tables that hold summaries and metrics are written by background tasks only; dashboards read them and never aggregate source tables.

### Column types

| Type | Holds |
|---|---|
| `string` | Text |
| `number` | A number |
| `bool` | True or False |
| `date` | A date without time |
| `datetime` | A date and time, UTC |
| `media` | A file |
| `simpleObject` | A list or dictionary (JSON) |
| `link → table` | One row of `table` (`link_single`) |
| `links → table` | Several rows of `table` (`link_multiple`) |

---

## Tables no feature owns

The notification engine (`spec-mastertemplate-notification-system`) owns `notifications`, `user_preferences` and `delivery_logs`.

### `files`
Files held by the instance: the website's images (the media library, f-029), order briefs and deliveries, and the digital products sold (f-041), whose content is in the client's storage at `path`, not in `file`.

| Column | Type | Notes |
|---|---|---|
| `path` | string | |
| `file` | media | For an image, the web copy (f-029) |
| `file_version` | string | |
| `kind` | string | `image` / `brief` / `delivery` / `download` / `return` |
| `alt_text` | string | Images: the alternative text |
| `decorative` | bool | Images: shown with empty alternative text |
| `thumbnail` | media | Images: the 400-pixel thumbnail |
| `width` | number | Images: pixels |
| `height` | number | Images: pixels |
| `bytes` | number | |
| `removed_at` | datetime | When the content was deleted from storage; empty while it exists |
| `uploaded_by` | link → users | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### `email_templates`
Email templates: the ready-made emails of the client's business, one per language.

| Column | Type | Notes |
|---|---|---|
| `template_id` | string | Unique id |
| `name` | string | |
| `subject` | string | |
| `body_html` | string | |
| `body_text` | string | |
| `template_type` | string | `welcome` / `confirmation` / `reminder` / `invoice` / `receipt` / `order_update` / `review_request` / `auto_reply` / `quote` |
| `language` | string | `en` / `fr` / `de` / `es` / `it`; one template per type and language |
| `is_active` | bool | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### `webhook_log`
Index of webhook events received. The payloads are in R2.


| Column | Type | Notes |
|---|---|---|
| `gateway` | string | The sender: `stripe` / `ses` / `whatsapp` / `smsgate` / `google` / `easyship` / `management` |
| `event_id` | string | The sender's event id; an id already present is refused |
| `event_type` | string | |
| `payload_r2_key` | string | Where the payload is stored, private R2 |
| `signature_verified` | bool | Signature verified |
| `status` | string | Processing outcome: `received` / `processed` / `failed` |
| `error_message` | string | |
| `received_at` | datetime | |
| `processed_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### `health_log`
Kept 30 days.

| Column | Type | Notes |
|---|---|---|
| `timestamp` | datetime | |
| `status` | string | `healthy` / `degraded` / `unhealthy` |
| `metrics` | simpleObject | Release version, schema fingerprint, background task status, error count |
| `created_at` | datetime | |

### `error_log`
Kept 90 days.

| Column | Type | Notes |
|---|---|---|
| `timestamp` | datetime | |
| `function_name` | string | |
| `error_type` | string | |
| `error_message` | string | |
| `severity` | string | `error` / `critical` |
| `user_id` | link → users | |
| `resolved` | bool | |
| `resolved_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### `notifications`

| Column | Type | Notes |
|---|---|---|
| `user_id` | link → users | The recipient |
| `source` | string | `client` / `platform` |
| `type` | string | e.g. `booking.confirmed`, `account.alert`, `platform.announcement` |
| `priority` | string | `transactional` / `social` / `marketing` |
| `title` | string | |
| `body` | string | |
| `data` | simpleObject | Structured payload, e.g. a row id and a url |
| `is_read` | bool | Default False |
| `created_at` | datetime | |
| `expires_at` | datetime | Empty when it never expires |
| `idempotency_key` | string | Checked before every insert, so the same event is never notified twice |
| `updated_at` | datetime | When the row was last changed |

### `user_preferences`

One row per user, channel and type; the server keeps the combination unique.

| Column | Type | Notes |
|---|---|---|
| `user_id` | link → users | |
| `channel` | string | `inapp` / `email` |
| `type` | string | `transactional` / `social` / `marketing` |
| `enabled` | bool | Default True |
| `quiet_from` | string | `HH:MM`; empty for no quiet hours |
| `quiet_to` | string | `HH:MM`; empty for no quiet hours |
| `freq_cap` | number | Most sends a day for this channel and type; empty for no limit |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### `delivery_logs`

| Column | Type | Notes |
|---|---|---|
| `notification_id` | link → notifications | |
| `channel` | string | `inapp` / `email` |
| `status` | string | `pending` / `sent` / `delivered` / `failed` |
| `attempts` | number | Default 0 |
| `error` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## Links

- **Governs:** [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (minor units and platform limits); [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) (table and column names); [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) (where each feature's tables are defined).
- **Uses:** [[[default:anvil-docs/data-tables/data-tables-in-code]]](C:/dev/project-library-global/anvil-docs/data-tables/data-tables-in-code.md) (using the tables in code); [[[default:anvil-docs/data-tables/links-between-tables]]](C:/dev/project-library-global/anvil-docs/data-tables/links-between-tables.md) (link columns); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (who can reach a table); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (currencies); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (history kept in the client's bucket); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (credentials in the Vault).
- **Topics:** database; documents.
