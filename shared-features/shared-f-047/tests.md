---
title: "shared-f-047-tests"
updated: "2026-12-28"
doc-id: "mb-d62fb181"
type: test
tags: ["messages", "testing"]
aliases: ["mb-d62fb181"]
---
# shared-f-047 — Acceptance tests

Shared by every product that uses f-047. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-047-AT-01 | SMSGate on an Android phone in cloud mode | Enter the details and connect | Vault entries set; webhooks registered; the test text arrives; status `connected` | 1 | IN |
| f-047-AT-02 | Wrong password | Connect | `auth_failed`; nothing registered | 1 | BR |
| f-047-AT-03 | Connected | Inspect a message as SMSGate's cloud receives it | The text is encrypted | 2 | SC |
| f-047-AT-04 | A webhook with a wrong signature | Post it | 401; nothing stored | 2 | SC |
| f-047-AT-05 | A correctly signed webhook 10 minutes old | Post it again | Refused | 2 | SC |
| f-047-AT-06 | Connected | A customer texts the number | One `inbound` message, matched to the contact by number; a draft follows | 3 | LG |
| f-047-AT-07 | The same SMSGate message id twice | Receive both | Stored once | 3 | DM |
| f-047-AT-08 | A 700-character reply | Approve it | `too_long`; returned for editing | 4 | BR |
| f-047-AT-09 | Any screen | Look for a bulk or broadcast text action | None exists | 4 | SC |
| f-047-AT-10 | A customer texts "Stop" | Then a follow-up falls due | `do_not_contact` set; nothing sent | 5 | SC |
| f-047-AT-11 | The phone switched off | Wait 30 minutes | Status `disconnected`; one high-priority item | 6 | BR |
| f-047-AT-12 | Phone off; two replies approved | Switch the phone on | Both sent in order; the item closed | 6 | LG |
| f-047-AT-13 | A reply approved 26 hours before the phone returns | The phone returns | Not sent; waits for a team member | 6 | BR |
| f-047-AT-14 | A send fails at the carrier | `sms:failed` arrives | Message `failed`; an item | 6 | BR |
| f-047-AT-15 | Opening the SMS step | Read it | The notice shows the carrier terms and the install from outside Google Play, and must be accepted before connecting | 7 | LG |
| f-047-AT-16 | Connected | Disconnect | Webhooks deleted; Vault entries gone; a later approval sends nothing | 8 | SC |
| f-047-AT-17 | A business in German | A customer texts in Italian | The reply drafted in Italian | 3 | IN |

## Links

- **Built from:** [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md); [[[default:shared-features/shared-f-047/specification]]](C:/dev/project-library-global/shared-features/shared-f-047/specification.md).
- **Topics:** messages; testing.
