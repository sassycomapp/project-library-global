---
title: "shared-f-019-specification"
updated: "2026-12-28"
doc-id: "mb-29b26302"
type: feature
tags: ["marketing", "messages", "database"]
aliases: ["mb-29b26302"]
---
# shared-f-019 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Campaigns

1. Customers & Marketing → Campaigns lists every campaign with its type, status, enrolled or recipient count and its figures for the last 30 days.
2. The editor sets the name, type, segment or every contact, sender address and emails. Each email has a subject, a body in the email editor and, in a sequence, its delay in days; the merge fields are `{first_name}`, `{business_name}` and, in a sequence, any field a feature registers for its trigger event; every link in the body is an ordinary link.
3. A sequence also has a trigger event, an optional exit event and a send hour (default 09:00 by the business's time zone). A broadcast has a send time, or now.
4. `send_test(campaign_id, step)` sends one email to the signed-in user's own address, with "Test" in the subject.
5. Status: `draft` → `scheduled` (a broadcast with a time) or `active` (a sequence) → `paused` ↔ `active` → `completed` (a broadcast sent, or a sequence stopped). Only a draft or paused campaign is edited; a sent email cannot be changed.

### 1.2 Ready-made sequences

`load_ready_made(product, business_language)` is called by f-003's `complete_step` and writes the product's sequences of rule 5 as drafts, in the business language, from `sequences/{product}.json`, which holds each sequence's trigger, exit event, delays, subjects and bodies in the five languages. Each has `template_key` set; loading twice adds nothing.

### 1.3 Trigger events and enrolment

1. Trigger and exit events are the business events of f-021 ([[[default:shared-features/shared-f-021/specification]]](C:/dev/project-library-global/shared-features/shared-f-021/specification.md), 1.3): registered with `register_event` and fired once with `fire_event` by the feature where they happen.
2. `on_event(name, contact_id, occurrence_id)`, called by `fire_event`, enrols the contact in every active sequence with that trigger, writing `occurrence_id` on the enrolment and refusing a second enrolment in a sequence with the same `occurrence_id`, and ends the contact's enrolments in every sequence with that exit event (`exit_reason` `exit_event`).
3. `enrol_contacts(campaign_id, contact_ids)` enrols by hand, from a segment (`segment_contact_ids`, f-016), or from an automation rule (f-021 `enrol_sequence`).
4. A contact is not enrolled when already enrolled in that sequence, when `is_restricted` (f-009) is true, or when it is a sample row (f-015) outside demo mode. Enrolment writes `contact_campaigns` with `next_step` 1 and `next_send_at` from the first delay and the send hour.

### 1.4 Sending

1. `send_due_campaigns` runs every 15 minutes (UTC) as a background task:
   - each scheduled broadcast whose time has come: in one transaction, status `sending` and one `contact_campaigns` row per recipient of its segment, leaving out the contacts of 1.3 step 4, with `next_step` 1 and `next_send_at` now; the broadcast is `completed` when no enrolment of it is left `enrolled`;
   - each `enrolled` row of a sending broadcast or an active sequence whose `next_send_at` has passed, in batches within the SES sending rate: the next email, then `next_step` and `next_send_at` move on; after the last email the enrolment is `completed`.
2. Each run claims an enrolment before sending it: in one transaction it checks that the row is still `enrolled` with `next_send_at` due and sets `claimed_until` to 15 minutes ahead; a row with `claimed_until` in the future is skipped. Only the run that made the claim sends, and it moves `next_step` and `next_send_at` on and clears `claimed_until` in the same transaction as recording the send. Overlapping runs and reruns therefore never send an email twice, and a broadcast stopped part-way resumes with its remaining recipients. The SES call itself is made outside any transaction, after the claim: a database transaction cannot include an email already sent. A run that fails between sending and recording leaves the claim to expire, so that email may be sent once more; this is the only case of a repeat.
3. Before each email, `is_restricted` is checked again; a restricted contact's enrolment ends (`exit_reason` `restricted`).
4. Each email goes through f-018's `send_email` with `kind` `marketing`, `related_id` the campaign and the step, and the unsubscribe token of the contact and the campaign. A result `stopped` for `suppressed`, `do_not_contact` or `no_consent` ends the contact's enrolment with that reason; `paused`, `suspended`, `test_copy`, `demo` and `consent_pending` leave it `enrolled`, its claim cleared, to try again at the next run.
5. A broadcast whose recipient count added to the month's marketing email passes 25,000 cannot be scheduled or sent (`over_monthly_limit`); the editor shows both figures (rule 6).

### 1.5 Events and figures

1. f-018 passes each delivery, bounce, complaint, click and unsubscribe of a marketing email to `record_campaign_event(campaign_id, contact_id, kind, url)`. A click writes `campaign_clicks`; every event adds to the day's `campaign_metrics` row; an unsubscribe also ends the contact's enrolments.
2. The SES configuration set tracks clicks and publishes no open events (f-018 specification 1.1, decision 31).
3. `payment_received` (1.3) also checks the contact's clicks: a payment within 7 days of the contact's last click in a campaign adds one conversion and the payment's amount to that campaign's day (rule 10). A payment is counted for one campaign only, the most recently clicked.
4. f-019 registers with f-005: `register_alert("high_unsubscribe", "f-019", check_unsubscribes)` (rule 11).

### 1.6 Personal data and sample rows

f-019 registers with f-009: `contact_campaigns` and `campaign_clicks` (`delete`). Figures in `campaign_metrics` hold no person. Sample contacts are never enrolled outside demo mode, and sample campaigns from f-015 show with their results on the team's screens and count in no usage figure (f-015 rule 11).

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_campaigns`, `get_campaign` | Owner, Manager | Filters / id | Campaigns with figures | `not_allowed` |
| `save_campaign`, `delete_campaign` | Owner, Manager | Campaign and emails | The campaign | `not_allowed`, `not_editable`, `sender_not_verified`, `marketing_off` |
| `schedule_broadcast`, `activate_sequence`, `pause_campaign`, `stop_campaign` | Owner, Manager | `campaign_id`, time | Status | `not_allowed`, `over_monthly_limit`, `marketing_off` |
| `send_test` | Owner, Manager | `campaign_id`, step | — | `not_allowed` |
| `enrol_contacts`, `end_enrolment` | Owner, Manager | Ids | Counts | `not_allowed` |
| `get_campaign_figures` | Owner, Manager | `campaign_id`, dates | Figures by day | `not_allowed` |

Server-only:

| Function | Used by | Does |
|---|---|---|
| `register_merge_field(name, event, fn)` | Features, at start-up | Offers a merge field to sequences triggered by `event`; `fn(contact_id, occurrence_id)` gives its value at each send |
| `on_event` | f-021 `fire_event` | 1.3 step 2 |
| `enrol_contacts` | f-020, f-021 | 1.3 step 3 |
| `load_ready_made` | f-003 | 1.2 |
| `send_due_campaigns` | Scheduled task, every 15 minutes | 1.4 |
| `record_campaign_event` | f-018 | 1.5 |
| `register_insight("campaign_results", …)`, `register_voice_screen("campaigns", …)` (f-023) | At start-up | Registers the campaigns screen and the campaign-results insight ([[[default:shared-features/shared-f-023/specification]]](C:/dev/project-library-global/shared-features/shared-f-023/specification.md) 1.6) |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `email_campaigns`, `campaign_emails` | Editor, sending | Editor, `load_ready_made` |
| `contact_campaigns` | Sending | Enrolment, sending, events |
| `campaign_clicks` | Conversions | `record_campaign_event` |
| `campaign_metrics` | f-005, the campaign page | `record_campaign_event`, conversions |
| `segments`, `contacts` (f-016) | Enrolment, broadcasts | — |

## 4. Integrations

Amazon SES through f-018 only. No outside email marketing service holds the client's contacts.

## 5. Security

- Only the Owner and Managers reach campaigns, checked on the server.
- A test email goes only to the signed-in user's own address.
- Every send passes f-018's checks; f-019 adds the restriction check.

## 6. Text and languages

Screens are in the user's language (f-006). Campaign emails are in the business language; the ready-made sequences exist in all five languages.

## Links

- **Governs:** [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the monthly limit); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (consent and unsubscribe law); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (sending due campaigns every 15 minutes); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (the sending task); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (claiming an enrolment once); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (send_email and delivery events); [[[default:shared-features/shared-f-021/specification]]](C:/dev/project-library-global/shared-features/shared-f-021/specification.md) (business events that enrol and end); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (loading ready-made sequences); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the unsubscribe alert); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data and restriction); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md); [[[default:shared-features/shared-f-019/shared-f-019-schema]]](C:/dev/project-library-global/shared-features/shared-f-019/shared-f-019-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-019/tests]]](C:/dev/project-library-global/shared-features/shared-f-019/tests.md).
- **Topics:** marketing; messages; database.
