---
title: "shared-f-023-scope"
updated: "2026-12-18"
doc-id: "mb-b394f335"
---
# shared-f-023 — Scope

## Purpose

WhatsUp lets a team member run the business by speaking, on a PC or a phone, with no app to install and no outside messaging service: speak to an assist, create a task, ask a question and hear the answer, fill a form by voice, ask for figures and advice, and hear a short morning briefing.

## Rules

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
12. No audio, transcript or answer is stored by the instance or the gateway, and neither provider keeps a copy: Mybizz's AWS organisation applies the AI services opt-out policy to Amazon Polly, and Groq's zero data retention is set for Mybizz's account (`mb-5-mgmt` f-079). Only the call's purpose and outcome are recorded (f-022).
13. A question the data cannot answer, or a failure, receives a clear spoken and written message, never silence or an error code.
14. In demo mode each demo user has 10 voice answers a day (f-014).

## Limits

- Voice in the webchat for visitors is f-045's; the AI layer and its assists are f-022's; the gateway is `mb-5-mgmt` f-079's.

## Depends on

- f-001 roles and `users.language`; f-004 the chosen voice; f-005 the figures; f-006 languages; f-009 restriction; f-014 demo mode; f-015 sample rows; f-021 tasks; f-022 the AI layer; `mb-5-mgmt` f-079.
