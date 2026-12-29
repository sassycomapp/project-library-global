---
title: "ai-whatsup-voice"
updated: "2026-12-23"
doc-id: "mb-70ba9c98"
type: record
aliases: ["mb-70ba9c98"]
---
# WhatsUp voice (f-023)

Everything a team member does by speaking: opening WhatsUp, tasks, questions, forms, business figures, the morning briefing and follow-up questions. The AI helper, the assists, the AI layer, costs, limits, sample data and the build plan for both subjects are in `ai-assists.md`.

Each feature carries its number and the applications that use it, for example: Voice tasks (f-023.6 - subs, cs, ecom).

**Language (decision 26):** the client chooses the business language, and each user has a language of their own. Screens, help videos and spoken answers follow the user's language; the website, documents and sample data follow the business language. Where this file says "app language" or "the application's language", this rule decides which of the two is meant.

## 1. Purpose

### WhatsUp (f-023.1 - subs, cs, ecom)

WhatsUp is the Mybizz applications' voice interaction feature. A team member opens the application in a browser, taps a microphone button, speaks a command or query, and the application responds — in text and optionally spoken aloud.

No WhatsApp. No Meta. No app to install. No additional integration. No cost to the client. No third party to pay or depend on.

### Why WhatsUp and not WhatsApp

WhatsApp integration requires a Meta Business account, a verified phone number registered with Meta, a paid API tier, and ongoing compliance with Meta's policies — a real integration, real ongoing cost, and dependency on a third party the platform does not control. WhatsUp delivers the same underlying capability (quick voice capture away from the desk) through the browser, within the existing architecture, at zero additional cost.

### The five voice tiers

Each Mybizz application that has WhatsUp is built with voice tiers 1 to 5. The build plan and the ticket refer to the features by tier.

| Tier | What it is | Section |
|---|---|---|
| 1 | Voice input to every assist | 3 |
| 2 | Voice task creation | 4 |
| 3 | Voice questions with a spoken answer | 5 |
| 4 | Voice form filling | 6 |
| 5 | Business intelligence by voice | 7 |

### Rules for every voice feature

- **Clear failure:** if the data cannot be retrieved, the application says so with a clear spoken message rather than silence or an error code.
- **Nothing kept:** voice content is never stored or logged.
- **Nothing saved unasked:** tier 4 never saves without the team member's confirmation.
- **No names to the AI:** tier 5 sends the AI layer figures and placeholder labels only, never a person's name.

## 2. Opening WhatsUp

WhatsUp works the same on a PC and a phone. No app is installed. The floating AI helper adapts to the screen size.

### WhatsUp shortcut (f-023.2 - subs, cs, ecom)

On a phone, WhatsUp opens from a home screen shortcut: a browser bookmark on the team member's phone for one-tap access — effectively an app-like experience without a separate app.

### WhatsUp sidebar button (f-023.3 - subs, cs, ecom)

On a PC, WhatsUp opens from a sidebar button.

## 3. Speaking and hearing

### The complete voice loop

```
Team member speaks →
Groq Whisper transcribes (server-side, private) →
AI layer interprets intent →
The application retrieves data / creates task / navigates →
Response text generated →
Amazon Polly speaks the response back to the team member, in the application's language
```

Speech is handled by the same AI path as typed requests.

| Component | Technology |
|---|---|
| Speech to text | Groq Whisper API, on the server, through Mgmt |
| Text to speech | Amazon Polly neural voices, in the application's language; browser SpeechSynthesis in the same language as fallback |
| Intent processing | The shared AI request pipeline |
| Data retrieval | Existing Anvil server functions |

The cost of each is in `ai-assists.md`, section 6.

**Browser compatibility:** Groq Whisper handles transcription server-side, so speech-to-text has no browser dependency. Amazon Polly's audio is played by any modern browser; the fallback, browser SpeechSynthesis, is supported across Chrome, Edge, Safari, and Firefox on mobile. The voice module works on any modern browser without requiring Chrome specifically.

### Voice input (f-023.4 - subs, cs, ecom)

