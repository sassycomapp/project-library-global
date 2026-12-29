---
title: "shared-f-049-specification"
updated: "2026-12-28"
doc-id: "mb-e1b2a8b4"
type: feature
tags: ["messages", "screens", "access and roles"]
aliases: ["mb-e1b2a8b4"]
---
# shared-f-049 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Approval modes (f-049.1)

1. Settings → Approval and follow-up (f-004 tab `approval`, Owner and Manager) holds `approval_mode` (f-004): `draft_only` / `approve_before_send` (default) / `autonomous_low_risk`, beside the follow-up settings of f-021.1.
2. The onboarding step `approval` (f-003) shows the three modes and the pledge text; `give_pledge(mode)` (Owner) sets the mode and `business_profile.one_to_one_pledge_at` and `one_to_one_pledge_by` once, and writes the audit row (f-001).
3. `decide(message)` is called by f-048 for every draft and by f-021 for every follow-up:
   - `draft_only`: an `approve_reply` item; the approval screen opens with the draft to edit;
   - `approve_before_send`: an `approve_reply` item with one-click Approve;
   - `autonomous_low_risk`, when every condition of rule 3 holds:
     - a draft whose `messages.metadata.reply_kind` (f-048) is `acknowledgement`: the AI's text is never sent; instead the client's approved acknowledgement saved reply for the channel (f-043 1.3, `category` `acknowledgement`) is filled with its placeholders and sent at once through f-048 `send_reply`, and the AI's draft goes to an `approve_reply` item as in `approve_before_send`, so the customer has an instant acknowledgement and the real answer after approval;
     - a message from f-031 with `reply_kind` `booking_confirmation` or `booking_reminder`: its fixed text is sent at once;
     - anything else: an `approve_reply` item.
     Without an approved acknowledgement saved reply for the channel, nothing is sent automatically.
   A draft with `needs_review` (f-043), or in a webchat session with `team_replied_at` (f-044), always gets an item.
4. Under the AI fallback (f-022 specification 1.3 step 3), and for a restricted person (f-048), the enquiry gets an `approve_reply` item with no draft; the team member writes the reply.

### 1.2 The approval screen

1. Shows the enquiry with its thread, channel, contact, classification, summary and urgency; the draft with its review reasons and the claims that failed f-043's check highlighted; Insert saved reply (f-043); Redraft (f-048 `redraft`).
2. `approve(message)` marks the draft `approved` with `approved_by_id` and `approved_at`, hands it to f-048 `send_reply`, and closes the item. For a reply to an `unanswered_question` (f-048), the screen then offers Save to FAQs (f-043). `approve`, `edit_and_send` and `reject` act on a draft inside one transaction and only while its status is `draft`; a second caller is told that the reply is already handled, so one reply is sent once. The send is claimed inside that transaction and made after it commits; an unknown outcome raises an item, and the system never sends the reply again. A refused or failed send leaves the queue item open with the reason.
3. `edit_and_send(message, text)` writes a new outbound message with `replaces_id` and `actor` `user`, marks the draft `superseded`, and sends the new message as in step 2.
4. `reject(message, reason)` marks the draft `rejected` with the reason; the item stays open, with no draft, until a team member writes a reply or dismisses it.
5. Each approval adds to f-005's `approvals_total`; it adds to `approvals_unedited` when sent unedited or with an edit that keeps a similarity ratio of 0.9 or more to the draft (Python `difflib.SequenceMatcher`).

### 1.3 The action queue (f-049.2)

1. `raise_item(item_type, priority, title, contact, lead, message, assigned_to, dedupe_key)` is the only way a feature adds an item. An open item with the same `item_type` and `dedupe_key` is updated instead of duplicated. A sample contact's item is not raised outside demo mode.
2. `close_items(item_type, dedupe_key)` closes the open items when the cause ends (for example a phone back online), with `closed_by_id` empty and the time.
3. The item types, their priority and their raising feature:

| `item_type` | Priority | Raised by |
|---|---|---|
| `approve_reply` | normal; high after 24 hours | f-048, f-021, f-049 |
| `urgent_enquiry` | high | f-048 |
| `new_question` | normal | f-048 |
| `ai_error`, `ai_ceiling_reached` | high | f-022, f-048 |
| `send_failed` | high | f-044, f-046, f-047, f-048 |
| `channel_disconnected` | high | f-046, f-047 |
| `webhook_refused` | high | f-046, f-047 |
| `template_paused` | high | f-046 |
| `number_quality` | high | f-046 |
| `device_stale` | high | f-047 |
| `voice_note_failed` | normal | f-046 |
| `booking_changed` | high | f-031 |
| `backup_failed` | high | f-008 |

4. The queue (`ActionQueueForm`; Mybizz-FDA's home screen, a dashboard tile elsewhere) lists open items by priority, then age, with Approve, Edit and send, Reject, Dismiss (with an optional note) and Snooze (1 hour, tomorrow morning or a chosen time). A snoozed item returns at `snoozed_until`.
5. The hourly task `escalate_items` raises `approve_reply` items open for more than 24 hours to high priority and emails every Owner once per item (f-018 system email). Every time a reply waits for approval, a notice email (f-018 system email) goes at once to the person assigned, else `front_desk_assignee`, else every Owner. It is never delayed or bundled, holds only a link, with no enquiry text or customer detail; the notice of an urgent enquiry counts as it.
6. `urgent_enquiry` notifies the lead's assignee, else `front_desk_assignee` (f-004), and every Owner, by the queue badge and by email.
7. Visibility (rule 8): Owners and Managers see every item; Admin and Staff see `approve_reply`, `urgent_enquiry` and `new_question` items assigned to them or to no one, and `booking_changed` items assigned to them.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `give_pledge` | Owner | Mode | — | `already_given` |
| `list_items` | Team members | Filters | Items within the role | — |
| `approve` | Team members (rule 8) | Message | Sent message | `not_allowed`, `send_refused` |
| `edit_and_send` | Team members (rule 8) | Message, text | Sent message | `not_allowed`, `send_refused`, `too_long` |
| `reject` | Team members (rule 8) | Message, reason | — | `reason_required` |
| `dismiss_item`, `snooze_item` | Team members (rule 8) | Item, note or time | Item | `not_allowed` |
| `get_front_desk_settings` | Owner, Manager | — | Approval mode, pledge, urgent and follow-up settings | `not_allowed` |

Server-only: `decide`, `raise_item`, `close_items`, the task `escalate_items`. At start-up f-049 calls f-023 `register_briefing_line("flagged", …)` with the open high-priority items the user may see.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `action_queue` | The queue, f-005, f-023 briefing | `raise_item`, `close_items`, the queue actions, the task |
| `messages` (f-048) | The approval screen | `approve`, `edit_and_send`, `reject` |
| `config.approval_mode`, `business_profile.one_to_one_pledge_*` (f-004) | `decide` | Settings, `give_pledge` |

## 4. Integrations

None of its own.

## 5. Security

- Role checks on every action, on the server; Admin and Staff cannot act on channel, AI or system items.
- Hard Rules 5 and 6: drafts are never overwritten; every action names its user.

## 6. Text and languages

Screens and item titles in the user's language (f-006); replies in the customer's language (f-048).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (the briefing reads the queue); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (escalating waiting replies); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (one reply is sent once); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-049/shared-f-049-schema]]](C:/dev/project-library-global/shared-features/shared-f-049/shared-f-049-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-049/tests]]](C:/dev/project-library-global/shared-features/shared-f-049/tests.md).
- **Topics:** messages; screens; access and roles.
