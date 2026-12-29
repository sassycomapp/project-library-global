---
title: "shared-f-048-specification"
updated: "2026-12-28"
doc-id: "mb-bdd07902"
type: feature
tags: ["messages", "AI and voice", "security"]
aliases: ["mb-bdd07902"]
---
# shared-f-048 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Intake (f-048.1)

1. `receive_inbound(channel, external_id, sender, body, metadata)` is the only way a channel hands a message to the front desk. One module, `server_shared/intake`, verifies, de-duplicates, records and dispatches every inbound delivery.
   - email: from f-018 `process_inbound`, in forwarding mode or from an address with `feeds_front_desk`, every email not in `spam`; it writes `email_message_id`;
   - `webform`: each f-020.1 enquiry;
   - `webchat`: f-044, with `thread_ref` and the burst `sender` the `webchat_sessions` id;
   - `whatsapp`: f-046, with `metadata` `window_ends_at`, `voice_note`, `media`, `sent_from_phone` as it sets them;
   - `sms`: f-047.
2. It inserts the `inbound` `messages` row with `status` `received`, unless a row of that channel already holds the `external_id`, in which case it returns without doing anything. The look-up of the provider's message id and the insert happen in one transaction. A task claims a message in a transaction before processing it, setting `claimed_at`. A task that runs every 5 minutes takes up each inbound message still `received` after 5 minutes and unclaimed, or with a stale claim, and processes it once more; a second failure raises an `ai_error` item.
3. Opt-out (rule 3): when the trimmed body, in any case, is one of STOP, STOPALL, UNSUBSCRIBE, END, QUIT, OPT OUT, ARRÊT, ARRET, STOPP, BAJA or DISISCRIVIMI, `do_not_contact` is set on the matched contact (f-016), the message is marked `processed`, the opt-out confirmation is sent on SMS and WhatsApp only, in the customer's language, and processing ends; on webchat the confirmation is shown in the chat (f-044). For an email, the words are read from the subject and from the first line of new text, with quoted text and the signature removed. CANCEL and ANNULLA are not opt-out words: a customer answering a booking reminder with "Cancel" means the appointment, so such a message is handled as an ordinary enquiry (f-031).
4. Burst (rule 2): for `webchat`, `whatsapp` and `sms`, the arrival writes or extends the sender's `pending_bursts` row and starts a background task that waits 12 seconds; only the task whose arrival is still the row's latest processes the burst, as one enquiry, with every message's `burst_head_id` set to the first. The wait holds no transaction and no unread search.
5. Spam: an email f-018 placed in `spam` is listed in Inbox → Spam (the front desk's Spam list) without a `messages` row; Release (team member) passes it to `receive_inbound`. A message the AI classifies as `spam` is marked `spam`, gets no draft, and shows in the same list, from which Release processes it again without the spam result.

### 1.2 Customer and lead (f-048.2)

1. `find_or_create_contact` (f-016) with the email address or the E.164 phone number, the name the message gives and `source` the channel (`enquiry` for `webform`); the message is linked to the contact.
2. `is_restricted(email)` (f-009): a restricted contact's enquiry raises an `approve_reply` item with no draft and no AI call.
3. A contact with no open lead whose enquiry is classified `new_lead` gets a lead through `create_lead(contact, source, service_key, summary, urgency)` (f-016); otherwise the message is linked to the open lead.
4. Every inbound message calls f-021 `reset_followup(lead_id)` for the contact's open lead, and the first message of each enquiry fires `enquiry_received` with the message's id as the occurrence (f-021 `fire_event`).
5. Sample rows (f-015 `is_sample`) are left out of every customer reply outside demo mode; a sample contact's enquiry outside demo mode is not drafted.

### 1.3 Understanding and drafting (f-048.3)

1. Unless rule 7 applies, `draft_enquiry(message)` calls `ai_request("front_desk_draft", messages, contact_ids, "public")` (f-022) with:
   - the enquiry (the burst's messages together) and the last 10 messages of the thread;
   - the knowledge pack `knowledge_for(text, "public")` (f-043);
   - the client's lead rules (`business_profile.lead_rules`, f-004), where the client has set them: which enquiries are qualified, which are urgent and which are politely declined;
   - the instruction to answer only from the pack, about the business only, in the language of rule 6.
2. The AI returns strict JSON: `classification` (`new_lead` / `existing_customer` / `supplier` / `spam` / `unsupported`), `language`, `extracted` (name, email, phone, service, preferred times, budget), `urgency` (`normal` / `urgent`), `custom_pricing` and `commitment` (bool), `unanswered_question` (bool, with the question), `reply_kind` (`acknowledgement` when the enquiry is new and an acknowledgement is fitting, else `answer`, stored in `messages.metadata.reply_kind`; under f-049 it only chooses whether the client's approved acknowledgement saved reply is sent, and the AI's own draft is never sent automatically), `summary` (one sentence) and `draft`. The server checks every field's type and allowed values, the language against the five, and the extracted email and phone formats.
3. A valid draft is stored as an `outbound` `draft` message (`ai_generated`, `actor` `ai`, `language`), then `check_claims(draft, pack)` (f-043) runs; `custom_pricing`, `commitment`, a failed claim check or a failed validation set `needs_review` with its reasons. A failed validation also raises an `ai_error` item; the enquiry then waits for a team member. A new inbound message in a conversation with a waiting draft marks that draft `superseded`, and one reply is drafted covering both.
4. `unanswered_question` raises a `new_question` item, so the approval offers Save to FAQs (f-043).
5. The reply language (rule 6) is the detected language when it is `en`, `fr`, `de`, `es` or `it`, otherwise `en`; f-021 follow-ups use the same rule.
6. f-021 `run_followups` calls `draft_followup(lead)`, which drafts on the lead's last channel in the same way, with `purpose` `followup`; on WhatsApp outside the 24-hour window f-046 sends its template instead.
7. f-048 adds the front desk inbox and the approval screen to the host pages of the `email_reply` assist (f-022 `register_assist`), so a team member can ask for a fresh draft. In Mybizz-FDA, which does not have that assist (decision 47), asking for a fresh draft runs `draft_enquiry` again.

### 1.4 Routing and sending (f-048.4)

1. Every draft goes to f-049, which approves, sends or holds it under the approval mode; `needs_review` drafts are never sent without approval.
2. `urgency` `urgent`, or an extracted budget at or above `front_desk_high_value` (f-004, in the business currency; empty means never), raises an `urgent_enquiry` high-priority item and notifies, by in-app notification and email, the lead's assignee, else `front_desk_assignee` (f-004), and every Owner.
3. `send_reply(message)` sends on the enquiry's channel: email by f-018 `send_email` with `kind` `transactional` and `related_id` the message, in the enquiry's thread (forwarding mode replies from the client's address); `webform` by email to the address given, or SMS when only a phone was given; `webchat` by f-044; `whatsapp` by f-046; `sms` by f-047. Before sending it checks `do_not_contact` (an approved webchat reply is still shown in the chat, f-044 specification 1.2 step 4), `is_restricted`, `account_state.public` not `closed` (f-013; nothing is sent automatically while closed), the test copy hold (f-011), and `check_rate("send:" + channel, 40, 1 hour)` (f-009), which checks and raises the counter in one transaction; a refused send stays `approved` with the reason. After a send that is not a follow-up it calls f-021 `start_followup(lead_id)` for the contact's open lead and, in Mybizz-FDA, moves a lead at `new_enquiry` to `responded` with `move_lead_stage` (`mb-1-fda-f-016-a` rule 2).
4. A reply sent with no person's approval (f-049 `autonomous_low_risk`) ends with one line in its language: "Written by {business name}'s AI assistant."
5. A hard bounce or complaint of a front desk email (f-018 1.4 step 2) marks the reply `failed` and raises a `send_failed` item.

### 1.5 Timeline and personal data

1. `messages` register with f-016's timeline: each message shows on its contact with channel, direction, status and the user or AI that acted.
2. f-048 registers `messages` and `pending_bursts` with f-009 `register_personal_data`, found through the contact, erase mode `delete`.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_inbox` | Owner, Manager, Admin; Staff for the contacts of f-016 rule 7 and for enquiries assigned to them or to no one | Filters (channel, status, classification) | Threads | — |
| `get_thread` | As `list_inbox` | Contact or thread | Messages | `not_allowed` |
| `release_spam` | Team members | Message or email | Message | — |
| `redraft` | Team members | Message | New draft | `capped`, `restricted` |
| `save_front_desk_settings` | Owner, Manager | `front_desk_assignee`, `front_desk_high_value` | Settings | — |

Server-only: `receive_inbound`, `draft_enquiry`, `draft_followup`, `send_reply`. f-048 registers the check of the setup step `lead_rules` (f-003 `register_step`): the rules are saved.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `messages` | Inbox, timeline, f-049, f-021 | `receive_inbound`, drafting, f-049, `send_reply`, the channels' status events |
| `pending_bursts` | The burst task | `receive_inbound` |
| `channel_status` | Channel screens, f-049 | f-018, f-044, f-046, f-047 |
| `contacts`, `leads` (f-016) | Matching, routing | Through f-016 functions |

## 4. Integrations

None of its own: the AI through f-022, each channel through its feature.

## 5. Security

- Every message from outside is untrusted text: shown as text, never as HTML; the AI's answer is validated and claim-checked before use.
- No AI processing for restricted people; `do_not_contact` is absolute.
- Every action names the user, the AI or the system (Hard Rule 6); edits make new rows (Hard Rule 5).

## 6. Text and languages

Replies by rule 6; the opt-out confirmation and the AI line in the reply's language; screens in the user's language (f-006).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (lead rules and thresholds); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (campaigns are not replies); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (cancel requests about appointments); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (waiting out bursts of messages); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (recording each delivery once); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (retrying unprocessed messages); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-048/shared-f-048-schema]]](C:/dev/project-library-global/shared-features/shared-f-048/shared-f-048-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-048/tests]]](C:/dev/project-library-global/shared-features/shared-f-048/tests.md).
- **Topics:** messages; AI and voice; security.
