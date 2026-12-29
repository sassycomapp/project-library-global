---
title: "shared-f-048-tests"
updated: "2026-12-28"
doc-id: "mb-1cdafb55"
type: test
tags: ["messages", "testing"]
aliases: ["mb-1cdafb55"]
---
# shared-f-048 — Acceptance tests

Shared by every product that uses f-048. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-048-AT-01 | Any channel | The same message is delivered twice | One `messages` row | 1 | DM |
| f-048-AT-02 | A received message | Process, draft and approve it | The inbound body is unchanged; the draft and the edit are separate rows | 1 | DM |
| f-048-AT-03 | WhatsApp | Three messages from one number within 10 seconds | One enquiry, one draft; all three share `burst_head_id` | 2 | LG |
| f-048-AT-04 | SMS | "stop" | `do_not_contact` set; one confirmation text; no draft | 3 | SC |
| f-048-AT-05 | Email | "STOP" | `do_not_contact` set; no email sent | 3 | SC |
| f-048-AT-06 | A WhatsApp message "STOPP" | Receive it | `do_not_contact` set; one confirmation | 3 | IN |
| f-048-AT-07 | A booking reminder sent by SMS | The customer replies "Cancel" | A draft or an item for the team; `do_not_contact` not set | 3 | BR |
| f-048-AT-08 | An unknown phone number | Receive an SMS | One new contact with the E.164 number; a lead when classified `new_lead` | 4 | LG |
| f-048-AT-09 | A contact with an open lead and a follow-up due | The contact writes | `reset_followup` clears the follow-up; no new lead | 4 | BR |
| f-048-AT-10 | A new enquiry | Process it | `enquiry_received` fired once with the message id | 4 | IN |
| f-048-AT-11 | A valid enquiry | Draft | Classification, urgency, summary stored; the draft in `draft` with `ai_generated` | 5 | LG |
| f-048-AT-12 | The AI returns a classification outside the list | Draft | `ai_error` item; no draft used | 5 | BR |
| f-048-AT-13 | The AI marks `commitment` | Draft | `needs_review` with reason `commitment` | 5 | BR |
| f-048-AT-14 | A message in Italian | Draft | The draft in Italian | 6 | IN |
| f-048-AT-15 | A message in Portuguese | Draft | The draft in English | 6 | IN |
| f-048-AT-16 | A restricted contact | Receive a message | No AI call; an `approve_reply` item without a draft | 7 | SC |
| f-048-AT-17 | The AI ceiling reached | Receive a message | No AI call; the enquiry waits for a team member | 7 | BR |
| f-048-AT-18 | An email in SES spam | Release it from the Spam list | Processed as a new enquiry | 8 | LG |
| f-048-AT-19 | `urgent` enquiry; lead assigned to Staff A | Draft | High-priority item; Staff A and every Owner notified | 9 | LG |
| f-048-AT-20 | `front_desk_high_value` 1,000; budget 1,500 | Draft | `urgent_enquiry` item | 9 | BR |
| f-048-AT-21 | A web form enquiry with a phone only | Approve the reply | Sent by SMS | 10 | LG |
| f-048-AT-22 | 40 replies sent by WhatsApp this hour | Approve another | Not sent; stays `approved` with the reason | 10 | BR |
| f-048-AT-23 | Mode `autonomous_low_risk`; a booking confirmation | Sent without approval | Ends with the AI assistant line | 10 | LG |
| f-048-AT-24 | A contact with messages | Erase the person (f-009) | Their messages and bursts deleted | 11 | SC |
| f-048-AT-25 | Sample data, outside demo mode | Ask about services | No sample row in the draft | 12 | DM |
| f-048-AT-26 | A message holding `<img onerror=…>` | Open it in the inbox | Shown as text | 5 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-048/specification]]](C:/dev/project-library-global/shared-features/shared-f-048/specification.md).
- **Topics:** messages; testing.
