---
title: "shared-f-023-tests"
updated: "2026-12-18"
doc-id: "mb-f3f39291"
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