Tier 1: the simplest and most immediate value. Instead of typing into the AI helper fields, the team member taps the microphone and speaks. The spoken text is transcribed by Groq Whisper and passed into the AI helper as if typed. No additional AI logic is required beyond wiring the microphone. Every AI assist can be spoken to.

**Examples:**
- "Write a bio for my yoga studio in Cape Town, focused on mindfulness and corporate wellness"
- "Generate a service description for a 60-minute deep tissue massage, R450, includes aromatherapy"
- "Draft a blog post about the top five benefits of regular reflexology"
- "Write an invoice message for Naledi's outstanding balance — professional but warm"
- "Create an FAQ for my legal consulting service"

### Spoken result (f-023.5 - subs, cs, ecom)

An optional playback button reads the AI helper's result aloud.

### Natural-sounding voice (f-023.42 - subs, cs, ecom)

Every spoken answer uses an Amazon Polly neural voice, in the language of the client's application (English, French, German, Spanish or Italian), in the voice of that language the client chose. The rule is in suite design section 5.2 (decision 21).

### Backup voice (f-023.43 - subs, cs, ecom)

If Polly does not answer, or the AI and voice cap is reached, browser SpeechSynthesis speaks the answer in the same language.

### Answer switch (f-023.44 - subs, cs, ecom)

One switch per team member, in plain sight in the voice view and the AI helper, sets answers as Text, Voice or Both (default Both). Text is the one-tap mute.

## 4. Voice tasks (f-023.6 - subs, cs, ecom)

Tier 2, the WhatsUp core use case. The team member speaks a task from anywhere — at their desk or on their phone. The application creates the task directly.

**Examples:**
- "Create a task — call Priya to confirm her appointment on Thursday"
- "Remind me to follow up with David about his quote"
- "Add a task to update the services page before end of week"
- "Task — send Naledi her invoice before Friday"
- "Follow up with the new lead from the website"

## 5. Voice questions

Tier 3. The team member asks the application a question and receives a spoken answer. These are read-only, single-data-point queries against the core application's data. The answer is shown, and spoken by Amazon Polly in the application's language.

| Feature | Examples |
|---|---|
| Booking questions (f-023.7 - subs, cs) | "What is my schedule for tomorrow?" · "What bookings do I have this week?" · "What time is my next appointment?" · "Who is my first customer today?" · "Do I have any bookings on Friday?" · "When did Sarah last book?" |
| Payment questions (f-023.8 - subs, cs, ecom) | "What payments came in today?" |
| Revenue questions (f-023.9 - subs, cs, ecom) | "What is my revenue for this week?" |
| Invoice questions (f-023.10 - subs, cs, ecom) | "Which invoices are outstanding?" · "Has Naledi paid her invoice?" |
| Task questions (f-023.11 - subs, cs, ecom) | "What tasks do I have due today?" · "What is on my to-do list?" · "Do I have any overdue tasks?" |
| Customer questions (f-023.12 - subs, cs, ecom) | "How many customers do I have?" · "What is Thabo's contact number?" |
| Open by voice (f-023.13 - subs, cs, ecom) | "Open my bookings" · "Show me unpaid invoices" · "Take me to my email campaigns" · "Open the blog editor" |

## 6. Voice forms

Tier 4. The team member speaks a complete record. The application parses the spoken input into structured data and fills in the relevant form. The team member does not type anything: the team member speaks, reviews and confirms.

| Feature | Example |
|---|---|
| Voice booking form (f-023.14 - subs, cs) | "New booking — Sarah Johnson, Swedish massage, Friday 2pm" → the booking form is filled in; the team member confirms |
| Voice contact form (f-023.15 - subs, cs, ecom) | "New contact — Thabo Nkosi, thabo at gmail dot com, referred by Naledi" → the contact form is filled in |
| Voice invoice form (f-023.16 - subs, cs, ecom) | "Create invoice for 3 hours consulting at R800 per hour for Makena Ltd" → the invoice is filled in |
| Voice task form (f-023.17 - subs, cs, ecom) | — |
| Voice quote form (f-023.18 - subs, cs, ecom) | — |

A voice task (section 4) fills one field for one action. A voice form extracts several values from natural speech and maps each to a specific form field, so each supported form has its own extraction prompt.

