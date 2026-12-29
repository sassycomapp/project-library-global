---
title: "shared-f-023-specification"
updated: "2026-12-28"
doc-id: "mb-b0e6e24e"
type: feature
tags: ["AI and voice", "screens", "outside services", "security"]
aliases: ["mb-b0e6e24e"]
---
# shared-f-023 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The voice view

1. `/whatsup` opens the voice view (`WhatsUpForm`) for a signed-in team member; on a PC it opens from the sidebar button, on a phone from the home screen shortcut the user adds once from "Add WhatsUp to home screen". The microphone is reached through `anvil.js`.
2. The view shows the conversation of the session, the microphone, the Text / Voice / Both switch (`users.voice_answers`, default `both`) and the briefing switch (`users.briefing_on`, default on). The same answer switch shows in the AI helper (f-022).

### 1.2 The voice loop

1. The browser records while the user holds or taps the microphone and sends the audio to `transcribe(audio)`; the server passes it through Mgmt's gateway to Groq Whisper with the user's language, and returns the text. `ai_usage` records purpose `transcribe` (f-022).
2. `handle_utterance(text, session)` asks the AI layer to choose one intent: `assist`, `task`, `question`, `open`, `form`, `insight` or `unknown`, with its values. Only the registered intents and their parameter names are sent with the text.
3. The instance carries out the intent (1.3 to 1.7), with the user's role checks of the screen concerned, and writes the answer text in the user's language.
4. When the answer is to be spoken, `speak(text)` passes it through the gateway to Amazon Polly with the voice of 1.8 and returns the audio, which the browser plays; `ai_usage` records purpose `speech`. On `capped`, a Polly error or no answer within 5 seconds, the browser's speech synthesis speaks the same text in the user's language.
5. A session keeps its last 5 exchanges in the page's state, sent with each new utterance with every answer in its labelled form (1.4 step 3), leaving out any answer about a restricted person; it ends on close, after 2 minutes without speech, or on leaving the page. Nothing of a session is stored on the server.

### 1.3 Assists and tasks

1. `assist`: the spoken request fills the chosen assist's input and runs it (f-022 `run_assist`); the result shows in the AI helper for the user to edit, copy or discard, and to insert when the user is on the assist's own page (f-022 specification 1.4).
2. `task`: the title, due date and time, contact and assignee (the user unless another is named) go to f-021 `create_task` with `source` `voice`; the answer confirms the task aloud. A named contact is matched as in 1.5 step 2.

### 1.4 Questions and screens

1. `register_voice_question(key, feature, roles, parameters, answer_fn)` is called by each feature at start-up; `answer_fn` returns the figures and records for the question, within the user's role. Each feature registers its own questions; the index: today's and tomorrow's schedule (f-031), payments, revenue and outstanding invoices (f-032), tasks due and overdue (f-021), a customer's last booking (f-031), the number of customers and a customer's contact number (f-016), membership renewals and overdue members (mb-2-subs), orders to ship (mb-4-ecom).
2. `register_voice_screen(key, feature, roles, open_fn)` registers the screens WhatsUp may open; `open` opens the screen with its filter.
3. The answer is written by the AI layer from the figures, with every person's name, email address and telephone number replaced by a label (`person_1`, `person_1_phone`), and the instance puts them back before showing and speaking it. A person who is restricted (f-009) is answered from the instance's own figures with no AI call.
4. `unknown`, or a question the data cannot answer, returns a message naming the kinds of questions WhatsUp answers.

### 1.5 Forms by voice

1. `register_voice_form(key, feature, roles, fields, open_fn)` registers a form that can be filled by voice: booking (f-031), contact (f-016), invoice (f-032), task (f-021) and quote (f-017), as the product has them.
2. For `form`, the AI layer extracts the form's fields from the speech as structured values; the instance matches a spoken name to an existing contact, service or product (the closest single match, or the field left empty and highlighted when there are several or none) and opens the form filled in. Missing fields are highlighted; nothing is saved until the user confirms on the form.

### 1.6 Figures and advice

