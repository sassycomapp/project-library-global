---
title: "shared-f-023-tests"
updated: "2026-12-28"
doc-id: "mb-f3f39291"
type: test
tags: ["testing", "AI and voice"]
aliases: ["mb-f3f39291"]
---
# shared-f-023 — Acceptance tests

Shared by every product that uses f-023. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-023-AT-01 | A Staff user on a PC and on a phone; a Customer | Open WhatsUp on each | The same view on PC and phone; no app installed; the Customer is refused | 1 | SC |
| f-023-AT-02 | A platform instance | Speak a question and inspect the calls | Transcription and speech went through Mgmt's gateway; no key in the instance | 2 | IN |
| f-023-AT-03 | Business language French, voice Rémi; a user in German, another in French | Each asks the same question | The German user hears German in Vicki; the French user hears French in Rémi | 3 | LG |
| f-023-AT-04 | Polly does not answer | Ask a question | The device's voice speaks the answer in the user's language | 3 | IN |
| f-023-AT-05 | Answer switch on Text | Ask a question | The answer is shown, not spoken | 4 | LG |
| f-023-AT-06 | The blog editor | Say "Draft a post about winter skin care" | The blog draft assist runs; the result waits in the helper | 5 | LG |
| f-023-AT-07 | — | Say "Create a task: call Priya on Thursday" | A task due Thursday, source `voice`, linked to Priya, confirmed aloud | 6 | LG |
| f-023-AT-08 | A Staff user | Ask for this week's revenue | The answer gives only what Staff see on screen | 7 | SC |
| f-023-AT-09 | — | Say "Show me unpaid invoices" | The invoice list opens filtered to unpaid | 7 | LG |
| f-023-AT-10 | Two contacts named Sarah | Say "New booking, Sarah, Swedish massage, Friday 2pm" | The booking form opens with service and time filled, the contact field highlighted; nothing is saved until confirmed | 8 | BR |
| f-023-AT-11 | Real data | Ask "Who are my top 5 customers by spend?" and inspect the AI request | Figures and labels only; the answer shown names the customers | 9 | SC |
| f-023-AT-12 | — | Ask "What payments came in today?", then "And last week?" | The second answer is about last week's payments | 10 | LG |
| f-023-AT-13 | First sign-in of the day | Sign in | A pop-up offers Play, Read and Not now; nothing plays; Play speaks a summary of 20 to 30 seconds | 11 | LG |
| f-023-AT-14 | Briefing switched off | Sign in the next day | No pop-up | 11 | LG |
| f-023-AT-15 | A session | Inspect the database, the logs and the gateway's records | No audio, transcript or answer is stored; `ai_usage` holds purposes and outcomes | 12 | SC |
| f-023-AT-16 | — | Ask "What is the weather tomorrow?" | A message naming the kinds of questions WhatsUp answers, shown and spoken | 13 | LG |
| f-023-AT-17 | The client's AI and voice limit reached | Open WhatsUp and ask a question | Typing is offered; the answer is spoken by the device's voice | 3, 13 | BR |
| f-023-AT-18 | A demo user with 10 voice answers today | Ask once more | The answer shows as text with the demo-limit notice | 14 | BR |
| f-023-AT-19 | Two months of real bookings | Ask "Which days are my busiest?" | The answer says what is missing | 9, 13 | BR |
| f-023-AT-20 | A phone, signed in | Add the shortcut; tap it | WhatsUp opens with one tap | 15 | LG |
| f-023-AT-21 | A PC, any team screen | Tap the sidebar button | WhatsUp opens | 16 | LG |
| f-023-AT-22 | The AI helper on a service | Speak the request, correct one word, run it | The field shows the spoken words; the corrected text is used | 17 | LG |
| f-023-AT-23 | A typed request; then a spoken one, switch on Both | Run each; tap read aloud on the first | The first is read only on the tap; the second is spoken at once | 18 | LG |
| f-023-AT-24 | Any screen | Say "Add a task to update the services page" | A task for the user with no due date | 19 | LG |
| f-023-AT-25 | Bookings this week | Ask for tomorrow, Friday, the next appointment, the first customer today, and when Sarah last booked | Each answer matches the calendar | 20 | LG |
| f-023-AT-26 | Three payments today | Ask "What payments came in today?" | Three payments and their total | 21 | LG |
| f-023-AT-27 | Payments this week | Ask for this week's revenue | The same figure as the dashboard | 22 | LG |
| f-023-AT-28 | One unpaid invoice of Naledi | Ask which are outstanding, then "Has Naledi paid?" | The invoice and total; then no | 23 | LG |
| f-023-AT-29 | One task due, one overdue | Ask for each | Each task is named | 24 | LG |
| f-023-AT-30 | A contact named Thabo | Ask how many customers; ask Thabo's number and inspect the AI request | Both are right; the number is not in the request | 25 | SC |
| f-023-AT-31 | A Staff user | Say "Open the blog editor" | Refused in plain words, as on screen | 26 | SC |
| f-023-AT-32 | One contact named Sarah Johnson | Say "New booking, Sarah Johnson, Swedish massage, Friday 2pm" | The form is filled; nothing is saved before confirming | 27 | BR |
| f-023-AT-33 | No contact named Thabo | Say "New contact, Thabo Nkosi, thabo at example dot com, referred by Naledi" | Name, email address and referrer are filled | 28 | LG |
| f-023-AT-34 | A contact named Makena Ltd | Say "Invoice for 3 hours consulting at 80 pounds for Makena Ltd" | One line of 3 at £80; tax and total come from the invoice | 29 | BR |
| f-023-AT-35 | Any screen | Say a task and ask to check it first | The task form opens filled in; nothing is saved before confirming | 30 | LG |
| f-023-AT-36 | One known customer | Speak a quote; confirm | A draft quote; nothing is sent | 31 | BR |
| f-023-AT-37 | Sample data | Ask for the best service by revenue | It matches the report | 32 | DM |
| f-023-AT-38 | Sample data | Compare this month with last | Money and per cent match the report | 33 | DM |
| f-023-AT-39 | Sample data | Ask which service has most cancellations | It matches the bookings | 34 | DM |
| f-023-AT-40 | Four completed bookings of £50, £50, £100 and £200; one cancelled | Ask for the average booking value | £100 | 35 | BR |
| f-023-AT-41 | Sample data | Ask for the top 3 customers | Three, by spend | 36 | DM |
| f-023-AT-42 | A customer last booked 70 days ago | Ask for no booking in more than 60 days; then without a number | Named the first time; not the second | 37 | BR |
| f-023-AT-43 | 10 customers last month, 6 of them again this month | Ask for retention | 60% | 38 | BR |
| f-023-AT-44 | Two customers from a landing page | Ask who came from it | The two are named | 39 | LG |
| f-023-AT-45 | Five leads this week | Ask how many | Five | 40 | LG |
| f-023-AT-46 | Two campaigns | Ask for the best click rate | The right campaign; no open rate is given | 41 | LG |
| f-023-AT-47 | Three posts published this month, one draft | Ask how many | Three | 42 | LG |
| f-023-AT-48 | Sample data | Ask "Am I on track?" | Month to date against the same day and the total of last month | 43 | DM |
| f-023-AT-49 | Sample data | Ask for the busiest days | They match the bookings | 44 | DM |
| f-023-AT-50 | Sample data | Ask for the popular times | They match the bookings | 45 | DM |
| f-023-AT-51 | Thursdays nearly full | Ask whether to open more on Thursdays | Advice with the figures; working hours unchanged | 46 | BR |
| f-023-AT-52 | Two bookings today | Read the briefing | Two, and the first one's time | 47 | LG |
| f-023-AT-53 | Two unpaid invoices; an Owner, and a user who may not see invoices | Read the briefing as each | The Owner gets number, total and oldest; the other gets nothing of invoices | 48 | SC |
| f-023-AT-54 | Another user's overdue task and the user's own | Read the briefing | Only the user's own | 49 | SC |
| f-023-AT-55 | One lead before the last briefing, one after | Read the briefing | Only the later one | 50 | BR |
| f-023-AT-56 | One high-priority item | Read the briefing | It is named | 51 | LG |
| f-023-AT-57 | After an answer about unpaid invoices | Say "Send Naledi a reminder" | A task is created; no message is sent | 52 | BR |
| f-023-AT-58 | A phone or PC with Chrome, Edge, Safari or Firefox | In each, speak a question and play the answer | The speech is turned into text and the answer plays | 1 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-023/specification]]](C:/dev/project-library-global/shared-features/shared-f-023/specification.md).
- **Topics:** testing; AI and voice.
