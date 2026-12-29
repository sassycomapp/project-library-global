---
title: "shared-f-021-specification"
updated: "2026-12-28"
doc-id: "mb-86a8f492"
type: feature
tags: ["messages", "database", "business"]
aliases: ["mb-86a8f492"]
---
# shared-f-021 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Follow-up (f-021.1)

1. `run_followups` runs every hour (UTC). It selects open leads at `new_enquiry`, `responded` or `proposal_quote` whose `followup_due_at` (f-016) has passed, whose contact has sent no message since the business's last outbound message (f-048 `messages`), whose `followup_count` is below `followup_max_attempts`, and whose contact is not `do_not_contact`, not restricted (`is_restricted`, f-009) and not a sample row outside demo mode (f-015).
2. For each, it asks f-048 to draft a follow-up on the lead's last channel, in the customer's language (f-048's reply-language rule), and hands it to the approval mode (f-049); on WhatsApp outside the 24-hour window f-048 uses an approved template (f-046). It adds one to `followup_count` and sets `followup_due_at` to now plus `followup_delay_hours`.
3. When `followup_count` reaches `followup_max_attempts` and the delay passes with no reply, the lead moves to `stalled` (`move_lead_stage`, f-016) and `followup_due_at` is cleared.
4. Any inbound message of the contact clears `followup_due_at` and `followup_count` for that lead (f-048 calls `reset_followup(lead_id)`), and a reply from the business sets `followup_due_at` to now plus `followup_delay_hours` (f-048 `send_reply` calls `start_followup(lead_id)`).
5. When `account_state.public` is `closed` (f-013), the task drafts nothing; in a test copy f-048's sending holds anything for a non-team member (f-011).
6. On `booking_completed` for a booking with a lead (f-031), a follow-up draft for the assigned team member is added to the approval queue (f-049).

f-021 registers with f-003 `register_step` the check of the setup step `follow_up` (the delay and the maximum attempts are saved).

### 1.2 Tasks (f-021.2)

1. `save_task` creates or edits a task, and clears `reminded_at` when `due_at` changes; `complete_task` sets `completed_at`; `reopen_task` clears `completed_at` and `reminded_at`, so a moved or reopened task reminds again.
2. `create_task(title, assigned_to, due_at, contact, lead, notes, source)` is the server function other features call (f-023 voice, f-051 and others, and the automation action).
3. `list_tasks(filters)` returns open or completed tasks by due date, filtered by assignee, contact and status; Staff receive only their own.
4. `send_task_reminders` runs every 15 minutes (UTC): each open task whose `due_at` has passed and whose `reminded_at` is empty is emailed to its assignee through f-018 (`kind` `system`), and `reminded_at` is set.
5. f-021 registers the `tasks` card of f-005 (`register_card`).

### 1.3 Business events (f-021.3)

1. `register_event(name, label, fields)` registers a business event at start-up; `fields` are what a condition may test (for example `service_id`).
2. Every product registers `contact_created` and `payment_received` (f-016), `customer_lapsed` (f-016 lifecycle `at_risk`), `lead_captured` (f-020), `enquiry_received` (f-048), `invoice_overdue` (f-032) and `review_received` (f-024), and those of mb-2-subs, mb-3-cs and mb-4-ecom with automation also `booking_completed` (f-031). Product features register their own, for example `membership_joined`, `membership_payment_failed`, `membership_recovered`, `membership_paused`, `membership_cancel_requested` and `membership_ended` (mb-2-subs), `cart_abandoned` and `order_delivered` (mb-4-ecom).
3. `fire_event(name, contact, occurrence_id, fields)` is called once by the feature where the event happens. `occurrence_id` is unique to this occurrence of the event, made by the firing feature: the row's id for an event of a row (a payment, a booking, a lead), and `{contact_id}:{local date}` for a change of state (`customer_lapsed`). It calls f-019's `on_event(name, contact, occurrence_id)` for sequences and f-024's `on_event(name, contact, occurrence_id, fields)` for review requests, and writes one `automation_runs` row per active rule with that event, with `trigger_reference` `{name}:{occurrence_id}` and `due_at` the event time plus the rule's wait. The unique pair of rule and `trigger_reference` makes a repeated call for the same occurrence add nothing, while a later occurrence (a customer who lapses again a year later) starts the rule again.
4. In mb-1-fda, which has no f-019 or f-021.3, `fire_event` does nothing beyond f-021.1 step 6.

### 1.4 Automation rules (f-021.3)

1. `save_rule` sets the name, event, conditions (`service_id`, `segment_id`, `tag`), `wait_days` and actions; actions are `create_task` (title, assignee, due in days), `send_email` (subject and body in the business language, sender address), `enrol_sequence` (`campaign_id`) and `add_tag` (tag).
2. `run_automations` runs every 15 minutes (UTC). It claims each `pending` run whose `due_at` has passed (in one transaction, status `running`), re-reads the contact, and checks the conditions; a run whose conditions no longer hold ends `skipped`.
3. For `send_email` and `enrol_sequence` it first checks `is_restricted` (f-009); a restricted person's run ends `skipped` with that reason. `send_email` calls f-018 `send_email` with `kind` `marketing`; `enrol_sequence` calls f-019 `enrol_contacts`; `create_task` calls 1.2 step 2 with `source` `automation`; `add_tag` adds the tag (f-016).
4. Each action's outcome is written to `detail`; the run ends `success`, `skipped` (with the stop reason of f-018 or the condition) or `failed` (with the error, in `error_log`). Actions fire no event (rule 12).
5. A rule that is switched off leaves its pending runs `skipped`.

### 1.5 Personal data and sample rows

f-021 registers with f-009: `tasks` linked to the contact (`delete`) and `automation_runs` (`delete`). Sample contacts fire no event outside demo mode, and sample tasks are marked through f-015.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_tasks`, `save_task`, `complete_task`, `reopen_task`, `delete_task` | Owner, Manager, Admin; Staff own | Task fields | Tasks | `not_allowed` |
| `list_rules`, `save_rule`, `switch_rule`, `delete_rule` | Owner, Manager | Rule fields | Rules | `not_allowed`, `unknown_event` |
| `list_runs` | Owner, Manager | `rule_id`, dates | Runs | `not_allowed` |
| `save_follow_up_settings` | Owner, Manager | Delay, attempts | Settings | `not_allowed`, `invalid_setting` |

Server-only:

| Function | Used by | Does |
|---|---|---|
| `create_task` | f-023, f-051, product features, automation | 1.2 step 2 |
| `register_event`, `fire_event` | Every feature with an event | 1.3 |
| `reset_followup`, `start_followup` | f-048 | 1.1 step 4 |
| `register_voice_question`, `register_voice_form("task", …)`, `register_briefing_line` (f-023) | At start-up | Registers the tasks-due, open-tasks and overdue-tasks questions, the task voice form and the user's overdue tasks in the briefing ([[[default:shared-features/shared-f-023/specification]]](C:/dev/project-library-global/shared-features/shared-f-023/specification.md) 1.4, 1.5, 1.7) |
| `run_followups`, hourly; `send_task_reminders`, `run_automations`, every 15 minutes | Scheduled tasks | 1.1, 1.2, 1.4 |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `tasks` | Task screens, f-005 card | Task functions, `create_task` |
| `automation_rules` | `fire_event`, `run_automations` | Rule functions |
| `automation_runs` | `list_runs` | `fire_event`, `run_automations` |
| `leads` (f-016): `followup_due_at`, `followup_count`, `stage` | `run_followups` | `run_followups`, `reset_followup`, `start_followup` |
| `config` (f-004): `followup_delay_hours`, `followup_max_attempts` | `run_followups` | — |

## 4. Integrations

None of its own: messages through f-048, email through f-018.

## 5. Security

- Staff reach only their own tasks; rules and runs are the Owner's and Managers', checked on the server.
- No rule sends to a restricted person, to a `do_not_contact` contact or without marketing consent.

## 6. Text and languages

Screens are in the user's language (f-006). Follow-ups are in the customer's language by f-048's rule; rule emails and task reminders are in the business language and the assignee's language respectively.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-business-logic-race-conditions]]](C:/dev/project-library-global/security-global/threat-models/sec-business-logic-race-conditions.md) (a rule runs once per event); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (follow-ups, reminders and rule runs); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (claiming a run once); [[[default:shared-features/shared-f-016/specification]]](C:/dev/project-library-global/shared-features/shared-f-016/specification.md) (lead follow-up fields); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (drafting the follow-up); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (the approval queue); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (reminders and rule emails); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (sequence events and enrolment); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md) (review request events); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the follow_up setup step); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the tasks card); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (restriction check); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-021/shared-f-021-schema]]](C:/dev/project-library-global/shared-features/shared-f-021/shared-f-021-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-021/tests]]](C:/dev/project-library-global/shared-features/shared-f-021/tests.md).
- **Topics:** messages; database; business.