**Build requirements:**
- One extraction prompt per supported form, returning the form's fields as structured data
- Fill-in logic that maps each extracted value to its form field and matches names to existing records (a spoken customer name to the contact, a spoken service name to the service)
- A confirmation step before saving: the team member always reviews before anything is saved
- A partly filled form, never an error, when the speech does not give every field; the missing fields are highlighted

## 7. Business figures and advice

Tier 5. The team member asks questions that need analysis across the client's data: comparisons, trends, rankings and advice, answered from the client's own figures in text and speech.

| Subject | Feature | Example |
|---|---|---|
| Revenue | Revenue by service (f-023.19 - subs, cs) | "What is my best performing service by revenue this month?" |
| Revenue | Revenue comparison (f-023.20 - subs, cs, ecom) | "How does this month's revenue compare to last month?" |
| Revenue | Cancellations by service (f-023.21 - subs, cs) | "Which service has the most cancellations?" |
| Revenue | Average booking value (f-023.22 - cs) | "What is my average booking value?" |
| Customers | Top customers (f-023.23 - subs, cs, ecom) | "Who are my top 5 customers by spend?" |
| Customers | Lapsed customers (f-023.24 - subs, cs, ecom) | "Which customers haven't booked in more than 60 days?" |
| Customers | Customer retention (f-023.25 - subs, cs, ecom) | "What is my customer retention rate?" |
| Customers | Lead sources (f-023.26 - subs, cs, ecom) | "Which customers came from my landing page?" |
| Marketing | Lead count (f-023.27 - subs, cs, ecom) | "How many leads came in this week?" |
| Marketing | Campaign results (f-023.28 - subs, cs, ecom) | "Which campaign had the best click rate?" |
| Marketing | Blog post count (f-023.29 - subs, cs, ecom) | "How many blog posts have I published this month?" |
| Predictions and advice | Revenue progress (f-023.30 - subs, cs, ecom) | "Am I on track to hit last month's revenue?" |
| Predictions and advice | Busiest days (f-023.31 - subs, cs) | "Which days of the week are my busiest?" |
| Predictions and advice | Popular time slots (f-023.32 - subs, cs) | "What time slots are most popular?" |
| Predictions and advice | Availability advice (f-023.33 - subs, cs) | "Should I open more availability on Thursdays?" |

**How an answer is produced:**
1. The AI layer maps the question to one of a fixed set of analysis functions (revenue by period, revenue by service, top customers, lapsed customers, retention, lead sources, campaign results, busiest days, popular time slots, month-to-date progress).
2. The analysis function runs in the client instance's server code against the client's own tables and the pre-computed summary tables, and returns figures. The application works out the figures itself; the AI only puts them into words.
3. The figures go to the AI layer with every person's name replaced by a placeholder label; the AI layer writes the answer in plain language; the instance puts the names back before the answer is shown and spoken.
4. A question that matches no analysis function receives a clear spoken message naming the kinds of questions the application answers.

When the client's real data is too thin for a credible answer, the answer says so and names what is needed ("The application needs at least three months of bookings to compare weekdays").

## 8. Morning briefing

### Morning briefing (f-023.34 - subs, cs, ecom)

At the team member's first sign-in of the day, on a PC or a phone, a pop-up notification offers a short morning briefing covering what matters right now, with three buttons: Play briefing, Read briefing and Not now. The briefing never plays without that click. The system decides what is worth saying based on the team member's data.

The briefing is concise — 20 to 30 seconds spoken. Not a data dump. Curated, prioritised, actionable.

| Feature | What it adds to the briefing |
|---|---|
| Briefing bookings (f-023.35 - subs, cs) | Today's booking schedule |
| Briefing invoices (f-023.36 - subs, cs, ecom) | Outstanding invoices |
| Briefing tasks (f-023.37 - subs, cs, ecom) | Overdue tasks |
| Briefing leads (f-023.38 - subs, cs, ecom) | New leads received since yesterday |
| Briefing flagged items (f-023.39 - subs, cs, ecom) | Any flagged items requiring action |

**Build requirements:**
- A briefing-generation server function that queries across bookings, invoices, tasks, and leads
- A morning briefing prompt that converts the data into a natural-sounding spoken summary
- Text-to-speech delivery by Amazon Polly, in the application's language
- The pop-up notification with its three buttons

