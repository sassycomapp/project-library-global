---
title: "shared-f-023-scope"
updated: "2026-12-28"
doc-id: "mb-b394f335"
type: feature
tags: ["AI and voice", "screens", "reports"]
aliases: ["mb-b394f335"]
---
# shared-f-023 — Scope

## Purpose

WhatsUp lets a team member run the business by speaking, on a PC or a phone, with no app to install and no outside messaging service: speak to an assist, create a task, ask a question and hear the answer, fill a form by voice, ask for figures and advice, and hear a short morning briefing.

## Parts

| Part | Name | Rules |
|---|---|---|
| f-023.1 | WhatsUp | 1, 2, 12, 13, 14 |
| f-023.2 | WhatsUp shortcut | 1, 15 |
| f-023.3 | WhatsUp sidebar button | 1, 16 |
| f-023.4 | Voice input | 5, 17 |
| f-023.5 | Spoken result | 4, 18 |
| f-023.6 | Voice tasks | 6, 19 |
| f-023.7 | Booking questions | 7, 20 |
| f-023.8 | Payment questions | 7, 21 |
| f-023.9 | Revenue questions | 7, 22 |
| f-023.10 | Invoice questions | 7, 23 |
| f-023.11 | Task questions | 7, 24 |
| f-023.12 | Customer questions | 7, 25 |
| f-023.13 | Open by voice | 7, 26 |
| f-023.14 | Voice booking form | 8, 27 |
| f-023.15 | Voice contact form | 8, 28 |
| f-023.16 | Voice invoice form | 8, 29 |
| f-023.17 | Voice task form | 8, 30 |
| f-023.18 | Voice quote form | 8, 31 |
| f-023.19 | Revenue by service | 9, 32 |
| f-023.20 | Revenue comparison | 9, 33 |
| f-023.21 | Cancellations by service | 9, 34 |
| f-023.22 | Average booking value | 9, 35 |
| f-023.23 | Top customers | 9, 36 |
| f-023.24 | Lapsed customers | 9, 37 |
| f-023.25 | Customer retention | 9, 38 |
| f-023.26 | Lead sources | 9, 39 |
| f-023.27 | Lead count | 9, 40 |
| f-023.28 | Campaign results | 9, 41 |
| f-023.29 | Blog post count | 9, 42 |
| f-023.30 | Revenue progress | 9, 43 |
| f-023.31 | Busiest days | 9, 44 |
| f-023.32 | Popular time slots | 9, 45 |
| f-023.33 | Availability advice | 9, 46 |
| f-023.34 | Morning briefing | 11 |
| f-023.35 | Briefing bookings | 11, 47 |
| f-023.36 | Briefing invoices | 11, 48 |
| f-023.37 | Briefing tasks | 11, 49 |
| f-023.38 | Briefing leads | 11, 50 |
| f-023.39 | Briefing flagged items | 11, 51 |
| f-023.40 | Briefing switch | 11 |
| f-023.41 | Follow-up questions | 10, 52 |
| f-023.42 | Natural-sounding voice | 3 |
| f-023.43 | Backup voice | 3 |
| f-023.44 | Answer switch | 4 |

Which products use each part is in the register. Rules 1, 2, 7, 12 and 13 apply to every part.

## Rules

### WhatsUp as a whole

1. WhatsUp is the same on a PC and a phone: a sidebar button on a PC, a home screen shortcut on a phone; no app is installed and no messaging service (WhatsApp or other) is used. Every team member may use it; Customers may not.
2. The user taps the microphone and speaks. The speech is turned into text by Groq Whisper and answered by the AI layer (f-022), both through Mgmt's AI and voice gateway (`mb-5-mgmt` f-079).
3. WhatsUp understands and answers each team member in that user's own language (f-006, decision 26). Spoken answers use Amazon Polly's neural voice for that language: the client's chosen voice where it is the business language, otherwise the language's default voice (decision 21). If Polly does not answer, or the client's AI and voice limit is reached, the device's own voice speaks in the same language. No voice is cloned or imitated.
4. One switch per user, in plain sight in WhatsUp and the AI helper, sets answers as Text, Voice or Both (default Both); Text is the one-tap mute.
5. A user can speak to any AI assist instead of typing (f-022).
6. A user can create a task by voice (f-021); the task is confirmed aloud.
7. A user can ask a question and hear the answer, or ask to open a screen. Each feature offers its own questions; an answer shows only what the user's role may see on screen.
8. A user can speak a whole record (a booking, contact, invoice, task or quote, as the product has them); the form opens filled in, with any missing field highlighted, and nothing is saved until the user confirms.
9. A user can ask for figures, comparisons and advice. The instance works out the figures itself; the AI only puts them into words, and receives labels in place of every person's name.
10. Within one session a follow-up question is answered in the context of the last; the session ends on close, after 2 minutes without speech, or on leaving the page.
11. A short morning briefing (20 to 30 seconds) of the user's own day is offered at the first sign-in of the day by a pop-up with Play briefing, Read briefing and Not now; it never plays without that click, and a per-user switch turns it off.
12. No audio, transcript or answer is stored by the instance or the gateway. Groq keeps no copy: zero data retention is set for Mybizz's account. Amazon never uses the text sent to Polly to improve its services, and holds it only to provide the speech: Mybizz's AWS organisation applies the AI services opt-out policy (`mb-5-mgmt` f-079). Only the call's purpose and outcome are recorded (f-022).
13. A question the data cannot answer, or a failure, receives a clear spoken and written message, never silence or an error code.
14. In demo mode each demo user has 10 voice answers a day (f-014).