1. `register_insight(key, feature, roles, parameters, compute_fn)` registers an analysis: revenue by period, by service and month-to-date progress (f-032), top customers by spend, lapsed customers and retention (f-016), lead sources (f-017), campaign results (f-019), busiest days, popular time slots, availability advice, cancellations by service and average booking value (f-031), lead count (f-016) and blog post count (f-030), as the product has them. An insight runs only for the roles that may see its figures on screen.
2. For `insight`, the AI layer chooses the analysis and its parameters; `compute_fn` runs in the instance against its own tables and f-005's summary tables and returns figures; the answer is written as in 1.4 step 3.
3. An analysis needing history (busiest days, popular slots, availability advice, trends) says what is missing on less than three months of the client's own data; on sample data it answers from the sample (f-015).

### 1.7 The morning briefing

1. At the user's first sign-in of the day with `briefing_on`, a pop-up offers Play briefing, Read briefing and Not now; nothing plays without a click.
2. `get_briefing()` gathers, within the user's role: today's bookings, outstanding invoices, the user's overdue tasks, new leads since the last briefing, and high-priority items (f-049 where the product has it), plus each product's registered briefing lines (`register_briefing_line`, for example renewals and today's classes in mb-2-subs).
3. The AI layer writes a 20 to 30 second summary from the figures, with labels for names as in 1.4 step 3; Play speaks it as in 1.2 step 4, Read shows it.

### 1.8 Voices

1. The voice for a spoken answer is chosen by the user's language: the client's `natural_voice_name` (f-004) when the user's language is the business language, otherwise that language's default voice.
2. The default Amazon Polly neural voices are: English (United Kingdom) Amy; French Léa; German Vicki; Spanish (Spain) Lucia; Italian Bianca. The client chooses `natural_voice_name` among the neural voices of the business language.

### 1.9 Limits and demo

1. When the gateway returns `capped`, voice input falls back to typing in the same view and spoken answers to the device's voice, with a one-line notice (in a demo, that today's demo AI limit is reached); every other answer works.
2. In demo mode each spoken answer first passes `check_rate("voice_demo:" + user_id, 10, 1 day)` (f-009); at the limit the answer is shown as text with the notice that today's demo voice limit is reached (f-014).
3. Sample rows: WhatsUp is a team tool and answers from sample data while it is present (f-015).

### 1.10 The parts and who registers them

Each product registers only the parts the register gives it. The user speaks a period (today, this week, last month); when none is spoken, it is this month.

| Part | Registered with | Key | Feature |
|---|---|---|---|
| f-023.7 Booking questions | `register_voice_question` | `bookings` | f-031 |
| f-023.8 Payment questions | `register_voice_question` | `payments` | f-032 |
| f-023.9 Revenue questions | `register_voice_question` | `revenue` | f-032 |
| f-023.10 Invoice questions | `register_voice_question` | `invoices` | f-032 |
| f-023.11 Task questions | `register_voice_question` | `tasks` | f-021 |
| f-023.12 Customer questions | `register_voice_question` | `customers` | f-016 |
| f-023.13 Open by voice | `register_voice_screen` | One key for each screen | Each feature, for its own screens |
| f-023.14 Voice booking form | `register_voice_form` | `booking` | f-031 |
| f-023.15 Voice contact form | `register_voice_form` | `contact` | f-016 |
| f-023.16 Voice invoice form | `register_voice_form` | `invoice` | f-032 |
| f-023.17 Voice task form | `register_voice_form` | `task` | f-021 |
| f-023.18 Voice quote form | `register_voice_form` | `quote` | f-017 |
| f-023.19 Revenue by service | `register_insight` | `revenue_by_service` | f-032 |
| f-023.20 Revenue comparison | `register_insight` | `revenue_comparison` | f-032 |
| f-023.21 Cancellations by service | `register_insight` | `cancellations_by_service` | f-031 |
| f-023.22 Average booking value | `register_insight` | `average_booking_value` | f-031 |
| f-023.23 Top customers | `register_insight` | `top_customers` | f-016 |
| f-023.24 Lapsed customers | `register_insight` | `lapsed_customers` | f-016 |
| f-023.25 Customer retention | `register_insight` | `customer_retention` | f-016 |
| f-023.26 Lead sources | `register_insight` | `lead_sources` | f-017 |
| f-023.27 Lead count | `register_insight` | `lead_count` | f-016 |
| f-023.28 Campaign results | `register_insight` | `campaign_results` | f-019 |
| f-023.29 Blog post count | `register_insight` | `blog_post_count` | f-030 |
| f-023.30 Revenue progress | `register_insight` | `revenue_progress` | f-032 |
| f-023.31 Busiest days | `register_insight` | `busiest_days` | f-031 |
| f-023.32 Popular time slots | `register_insight` | `popular_slots` | f-031 |
| f-023.33 Availability advice | `register_insight` | `availability_advice` | f-031 |
| f-023.35 Briefing bookings | `register_briefing_line` | `bookings` | f-031 |
| f-023.36 Briefing invoices | `register_briefing_line` | `invoices` | f-032 |
| f-023.37 Briefing tasks | `register_briefing_line` | `tasks` | f-021 |
| f-023.38 Briefing leads | `register_briefing_line` | `leads` | f-016 |
| f-023.39 Briefing flagged items | `register_briefing_line` | `flagged` | f-049 |

