---
title: "shared-f-021-tests"
updated: "2026-12-28"
doc-id: "mb-0ea52a91"
type: test
tags: ["testing", "messages"]
aliases: ["mb-0ea52a91"]
---
# shared-f-021 — Acceptance tests

Shared by every product that uses f-021. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-021-AT-01 | Delay 48 hours, 2 attempts; an open lead whose customer has not replied for 49 hours | Run the hourly task | One follow-up is drafted on the same channel under the approval mode; `followup_count` is 1 | 1 | LG |
| f-021-AT-02 | The lead of AT-01 | The customer replies; run the task after 49 hours more | No further follow-up; `followup_count` is 0 | 2 | BR |
| f-021-AT-03 | A lead at 2 attempts with no reply | Run the task after the delay | No third follow-up; the lead is `stalled` | 2 | BR |
| f-021-AT-04 | Quiet leads: one `do_not_contact`, one restricted, one sample, and the account closed for a fourth business | Run the task | Nothing is drafted for any | 2, 3 | BR |
| f-021-AT-05 | A WhatsApp lead quiet for 30 hours who answered YES | Run the task | The follow-up uses an approved template | 4 | IN |
| f-021-AT-06 | A booking with a lead, assigned to Ben | Complete the booking | A follow-up draft for Ben is in the approval queue | 5 | IN |
| f-021-AT-07 | A Staff user and another's task | List tasks, and open the other's task | Only the user's own tasks are listed; the other is refused | 8 | SC |
| f-021-AT-08 | A task due at 10:00 | Run the reminder task at 10:15 twice | One email to the assignee; `reminded_at` set | 9 | LG |
| f-021-AT-09 | A rule: `booking_completed`, service Massage, wait 2 days, create a task | Complete a Massage booking and a Facial booking; run the task on day 2 | One task, for the Massage booking, with source `automation` | 10, 11 | LG |
| f-021-AT-10 | The rule of AT-09 | Fire the same event twice | One run | 12 | DM |
| f-021-AT-11 | A rule that sends an email | Fire its event for a contact without consent and one with `do_not_contact` | Neither receives it; both runs end `skipped` with the reason | 13, 14 | BR |
| f-021-AT-12 | A rule that enrols in a sequence | Fire its event for a restricted person | No enrolment; the run is `skipped` | 14 | SC |
| f-021-AT-13 | A sequence and a rule on `lead_captured` | Capture a lead | The contact is enrolled in the sequence and the rule's run is recorded, from one `fire_event` | 10 | IN |
| f-021-AT-14 | A rule on `customer_lapsed` that creates a task | The customer lapses, returns with a booking, and lapses again a year later | Two runs and two tasks | 10, 12 | BR |
| f-021-AT-15 | A contact who finished a sequence started by `lead_captured` | Repeat the same `fire_event` call | No new enrolment and no new run | 12 | DM |
| f-021-AT-16 | A task that reminded at its due time | Move its due time a day later, and separately reopen a completed task due in the past | Each reminds once more at its due time | 9 | LG |
| f-021-AT-17 | Runs of a rule | Open the rule's runs as the Owner, and as Staff | The Owner sees each run with its result; Staff are refused | 15 | SC |
| f-021-AT-18 | A contact with tasks and runs | Erase the person (f-009) | The contact's tasks and runs are gone | 16 | SC |
| f-021-AT-19 | The task and rule screens | Open them in the five languages | Every text is in that language | 17 | LG |
| f-021-AT-20 | Signed in as Manager | Save a task with a title, assignee, due time and notes, and no contact or lead; complete it; reopen it | It saves and is listed as open; completing sets `completed_at` and lists it as completed; reopening clears `completed_at` | 6 | LG |
| f-021-AT-21 | A product with every source of tasks | Create a task by hand, by an automation rule, by a feature's `create_task` and by voice | Four tasks, with `source` `manual`, `automation`, `system` and `voice` | 7 | IN |
| f-021-AT-22 | A task completed 91 days ago, one completed 89 days ago and an open task a year old | The nightly storage run | Only the task completed 91 days ago is deleted | 18 | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-021/specification]]](C:/dev/project-library-global/shared-features/shared-f-021/specification.md).
- **Topics:** testing; messages.
