---
title: "shared-f-007-specification"
updated: "2026-12-17"
doc-id: "mb-ad8233a5"
---
# shared-f-007 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Sending a Help message

1. The Help button opens the Help form over the current page: type, subject, message, screenshot, and the notice of rules 3 and 8.
2. `send_help_message` checks the inputs and the day's limit, adds the details of rule 2, and sends the message to Mgmt through the instance's channel to Mgmt (f-012), authenticated by the instance's `event_push_token` (f-002 specification 1.1).
3. Mgmt answers with the ticket's reference number (`T-` and six digits), which the form shows.
4. When Mgmt cannot be reached, the message is saved in `help_outbox`; `send_help_outbox` retries it every 15 minutes, and deletes the row once Mgmt accepts it; the Help view shows it as waiting until Mgmt accepts it, then shows its reference number.

### 1.2 The Help view

1. `list_my_tickets` asks Mgmt for the user's tickets (every ticket of the instance for the Owner), newest first, 20 at a time, with each ticket's reference, type, subject, status (`open` / `answered` / `closed`) and date of last reply.
2. `get_ticket` asks Mgmt for one ticket and its thread; `reply_to_ticket` adds the user's reply.
3. When Mybizz replies, Mgmt emails the user and sends a notification to that user through f-077; the notification opens the ticket.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `send_help_message` | Owner, Manager, Admin, Staff | `type` (`problem` / `feedback`), `subject`, `message`, `screenshot` | The reference, or `waiting` | `not_allowed`, `field_invalid`, `file_type`, `file_too_large`, `daily_limit` |
| `list_my_tickets` | Owner, Manager, Admin, Staff | `cursor` | Tickets of 1.2 step 1 | `not_allowed`, `mgmt_unavailable` |
| `get_ticket` | Owner, Manager, Admin, Staff | `reference` | The ticket and its thread | `not_allowed`, `not_found`, `mgmt_unavailable` |
| `reply_to_ticket` | Owner, Manager, Admin, Staff | `reference`, `message`, `screenshot` | — | `not_allowed`, `ticket_closed`, `field_invalid`, `daily_limit`, `mgmt_unavailable` |

Server-only: `send_help_outbox`, a scheduled task every 15 minutes (1.1 step 4).

Mgmt returns only the calling instance's tickets; the instance's server filters them by user (rule 6), as section 5 sets out.

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| Mgmt's ticket tables (`mb-5-mgmt` f-078) | `list_my_tickets`, `get_ticket` | `send_help_message`, `reply_to_ticket` |
| `help_outbox` | `send_help_outbox`, `list_my_tickets` (waiting messages) | `send_help_message` when Mgmt cannot be reached; `send_help_outbox` deletes on acceptance |
| `users` (f-001) | `send_help_message` (name, email, role) | — |

## 4. Integrations

- Mgmt, through the channel of f-012.

## 5. Security

- **Role scope:** as section 2 and rule 6.
- **Which instance:** Mgmt identifies the calling instance by that instance's own token (`event_push_token`, one per instance, f-002 specification 1.1) and returns only that instance's tickets. A token shared by several instances is not allowed, since it would let one instance read another client's tickets.
- **Which user:** the instance's server filters the tickets Mgmt returns: a user sees their own, the Owner every ticket of the instance (rule 6).
- **Data leaving the instance:** only the fields of rule 2; no record of the client's is attached automatically.
- **Uploads:** the screenshot is checked by type from the file's content, never sent as SVG.
- **Limits:** rule 9 against misuse.

## 6. Text and languages

The Help form, the Help view and every message of f-007 exist in English, French, German, Spanish and Italian, in the user's language (f-006). The user's own text is sent as written; Mybizz answers in English or in the user's language where it can.
