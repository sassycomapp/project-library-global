---
title: "shared-f-046-tests"
updated: "2026-12-28"
doc-id: "mb-244dba74"
type: test
tags: ["messages", "testing"]
aliases: ["mb-244dba74"]
---
# shared-f-046 — Acceptance tests

Shared by every product that uses f-046. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-046-AT-01 | `whatsapp_available` false | Open the wizard and Settings → Channels | No WhatsApp step or screen | 1 | LG |
| f-046-AT-02 | Available; a Meta test account | Connect through Embedded Signup | Token in the Vault; templates submitted; status `connected`; the test message arrives | 2 | IN |
| f-046-AT-03 | A number used in the WhatsApp Business app | Connect by the coexistence path; send from the phone app | Connected without re-registering; the phone message shows as sent from the phone | 2 | IN |
| f-046-AT-04 | Any instance | Search its settings, Vault and code for the Meta app secret | Not present | 3 | SC |
| f-046-AT-05 | A webhook with a bad signature at the relay | Send it | Refused by Mgmt; nothing reaches the instance | 3 | SC |
| f-046-AT-06 | A relayed event naming another phone number id | Post it to the instance | Refused; nothing stored | 3 | SC |
| f-046-AT-07 | The instance down for 10 minutes | A customer writes | Meta retries; the message is stored once when the instance is back | 3 | BR |
| f-046-AT-08 | Connected | A customer sends a voice note in Spanish | Stored as text marked as a voice note; no audio kept | 4 | LG |
| f-046-AT-09 | Connected | A customer sends a 3 MB photo and a 9 MB video | The photo in the client's storage and the inbox; the video noted, and the customer asked to write | 4 | BR |
| f-046-AT-10 | A file declared `application/pdf` holding an executable | Receive it | Not stored; handled as another kind | 4 | SC |
| f-046-AT-11 | A contact with two WhatsApp photos | Erase the contact (f-009) | Both files deleted from the client's storage | 4 | SC |
| f-046-AT-12 | Last customer message 2 hours ago | Approve a reply | Sent as text | 5 | LG |
| f-046-AT-13 | Last customer message 30 hours ago | Approve a reply | `reply_waiting` sent; the reply held; sent at once when the customer answers | 5 | BR |
| f-046-AT-14 | A WhatsApp lead quiet for 30 hours who answered YES | Run the follow-up task | `enquiry_follow_up` template sent | 5 | IN |
| f-046-AT-15 | A contact who was asked and has not answered YES | Run the follow-up task outside the window | No WhatsApp template; the other channel used | 6 | BR |
| f-046-AT-16 | A new conversation | The first reply is sent | It ends with the line asking for YES and naming STOP, in the customer's language | 6 | IN |
| f-046-AT-17 | A customer sends "STOP" | Then a follow-up falls due | `do_not_contact` set; nothing sent | 6 | SC |
| f-046-AT-18 | A customer asks for a poem unrelated to the business | Draft a reply | The reply keeps to the business's own services | 7 | BR |
| f-046-AT-19 | Meta pauses `enquiry_follow_up` | The webhook arrives | Template `paused`; a high-priority item | 8 | BR |
| f-046-AT-20 | Connected | The Owner disconnects | Token deleted; Mgmt's registry entry gone; a later approval sends nothing | 9 | SC |
| f-046-AT-21 | A 5,000-character reply in the window | Approve it | `too_long`; returned for editing | 5 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-046/specification]]](C:/dev/project-library-global/shared-features/shared-f-046/specification.md).
- **Topics:** messages; testing.