### Briefing switch (f-023.40 - subs, cs, ecom)

A setting for each team member switches the briefing on or off.

## 9. Follow-up questions (f-023.41 - subs, cs, ecom)

Tiers 1 to 3 are single-shot — one question, one answer. Follow-up questions add multi-turn conversation within a voice session: the team member can ask a follow-up question in the context of the previous answer.

**Example:**
- "What payments came in today?" → *[The application answers: £240 from three customers]*
- "And what's still outstanding from last week?" → *[The application answers in context]*
- "Send Naledi a reminder" → *[The application creates the task]*

**Build requirements:**
- Session memory within the voice interaction — a short context window held in the component state
- The AI layer receives the prior exchange as context when composing each new response
- The session terminates on explicit close, timeout, or navigation away from the current form

## 10. WhatsUp screen

The screen requirement of `WhatsUpForm`.

### 10.1 Form

| Item | Value |
|---|---|
| Module path | `ai.WhatsUpForm` |
| Purpose | The voice view, opened from the sidebar button on a PC and the home-screen shortcut on a phone (`/whatsup`, signed-in team members only): tap the microphone and speak; the transcription, the intent and the follow-up session (ticket 44, G-23; UF-31) |
| Screen type and width | Editor, viewer, form — one compact view for PC and phone (the voice view's own compact pattern; the flow's answers use body-large for speech-following readability) |
| Layout | `layouts.BlankLayout` (the voice view is chrome-free) |
| Route | `/whatsup` — Anvil Routing; signed-in team members only (ticket 44) |

### 10.2 Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| Page container | Anvil `ColumnPanel` (`col_whatsup`) | The voice view's one column | — | mobile | — |
| Greeting | `m3.Text` (`text_whatsup_greeting`) | The greeting; the morning briefing shows here after Play briefing or Read briefing is chosen in the pop-up (UF-31 morning briefing) | `body-large` | — | `whatsup.greeting` |
| Microphone button | `m3.FloatingActionButton` (`fab_mic`, icon `mi:mic`, large, floating) | The voice view's one primary control: tap and speak | `fab-button` | — | `whatsup.tap_to_speak` |
| Listening indicator | `m3.LoadingIndicator` (`load_listening`, hidden, contained) | Shown while the audio is captured and transcribed | — | — | — |
| Transcript display | `m3.Text` (`text_whatsup_transcript`) | "The speech is transcribed and understood" (UF-31 step 2) | `body-medium` | mobile | — |
| Answer display | `m3.Card` (`card_whatsup_answer`, elevated) | The answer shown (and spoken by Amazon Polly, or by browser SpeechSynthesis if Polly does not answer) | `elevated-card` | mobile | — |
| Answer text | `m3.Text` (`text_whatsup_answer`) | The answer's text | `body-large` | mobile | — |
| Spoken-output button | `m3.IconButton` (`ibtn_speak_answer`, icon `mi:volume_up`) | Plays the answer aloud | `icon-button` | — | `ai.speak_result` |
| Confirm bar (tier 4) | Anvil `FlowPanel` (`flow_whatsup_confirm`, hidden) with `m3.Button` (`btn_confirm_voice_form`, filled) and `m3.Button` (`btn_discard_voice_form`, text) | Voice form filling: the form opens filled in, with any missing field highlighted; nothing is saved until the team member confirms (UF-31 step 3; tier 4) | — | mobile | `whatsup.confirm`, `editmode.bar.cancel` |
| Follow-up hint | `m3.Text` (`text_whatsup_followup`) | The session's follow-up hint (UF-31 step 4) | `body-small` | — | `whatsup.followup` |
| Unavailable message | `m3.Text` (`text_whatsup_unavailable`, hidden) | "If the data cannot be retrieved, the application says so clearly" (UF-31 step 5); the voice channel fails gracefully with a spoken message | `body-medium` | — | `whatsup.unavailable` |

### 10.3 Data

