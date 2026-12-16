---
title: "shared-f-018-schema"
updated: "2026-12-16"
doc-id: "mb-a6c556e9"
---
# shared-f-018 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `email_config`
One row: the email settings of the client's domain (f-018, `spec-team-inbox.md`).

| Column | Type | Notes |
|---|---|---|
| `domain` | string | The client's own domain, e.g. `abc.com` |
| `ses_tenant` | string | The client's SES tenant |
| `default_from_address_id` | link → email_addresses | Sender of confirmations, reminders, invoices and receipts |
| `dns_verified` | bool | Every record of the domain step is live |
| `dkim_verified` | bool | |
| `mail_from_verified` | bool | |
| `mx_verified` | bool | Receiving into the Team Inbox is on |
| `verified_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `email_log`
Emails sent.

| Column | Type | Notes |
|---|---|---|
| `recipient` | string | |
| `subject` | string | |
| `template_id` | link → email_templates | |
| `ses_message_id` | string | |
| `sent_at` | datetime | |
| `status` | string | `sent` / `failed` / `opened` / `clicked` |
| `error_message` | string | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `email_messages`
Every email received and sent through the Team Inbox. Bodies older than 90 days move to R2; the row stays as an index.

| Column | Type | Notes |
|---|---|---|
| `address_id` | link → email_addresses | Empty = Unassigned |
| `folder` | string | `inbox` / `drafts` / `sent` / `archive` / `spam` / `trash` |
| `direction` | string | `incoming` / `outgoing` |
| `from_address` | string | |
| `from_name` | string | |
| `to_addresses` | simpleObject | List of addresses |
| `cc_addresses` | simpleObject | List of addresses |
| `subject` | string | |
| `body_text` | string | Empty once archived to R2 |
| `body_html` | string | Empty once archived to R2 |
| `attachments` | simpleObject | List of R2 keys, names and sizes |
| `message_id` | string | The `Message-ID` header |
| `in_reply_to` | string | The `In-Reply-To` header |
| `thread_id` | string | The conversation |
| `contact_id` | link → contacts | |
| `is_read` | bool | Shared per address |
| `is_starred` | bool | |
| `spam_verdict` | string | From SES |
| `virus_verdict` | string | From SES |
| `dmarc_verdict` | string | From SES |
| `r2_key` | string | Bodies in R2, once archived |
| `received_at` | datetime | |
| `sent_at` | datetime | |
| `deleted_at` | datetime | Moved to Trash; deleted for good 30 days later |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `email_suppressions`
Addresses no email is sent to.

| Column | Type | Notes |
|---|---|---|
| `email` | string | |
| `reason` | string | `bounce` / `complaint` / `unsubscribe` |
| `scope` | string | `all` / `marketing` |
| `created_at` | datetime | |

## f-018.3

### `email_addresses`
The client's email addresses (f-018, `spec-team-inbox.md`).

| Column | Type | Notes |
|---|---|---|
| `address` | string | Unique; the part before the `@` |
| `kind` | string | `personal` / `desk` |
| `display_name` | string | Sender name shown to recipients |
| `member_ids` | links → users | Team members who read and send from the address |
| `signature` | string | |
| `auto_reply_text` | string | Empty = no auto-reply |
| `auto_reply_from` | datetime | |
| `auto_reply_until` | datetime | |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