### Opening WhatsUp (f-023.2, f-023.3)

15. The shortcut is added once from "Add WhatsUp to home screen" and opens WhatsUp with one tap, for a signed-in user.
16. The sidebar button opens WhatsUp from every screen of the team's side of the application.

### Speaking to the AI helper (f-023.4, f-023.5)

17. The microphone in the AI helper fills the chosen assist's field with the spoken words, which the user can correct before running it.
18. A button in the AI helper reads the result aloud. When the request was spoken, the answer switch (rule 4) decides; when it was typed, the result is read only on a tap.

### Voice tasks (f-023.6)

19. A spoken task takes its title, due date, person and assignee from the speech; what is missing is left empty, and the user is the assignee unless another is named.

### Voice questions (f-023.7 to f-023.13)

20. Booking questions: the schedule of today, tomorrow, this week or a named day; the next appointment; the first customer of the day; and when a named customer last booked.
21. Payment questions: the payments received today or in a named period, with their total.
22. Revenue questions: the revenue of today, this week, this month or a named period.
23. Invoice questions: which invoices are outstanding, with their total, and whether a named customer has paid.
24. Task questions: the user's tasks due today, the open tasks and the overdue tasks.
25. Customer questions: how many customers there are, and a named customer's telephone number.
26. Open by voice opens a named screen with the filter the user spoke, for example unpaid invoices.

### Voice forms (f-023.14 to f-023.18)

27. The voice booking form takes the customer, service, date and time.
28. The voice contact form takes the name, email address, telephone number and who referred the person.
29. The voice invoice form takes the customer and each line's description, quantity and price. The tax and the totals are worked out by the invoice, never by the AI.
30. The voice task form takes the title, due date, person, assignee and notes, for a user who wants to check a task before it is saved.
31. The voice quote form takes the customer and each line's description, quantity and price. It saves a draft on confirmation and never sends the quote.

### Business figures and advice (f-023.19 to f-023.33)

32. Revenue by service ranks the services by revenue in a period.
33. Revenue comparison sets one period against another, with the difference in money and per cent.
34. Cancellations by service ranks the services by cancelled bookings, with each service's share of its own bookings.
35. Average booking value is the total price of the completed bookings of a period divided by their number.
36. Top customers ranks the customers by spend, five unless another number is spoken.
37. Lapsed customers lists the customers with no booking or order for a spoken number of days, 90 unless another is spoken.
38. Customer retention is the share of the customers of the previous period who bought again in this one.
39. Lead sources counts the leads and customers by source, and lists those of one source, for example a landing page.
40. Lead count is the number of new leads in a period.
41. Campaign results ranks the marketing campaigns by click rate (decision 31).
42. Blog post count is the number of blog posts published in a period.
43. Revenue progress sets this month's revenue to date against the same day of last month and against last month's total.
44. Busiest days ranks the days of the week by bookings.
45. Popular time slots ranks the starting times by bookings.
46. Availability advice sets the booked hours of a day against its open hours and advises whether to open more or fewer. It never changes working hours.

### What the morning briefing says (f-023.35 to f-023.39)

47. The briefing gives today's bookings: their number and the first one's time.
48. The briefing gives the outstanding invoices: their number, their total and the oldest.
49. The briefing gives the user's overdue tasks.
50. The briefing gives the new leads since the user's last briefing.
51. The briefing gives the open high-priority items of the action queue (f-049).

### Follow-up questions (f-023.41)

52. A follow-up may ask for an action. "Send Naledi a reminder" creates a task; WhatsUp never sends a message to a customer.

## Limits

- Voice in the webchat for visitors is f-045's; the AI layer and its assists are f-022's; the gateway is `mb-5-mgmt` f-079's.

## Depends on

- f-001 roles and `users.language`; f-004 the chosen voice; f-005 the figures; f-006 languages; f-009 restriction; f-014 demo mode; f-015 sample rows; f-021 tasks; f-022 the AI layer; f-016, f-017, f-019, f-030, f-031, f-032 and f-049, whose records it reads; `mb-5-mgmt` f-079.

## Links

- **Governs:** [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the AI and voice spend limit).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles and users.language); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the chosen voice); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the figures); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (languages); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (restriction); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (demo mode); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (voice tasks); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the AI layer); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (customer records it reads); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (quote records); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (campaign results); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) (blog posts); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (bookings and availability); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (payments and invoices); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (flagged items in the action queue); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) (voice for website visitors).
- **Tested by:** [[[default:shared-features/shared-f-023/tests]]](C:/dev/project-library-global/shared-features/shared-f-023/tests.md).
- **Topics:** AI and voice; screens; reports.