| Element | Table | Column |
|---|---|---|
| Voice content | — | Nothing stored or logged anywhere (pass-through only; ticket 44) |
| The briefing | `bookings`, `invoice`, `tasks`, `leads` | the briefing function's reads |
| The session context | component state | the short context window held in the component state (G-23) |
| Tier 5 figures | the summary tables | the analysis functions' figures; every person's name replaced by a placeholder label before the figures go to the AI layer (G-23) |

### 10.4 Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Speak | `fab_mic_click` | the voice path of `server_ai/ai_request_layer` (`server_ai/voice_service`) | Groq Whisper transcribes server-side; the AI layer interprets the intent; the application acts (UF-31 step 3): assist, task, question, navigation, form filling, business question |
| Confirm a filled form | `btn_confirm_voice_form_click` | the host form's save | The record is saved only on confirmation (tier 4 never saves without confirmation) |
| Discard a filled form | `btn_discard_voice_form_click` | None | Nothing is saved |
| Play the briefing | Play briefing in the pop-up (when the briefing is switched on) | `briefing_service` (`server_ai/briefing_service`) | The 20–30 second spoken summary: today's bookings, outstanding invoices, overdue tasks, new leads, flagged items |

### 10.5 Empty State

| Part | Content |
|---|---|
| Icon | None — the view opens with its microphone |
| Heading | None — not applicable |
| Body text | `whatsup.greeting` — the greeting and the briefing |
| Primary action | `whatsup.tap_to_speak` (the microphone) |

### 10.6 Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | none |
| SignedOut | none |

Signed-in team members only (ticket 44).

### 10.7 Text

| Phrase key | English text |
|---|---|
| `whatsup.greeting` | Ask me anything about your business. |
| `whatsup.tap_to_speak` | Tap and speak |
| `whatsup.confirm` | Confirm |
| `whatsup.followup` | Ask a follow-up — I remember what we just talked about. |
| `whatsup.unavailable` | I couldn't get that just now. Try again in a moment. |
| `whatsup.listening` | Listening… |

### 10.8 Help Videos

| Process | Help video |
|---|---|
| Using WhatsUp by voice | `master_template` help entry `ai.voice` — played in the app language |

### 10.9 User Flows

| Flow | Part this form plays |
|---|---|
| UF-31 WhatsUp voice | The whole flow: speak, transcribe, act, follow-up, briefing |
| UF-30 Using the AI helper | Voice input to every assist (tier 1) |
| UF-26 Tasks and automation | Voice-created tasks (tier 2) |

## 11. Build ticket 44 — G-23 WhatsUp voice