### 1.11 Reading a result in the AI helper

The helper's read-aloud button calls `speak(text)` in parts of at most 3,000 characters, played one after the other, and shows Stop while it plays.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `transcribe` | Team member | Audio | Text | `capped`, `rate_limited`, `voice_failed` |
| `handle_utterance` | Team member | Text, session | Answer, action | `not_allowed`, `capped`, `ai_failed` |
| `speak` | Team member | Text | Audio | `capped`, `voice_failed` |
| `get_briefing` | Team member | — | Summary | `capped` |
| `save_voice_settings` | Team member, own | `voice_answers`, `briefing_on` | — | — |

Server-only: `register_voice_question`, `register_voice_screen`, `register_voice_form`, `register_insight`, `register_briefing_line` (features at start-up).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `users` (f-001): `language`, `voice_answers`, `briefing_on`, `last_briefing_at` | Voice view, briefing | Settings, briefing |
| `config` (f-004): `natural_voice_name`; `business_profile.app_language` | `speak` | f-004 |
| Each feature's tables and f-005 summaries | Registered functions | — |
| `ai_usage` (f-022) | — | Each call |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Groq Whisper, through Mgmt's gateway | Speech to text, five languages | The user is asked to type |
| Amazon Polly neural voices, through Mgmt's gateway | Spoken answers | The device's own voice, same language |

## 5. Security

- Every answer passes the same role checks as the screen it reads; Staff hear only what Staff see.
- No audio, transcript or answer is stored by the instance or the gateway. Amazon never uses the text sent to Polly to improve its services, and holds it only to provide the speech, under the AWS AI services opt-out policy of Mybizz's AWS organisation; Groq keeps no copy under zero data retention for Mybizz's account; both are set by `mb-5-mgmt` f-079.
- Names never reach the AI in figures and briefings; restricted people's records never reach it.

## 6. Text and languages

The voice view, prompts and messages exist in all five languages. WhatsUp understands and answers each user in that user's language (rule 3).

## Links

- **Governs:** [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the spend limit); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md) (Groq and Amazon Polly); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (answers in the user's language).
- **Uses:** [[[default:anvil-docs/client/customisation/javascript/accessing-javascript]]](C:/dev/project-library-global/anvil-docs/client/customisation/javascript/accessing-javascript.md) (the microphone and speech through anvil.js); [[[default:anvil-docs/client/navigation/routing/_index]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/_index.md) (the /whatsup address); [[[default:anvil-docs/other-concepts/working-with-files/media/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/working-with-files/media/quickstart.md) (audio passed as Media); [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) (gateway requests to Mgmt); [[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) (run_assist and the AI layer); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (create_task); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md).
- **Built from:** [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-023/shared-f-023-schema]]](C:/dev/project-library-global/shared-features/shared-f-023/shared-f-023-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-023/tests]]](C:/dev/project-library-global/shared-features/shared-f-023/tests.md).
- **Topics:** AI and voice; screens; outside services; security.
