---
title: "shared-f-018-schema"
updated: "2026-12-28"
doc-id: "mb-a6c556e9"
type: feature
tags: ["database", "messages"]
aliases: ["mb-a6c556e9"]
---
# shared-f-018 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

This feature also reads and writes `email_templates`, declared in the authoritative schema.

## `email_config`
One row: the client's email mode and domain (rules 3 and 8).

| Column | Type | Notes |
|---|---|---|
| `mode` | string | `forwarding` / `mailboxes` |
| `domain` | string | The client's own domain, e.g. `abc.com`; empty for a Mybizz-FDA client without one |
| `inbound_address` | string | `{instance-name}@in.{product}.mybizz.live`, or `in{n}.` for a later AWS account (rule 5) |
| `default_from` | string | Sender of confirmations, reminders, invoices and receipts: an address on the domain, or the reply address of rule 8 |
| `reply_to` | string | The client's own address, when sending without a domain |
| `dns_verified` | bool | Every record of the domain step is live |
| `dkim_verified` | bool | |
| `mail_from_verified` | bool | |
| `mx_verified` | bool | Receiving into the team inbox is on |
| `last_checked_at` | datetime | |
| `verified_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `email_log`
Every email sent outside the team inbox, and every email stopped; deleted after 90 days (rule 13).

| Column | Type | Notes |
|---|---|---|
| `recipient` | string | |
| `contact_id` | link → contacts | |
| `kind` | string | `transactional` / `marketing` / `system` / `team` (`team` only when stopped or failed) |
| `related_id` | string | The row the email is about |
| `subject` | string | |
| `ses_message_id` | string | |
| `sent_at` | datetime | |
| `status` | string | `sent` / `delivered` / `bounced` / `complained` / `failed` / `stopped` |
| `reason` | string | For `stopped`: `suppressed` / `do_not_contact` / `sample` / `suspended` / `test_copy` / `demo` / `no_consent` / `consent_pending` / `paused` |
| `error_message` | string | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `email_messages`
Every email received, and every email sent from the team inbox. Bodies older than 90 days move to the bucket; the row stays as the index (rule 18).

| Column | Type | Notes |
|---|---|---|
| `address_id` | link → email_addresses | Empty = Unassigned, or the inbound address in forwarding mode |
| `folder` | string | `inbox` / `drafts` / `sent` / `archive` / `spam` / `trash` |
| `direction` | string | `incoming` / `outgoing` |
| `from_address` | string | |
| `from_name` | string | |
| `to_addresses` | simpleObject | List of addresses |
| `cc_addresses` | simpleObject | List of addresses |
| `subject` | string | |
| `body_text` | string | Empty once archived to R2 |
| `body_html` | string | Empty once archived to R2 |
| `attachments` | simpleObject | List of bucket keys, names and sizes |
| `message_id` | string | The `Message-ID` header |
| `in_reply_to` | string | The `In-Reply-To` header |
| `references` | string | The `References` header |
| `thread_id` | string | The conversation |
| `contact_id` | link → contacts | |
| `is_read` | bool | Shared per address |
| `is_starred` | bool | |
| `spam_verdict` | string | From SES |
| `virus_verdict` | string | From SES |
| `dmarc_verdict` | string | From SES |
| `r2_key` | string | Bodies in the bucket, once archived |
| `received_at` | datetime | |
| `sent_at` | datetime | |
| `deleted_at` | datetime | Moved to Trash; deleted for good 30 days later |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `email_suppressions`
Addresses no email of any kind is sent to (rule 10); kept after erasure as a hash only (rule 19).

| Column | Type | Notes |
|---|---|---|
| `email` | string | Trimmed, lowercase; emptied on erasure |
| `email_hash` | string | HMAC-SHA-256 of `email` with `encryption_key`; set on creation |
| `reason` | string | `bounce` / `complaint` |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## f-018.3

### `email_addresses`
The client's addresses on its domain (rule 15).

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
| `feeds_front_desk` | bool | Email to the address also reaches the front desk (f-048) |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md) (the contacts link); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md).
- **Built from:** [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md).
- **Topics:** database; messages.