**Feature:** G-23 WhatsUp voice (UF-31; `spec-ai-implementation.md` — the voice module, tiers 1–5, proactive briefings, conversational follow-up, natural-sounding voice, browser compatibility; SR-45, SR-45a; FR-27).
**Depends on:** 43 (the AI layer's rules and assists), 02 (shared client-side code).

### Forms

- `ai.WhatsUpForm` — the voice view, opened from the sidebar button on a PC and the home-screen shortcut on a phone (`/whatsup`, signed-in team members only); tap the microphone and speak; the transcription, the intent (assist, task, question, navigation, form filling, business question), the follow-up session

### Server functions

- `server_ai/voice_service` — speech-to-text and the voice intents through the request layer
- `server_ai/briefing_service` — the morning briefing: today's bookings, outstanding invoices, overdue tasks, new leads, flagged items; switched on or off per team member

### Tables

- None — voice content is never stored or logged (pass-through only).

### Acceptance tests

- `SR-45`, `SR-45a`; tests 4.8–4.9; UF-31
- Tier 3 and tier 5 questions are read-only; tier 4 writes nothing before the team member confirms the filled form; tier 5 sends figures and placeholder labels only, never a person's name

### Security criteria

- B5, AC-S13 — the voice channel is never a personal-data side channel; nothing saved before confirmation at tier 4

## 12. Settled points

| # | Point | David's answer, 2026-12-22 |
|---|---|---|
| 1 | How the morning briefing starts | A pop-up with Play briefing, Read briefing and Not now. The briefing never plays without a click |
| 2 | Where WhatsUp runs | PC and phone |

## 13. Replaced wording

Wording of earlier versions that sections 1 to 11 no longer use, and what replaced it.

| Subject | Earlier wording | Version | Replaced because |
|---|---|---|---|
| Technical stack | "Text to speech": "Browser SpeechSynthesis API", "Zero — browser-native" | Specification, 16 December | Decision 21: Amazon Polly |
| Voice loop | "Browser text-to-speech speaks the response back to the team member" | Specification, 16 December | Decision 21 |
| Browser compatibility | "Browser SpeechSynthesis for text-to-speech is supported across Chrome, Edge, Safari, and Firefox on mobile." | Specification, 16 December | Decision 21 |
| Voice questions | "The response is spoken back via browser text-to-speech." | Specification, 16 December | Decision 21 |
| Natural-sounding voice | "Browser SpeechSynthesis is the default voice — functional but robotic. The natural-sounding voice uses Groq TTS and is built as part of the application. Mybizz switches a client to the natural-sounding voice where the browser's own voice is a barrier to using voice." | Specification, 16 December | Decision 21 |
| Cost of the natural voice | "Groq TTS pricing is in the same negligible range as Groq Whisper and is absorbed by Mybizz." | Specification, 16 December | Decision 21 |
| Natural-sounding voice | "A natural-sounding voice, used where the browser's own voice is not good enough" | Concept, 16 December | Decision 21 |
| Text-to-speech | "browser SpeechSynthesis by default; Groq TTS for the natural-sounding voice" | Architecture reference, 16 December | Decision 21 |
| Answer display | "The answer shown (and spoken via browser SpeechSynthesis or Groq TTS)" | WhatsUp screen, 13 December | Decision 21 |
| Start of the briefing | "The application speaks to the team member without being asked. On opening the app — or via the WhatsUp mobile shortcut — the application delivers a short spoken morning briefing covering what matters right now. No query is needed." | Specification, 16 December | David, 2026-12-22 (section 12, point 1) |
| Start of the briefing | "The morning briefing plays here when it is switched on"; event handler: "on open (when switched on)" | WhatsUp screen, 13 December | David, 2026-12-22 (section 12, point 1) |
| Voice of the briefing | "Text-to-speech delivery via browser SpeechSynthesis, or Groq TTS where the natural-sounding voice is switched on" | Specification, 16 December | Decision 21 |
| Briefing switch | "A setting for each team member to enable or disable the automatic briefing" | Specification, 16 December | Specification, 17 December |
| Follow-up example | "R2,400 from three customers" | Specification, 16 December | Specification, 17 December: £240 |
| WhatsUp on a phone | "On mobile, voice interaction is the primary mode. The team member opens the application via a home screen bookmark, taps the microphone, speaks, and hears the response. The floating AI helper adapts to the mobile viewport. No app install is required." | Specification, 16 December ("WhatsUp mobile UX") | David, 2026-12-22 (section 12, point 2) |
| WhatsUp screen | "The mobile voice view, opened from the home-screen shortcut"; "compact mobile view" | WhatsUp screen, 13 December; ticket 44, 11 December | David, 2026-12-22 (section 12, point 2) |
| What WhatsUp is | "mobile voice interaction feature", opened "on their phone browser" | Specification, 17 December | David, 2026-12-22 (section 12, point 2) |
| Forms filled by voice | Deal, beside booking, contact, invoice, task and quote | Specifications, 16 and 17 December, and architecture reference | Decision 30: the separate deals board is dropped; the 18 December specification leaves deal out |
| Campaign question | "Which campaign had the best open rate?" | Specifications, 16 and 17 December | Decision 31: clicks only; the 18 December specification says click rate |

## 14. Source files

| Original file | Holds | Title | Status | Labels | Created | Updated | doc-id |
|---|---|---|---|---|---|---|---|
| `WhatsUpForm-requirement.md` | The WhatsUp voice screen | WhatsUpForm-requirement | draft |  |  | 2026-12-13 | mb-0b80ad1a |
| `ticket-whatsup-voice.md` | Build ticket | 44 — G-23 WhatsUp voice | open | [ready-for-agent] | 2026-11-17 | 2026-12-11 | mb-4ee59047 |

The specifications and the concept and architecture sections, which cover both subjects, are listed in `ai-assists.md`, section 13.
