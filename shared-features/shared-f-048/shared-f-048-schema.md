---
title: "shared-f-048-schema"
updated: "2026-12-28"
doc-id: "mb-21d32bf8"
type: feature
tags: ["database", "messages"]
aliases: ["mb-21d32bf8"]
---
# shared-f-048 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `channel_status`

| Column | Type | Values / notes |
|---|---|---|
| `channel` | string | `email` / `webform` / `webchat` / `whatsapp` / `sms` |
| `status` | string | `unconfigured` / `connected` / `disconnected` |
| `detail` | simpleObject | Channel identifiers: WhatsApp number, account id and phone number id (f-046); SMS phone number, device id and `last_seen` (f-047); email inbound address |
| `last_checked_at` | datetime | |
| `created_at`, `updated_at` | datetime | |

## `messages`

| Column | Type | Values / notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `lead_id` | link → leads | |
| `channel` | string | `email` / `webform` / `webchat` / `whatsapp` / `sms` |
| `direction` | string | `inbound` / `outbound` |
| `subject` | string | Email only |
| `body` | string | |
| `language` | string | |
| `external_id` | string | The channel provider's message id; duplicates ignored |
| `thread_ref` | string | Email thread, or the `webchat_sessions` id |
| `email_message_id` | link → email_messages | Email channel: the email as received (f-018) |
| `status` | string | Inbound: `received` / `processed` / `spam`. Outbound: `draft` / `superseded` / `approved` / `rejected` / `sent` / `delivered` / `failed` |
| `classification` | string | `new_lead` / `existing_customer` / `supplier` / `spam` / `unsupported`; inbound |
| `urgency` | string | `normal` / `urgent`; inbound |
| `summary` | string | The AI's one-sentence summary; inbound |
| `needs_review` | bool | Outbound drafts that may not be sent without approval |
| `review_reasons` | simpleObject | List: `custom_pricing` / `commitment` / `claim` / `validation` |
| `burst_head_id` | link → messages | The first message of the burst it was handled with |
| `ai_generated` | bool | |
| `replaces_id` | link → messages | The draft this edited message replaces |
| `actor` | string | `user` / `ai` / `system` |
| `actor_user_id` | link → users | When `actor` is `user` |
| `approved_by_id` | link → users | |
| `approved_at` | datetime | |
| `claimed_at` | datetime | Set inside a transaction when a task takes the message to process or send it, so no second task takes it; empty when unclaimed |
| `rejection_reason` | string | |
| `created_at`, `updated_at` | datetime | `updated_at` changes only with a status change |
| `metadata` | simpleObject | Channel details: `window_ends_at`, `voice_note`, `media`, `sent_from_phone`, `whatsapp_followup_notice`, `whatsapp_followup_consent` (f-046); `voice` (f-045); `reply_kind`: `acknowledgement` / `answer` / `booking_confirmation` / `booking_reminder` (f-048, f-031) |

## `pending_bursts`

| Column | Type | Values / notes |
|---|---|---|
| `channel` | string | `webchat` / `whatsapp` / `sms` |
| `sender` | string | Phone number in E.164 form, or the `webchat_sessions` id |
| `message_ids` | links → messages | Messages in the burst |
| `last_arrival_at` | datetime | |
| `created_at`, `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md).
- **Built from:** [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md).
- **Topics:** database; messages.
