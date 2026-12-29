---
title: "ai-assists"
updated: "2026-12-23"
doc-id: "mb-afe74c25"
type: record
aliases: ["mb-afe74c25"]
---
# AI assists (f-022), sample data (f-015) and ease of use (f-006)

The AI helper, the assists, website text, social captions, the AI layer, costs and limits, sample data, and tooltips and language. WhatsUp and everything spoken are in `ai-whatsup-voice.md`. The rollout, costs and limits here cover both files.

Each feature carries its number and the applications that use it, for example: AI helper (f-022.3 - fda, subs, cs, ecom).

Where a technical fact here differs from `mb-3-cs-architecture-reference.md`, the architecture reference is correct.

**Language (decision 26):** the client chooses the business language, and each user has a language of their own. Screens, help videos and spoken answers follow the user's language; the website, documents and sample data follow the business language. Where this file says "app language" or "the application's language", this rule decides which of the two is meant.

## 1. Purpose

The AI and voice layer of the Mybizz applications, and its sample data, are built as part of each application. The goal is to introduce AI and voice in a way that increases value to team members, minimises duplicate build effort, and preserves the existing workflow structure of the app.

The strategy is one reusable AI helper component that serves many AI features through one shared way of working, instead of separate standalone AI tools inside each page. The AI and voice layers are post-core enhancements: they are implemented after the core application has been coded and tested.

### Objectives

- Deliver high perceived value to team members early, especially during onboarding and setup.
- Reuse one architectural pattern across all AI assists, so that the first implementation does the heavy lifting for the rest.
- Keep team members in context by offering AI assistance in a floating window instead of forcing separate navigation flows.
- Make future AI expansion simple: additional assists are added through the same shared framework.
- Show every data-dependent AI feature working from a client's first day, through sample data the Owner clears with one button.
- Provide a complete voice interaction loop (speak → understand → respond) that works on any browser, any device, with no additional cost to the client.

### Guardrails

- AI and voice remain enhancement layers, never dependencies: the core application never depends on the AI. Every AI failure returns a clear message and leaves the form usable.
- Data-dependent features run on sample data until the Owner clears it, then on the client's real data; on real data too thin for a credible result, each says so and names what is needed instead of guessing.
- The UI preserves the team member's context rather than redirecting team members into separate AI pages.
- The architecture stays centralised so future additions do not multiply maintenance overhead. No bespoke page-specific AI tools are built.
- Prompt quality and output usability matter more than feature count.
- The voice guardrails are in `ai-whatsup-voice.md`, beside the features they govern.

### Outcome

Each Mybizz application gains a coherent AI layer that feels integrated, premium and expandable rather than bolted on. The application's value comes not only from the individual assists, the further AI functions and the voice module, but from the fact that they are delivered through one elegant reusable assistant model that is easy to place throughout the app.

## 2. The AI helper

### AI helper (f-022.3 - fda, subs, cs, ecom)

One reusable custom component, `AIHelperComponent` in `components/` (`custom-component-requirements-matrix.md`), is used on every relevant page. A trigger button placed in the host form opens a floating window over the current page, so the team member never leaves the page. The window holds:

- a menu of the available assists;
- a dynamic working area that loads the selected assist's fields and instructions;
- a result area for the generated text;
- a microphone button for voice input and a button that reads the result aloud (Voice input, f-023.4, and Spoken result, f-023.5, in `ai-whatsup-voice.md`).

One component is preferable to separate AI implementations in individual pages because it centralises the integration point, reduces maintenance effort and serves every assist. Voice needs no separate component or integration point: spoken text flows through the same shared AI request pipeline as typed text.

The helper feels like a contextual assistant rather than a separate subsystem. It is reachable anywhere it is relevant, but it does not dominate core workflows or interrupt form completion unnecessarily. The current page stays visible, so the team member remains grounded in the task already being performed. The component supports quick open, quick close, assist switching, result copying, voice input, spoken output, and clean handoff back into the host form.

### Assist menu (f-022.4 - fda, subs, cs, ecom)

A menu or selector lists the available assists. The team member is not locked into one assist and can switch.

### Assist preselection (f-022.5 - fda, subs, cs, ecom)

The host form passes its context. The helper detects the page or workflow where it was opened and preselects the most relevant assist automatically. For example, the invoicing area opens with the invoice message generator, while a profile or onboarding context opens with the bio/profile writer. The initial default feels intelligent and reduces friction.

### Copy result (f-022.6 - fda, subs, cs, ecom)

Every result has a one-click copy-to-clipboard action, so team members can immediately reuse generated output.

### Insert result (f-022.7 - fda, subs, cs, ecom)

The result is readable, and can be edited before saving or using it. Clear action choices put it into the form it belongs to: insert, replace or append, or cancel. Generated content does not remain isolated in the helper: it reaches the workflow field either through direct insertion or through copy, edit and save actions controlled by the team member. AI output feels embedded in normal business workflows rather than like a detached experiment.

### Where the helper is placed

The host areas are: onboarding and profile setup, services configuration, FAQs, quotes, blog and social publishing, website edit mode, the Team Inbox reply composer, invoicing, and clause-related legal explanation areas. Each host form uses the same helper button and the same floating component, with the default assist varying by form: one component, one integration point, many assist types.

| Host form | Its build ticket |
|---|---|
| Business Profile | 18 |
| ServiceEditorForm | 21 |
| QuoteEditorForm | 38 |
| BlogEditorForm | 36 |
| Team Inbox compose | 29 |
| InvoiceEditorForm | 23 |
| ContactViewerForm | 20 |
| EditModeComponent | 11 |
| SharePanelComponent | 13 |

## 3. The assists

The scoping counts ten assists; the tenth holds two features. All of them can be spoken to instead of typed to (Voice input, f-023.4) from the moment voice is implemented.

| Order | Assist | Why |
|---|---|---|
| 1 | Bio/profile writer (f-022.8 - fda, subs, cs, ecom) | Highest perceived value, easiest to build, strong onboarding impact |
| 2 | Service description generator (f-022.9 - fda, subs, cs) | Useful during setup, saves client time, straightforward prompt pattern |
| 3 | FAQ generator (f-022.10 - fda, subs, cs, ecom) | Naturally derived from service descriptions with little extra client effort |
| 4 | Quote generator (f-022.11 - subs, cs, ecom) | Strong direct revenue value, obvious premium-feeling feature |
| 5 | Blog post drafts (f-022.12 - subs, cs, ecom) | Strong fit with content publishing and social/blog workflows already present in the app |
| 6 | Email response suggestions (f-022.13 - subs, cs, ecom) | Everyday utility feature that keeps team members inside the application |
| 7 | Invoice message generator (f-022.14 - subs, cs, ecom) | Small but polished feature that improves professionalism |
| 8 | Terms and conditions plain language explainer (f-022.15 - fda, subs, cs, ecom) | Good strategic fit with Clause Builder functionality |
| 9 | Customer sentiment summary (f-022.16 - subs, cs, ecom) | Shows its worth from the client's first day on sample data |
| 10 | Booking insights (f-022.17 - subs, cs) | Shows its worth from the client's first day on sample data |
| 10 | Availability insights (f-022.18 - subs, cs) | Shows its worth from the client's first day on sample data |

**Added on 2026-12-23 (decision 49):** Product description generator (f-022.30 - subs, cs, ecom) writes the description of a product from its title, options and the team member's notes.

### Assists that need a history of data

Assists 9 and 10 and the business figures of `ai-whatsup-voice.md` sit in the same shared AI helper architecture and follow the sample data guardrail of section 1.

| Assist | What it does | Credible on real data when |
|---|---|---|
| Customer sentiment summary | Analyses stored communication history and customer interaction patterns to produce a sentiment summary for a given customer. Helps the team member understand the health of a customer relationship before a meeting or before sending a quote | The client has at least 3 months of activity in the application and stored communication with the customer concerned |
| Booking insights | Analyses booking history and patterns to surface peak demand and service popularity. Helps the team member make decisions about service offerings | The client has at least 3 months of booking history |
| Availability insights | Analyses booking history and patterns to surface insights about availability and underused slots. Helps the team member make decisions about scheduling | The client has at least 3 months of booking history |

## 4. Website text and social captions

These functions use the same helper, request layer and prompt pattern as the assists.

### Website text in edit mode

In edit mode on a website page, a landing page or a published blog post (f-027, f-028, f-030), the Owner or Manager selects a text element and opens the AI helper. The result replaces the selected text when the Owner or Manager accepts it; nothing is published until the Owner or Manager presses Save.

| Feature | What it does |
|---|---|
| Website text (f-022.19 - subs, cs, ecom) | Writes the selected text |
| Shorter text (f-022.20 - subs, cs, ecom) | Rewrites it shorter |
| Warmer text (f-022.21 - subs, cs, ecom) | Rewrites it warmer |
| Professional text (f-022.22 - subs, cs, ecom) | Rewrites it more professional |
| Text translation (f-022.23 - subs, cs, ecom) | Translates it into the app language |
| First website text (f-022.24 - subs, cs, ecom) | During onboarding, writes the first website text from the business profile |

### Social captions (f-022.25 - subs, cs, ecom)

On publishing a blog post (f-030), the social caption assist writes one caption per platform, as `spec-sm-syndication.md` specifies, in the app language. The captions are stored in `blog_posts.share_captions` and can be edited and regenerated in the Share panel.

## 5. The AI layer

One shared AI request layer (`server_ai/`) handles prompt composition, prompt submission, model invocation, result return and error handling consistently across the app. This keeps model choice and request logic centralised, making it easy to improve prompts, swap AI providers, or add common safeguards without touching every host form.

### AI on Mybizz's keys (f-022.1 - subs, cs, ecom)

- Platform applications, such as Mybizz-CS, run the AI layer on Mybizz's keys, within fair-use limits.
- Every AI and Groq request is routed through the Mybizz management app (Mgmt), which holds Mybizz's AI provider keys. Client instances hold no Mybizz AI keys.
- Mgmt passes each AI and speech request to Groq and returns the result without storing or logging its content; it records only each client's usage counts, so Mybizz can see each client's AI use.
- Mybizz's Groq organisation has Zero Data Retention switched on, so Groq keeps no copy either.

### AI on the client's own OpenRouter key, with a monthly spending ceiling (f-022.2 - fda)

Mybizz Front Desk Assistant, an AI solution, runs the same one Mybizz AI layer on the client's own OpenRouter key.

### How every request runs

1. Collect team member input from the current form context or the helper's input fields, typed or spoken via Groq Whisper.
2. Compose a prompt using page context plus data the team member supplies.
3. Send the request through the one shared AI request function to the chosen model, which returns structured text.
4. Display the response inside the helper's result area.
5. Speak the response by Amazon Polly, in the application's language, where appropriate (voice questions).
6. Allow the team member to copy, edit, and save the result into the appropriate application field or workflow.

Speech is transcribed on the server within this same layer: the audio bytes are sent to the Anvil server module, passed through Mgmt to Groq Whisper, and the resulting text is returned to the browser before being passed into the AI helper prompt pipeline.

### How an assist is defined

Each assist is defined by its identity, its required input fields, its context mapping, its prompt template and its result-handling behaviour. A new assist is a new menu item with its prompt and configuration, not a rebuild of the component shell. The code structure repeats while prompts and field mappings change; that is why the first assist is the hardest and each further assist is mostly a new prompt.

## 6. Costs and limits, AI and voice

### Costs

No additional cost passes to the client for any AI or voice feature.

| Service | Provider | Paid by | Estimated cost at 100 clients |
|---|---|---|---|
| AI text generation | LLM provider (configurable) | Mybizz | Depends on usage |
| Speech to text | Groq Whisper API | Mybizz | About £1.50 per month in total: about £0.015 per client per month at typical usage, negligible at scale |
| Text to speech | Amazon Polly neural voices, in the application's language | Mybizz | $16 per million characters |
| Text to speech (fallback) | Browser SpeechSynthesis, same language | No one | Zero |
| Intent processing | The shared AI request pipeline | — | No additional cost |
| Data retrieval | Existing Anvil server functions | — | No additional cost |
| Morning briefings | LLM + Groq | Mybizz | One briefing per team member per day |
| Follow-up questions | LLM | Mybizz | Minimal — short context window |
| Assists 9 and 10 | LLM | Mybizz | Higher token use — larger data context |
| Voice tier 4 (form filling) | LLM | Mybizz | Slightly higher token use than a tier 3 query |
| Voice tier 5 (business intelligence) | LLM | Mybizz | Low — the instance computes the figures; the LLM only writes the answer |
| Website text and social captions | LLM | Mybizz | Short prompts, a few per published page or post |

### Limits

Each client's AI and natural voice use is metered and limited ([[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md)). The budget is £5.60 a month per client, covering AI writing and insight, speech to text and natural voice.

| Feature | Rule |
|---|---|
| AI usage records (f-022.26 - subs, cs, ecom) | The shared service layer records the cost of every AI and voice request in the instance, in its own `ai_usage` rows, and the heartbeat reports the month's total to Mgmt |
| AI usage warning (f-022.27 - subs, cs, ecom) | At £5.60 a month, the Owner and Mybizz are emailed |
| AI usage limit (f-022.28 - subs, cs, ecom) | At £16.80 a month, AI and natural voice pause until the next month. Voice input falls back to typing and spoken answers to the browser's built-in voice in the same language, so every screen keeps working |
| AI rate limit (f-022.29 - subs, cs, ecom) | At most 20 AI requests a minute per instance; further requests wait |

**Shared limit:** the Groq organisation carries a spend limit of £1,700 a month with alerts at 50%, 75% and 90%, which covers every client at its stop at 100 clients.

## 7. Sample data

### Sample data (f-015.1 - subs, cs, ecom)

Every new client instance starts with a full set of sample data, so the dashboard, reports, AI assists and voice questions show real-looking results from the client's first day.

It holds three months of activity for a business in the client's own trade, in the client's system currency and app language: contacts, companies, services, bookings, packages, orders, time entries, quotes, invoices and payments, email campaigns with results, leads from several sources, tasks, blog posts and reviews. The summary tables are computed from it, so every dashboard figure is filled.

- Every sample row is recorded in one table, `sample_rows` (table name and row id), so the instance always knows which rows are sample data.
- Sample contacts use addresses at `example.com`, a domain reserved for examples that delivers no email. The application sends no email, reminder or campaign to a sample contact, takes no payment for a sample invoice, and leaves every sample record out of the accounts export.

The design of f-015 is in [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md).

### Sample data banner (f-015.2 - subs, cs, ecom)

While sample data exists, every screen shows a banner: "You are viewing sample data. Clear sample data." The banner disappears when the clearing task completes.

### Clear sample data (f-015.3 - subs, cs, ecom)

- The Owner clears the sample data with one button, **Clear sample data**, on the dashboard banner and in Settings.
- A confirmation dialog states that the step cannot be undone.
- A background task deletes every row recorded in `sample_rows`, then empties `sample_rows` and recomputes the summary tables from the client's real data.
- Rows the client created stay untouched. A real record that links to a sample record (a real booking for a sample service) keeps its own data, and the link is emptied.
- The audit log records who cleared the sample data and when.

## 8. Ease of use, help and language

Every workflow follows the natural order of the task, and screens follow the order in which the Owner thinks. Packages: `components/`, `shared/`.

### Tooltips (f-006.1 - fda, subs, cs, ecom)

Every feature has a plain-language tooltip, which opens the feature's short help video in a pop-up.

### Tooltip switch (f-006.2 - fda, subs, cs, ecom)

Each team member and customer can switch tooltips on or off.

### Help videos (f-006.3 - fda, subs, cs, ecom)

A team member or customer learns by watching, exactly where the question arises. The pop-up uses the video component (f-029) and plays the video in the app language. Help videos are held once per language in a Mybizz-owned Cloudflare R2 bucket at `media.mybizz.live` and played as direct video addresses. They set no cookies.

### App language (f-006.4 - fda, subs, cs, ecom)

The client chooses the app's language: English, French, German, Spanish or Italian (`business_profile.app_language`: `en` / `fr` / `de` / `es` / `it`). Screens, emails and help videos follow that choice. English is complete at launch; the other languages are added one at a time, each offered once its translation is complete and checked. No right-to-left language is offered.

Translation follows [[[default:specifications-global/spec-translation|Translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md):

- Every fixed text, on screens, in emails and in documents, has a phrase key instead of being typed into the screen; this makes a new language possible without rebuilding a screen. The Designer holds the key; each form calls `translate_form(self)` after `init_components`, and code uses `t(key, **values)`. Server functions return phrase keys with values, never finished text.
- One phrase file per language (`en.py`, `fr.py`, `de.py`, `es.py`, `it.py`); Spanish is Spain's. Plural forms by each language's rule; dates, numbers and money through `formats.py`, on browser and server alike.
- System emails, invoice, quote and statement PDFs, sample data and the public website's fixed text are in the app language. Client-edited email templates are stored per language (`email_templates.language`).
- Anvil's Users emails (password reset, email confirmation, two-factor reset) carry all five languages, English first, set once in App 3.
- Stripe Checkout is given the app language as `locale`.
- AI translates every key from English, applying the fixed glossary of product terms; a language is offered when every key exists in it (test ST-14). A wrong translation reported through Help is corrected in the phrase file and released to every client.

## 9. AI helper screen

The screen requirement of `AIHelperComponent`.

### 9.1 Form

| Item | Value |
|---|---|
| Module path | `components.AIHelperComponent` |
| Purpose | The one reusable AI helper: a trigger button on the host form, a floating window with the assist selector, the working area and the result area, result actions, voice input and spoken output (ticket 09, G-22, G-23) |
| Screen type and width | Custom component; the floating window opens over the current page without navigation, in the host's viewport |
| Layout | A component form built from theme components; every request goes through the shared AI request layer in `server_ai/`, routed through Mgmt |
| Route | None — a component |

### 9.2 Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| Trigger button | `m3.Button` (`btn_ai_trigger`, filled, icon `mi:auto_awesome`) | The theme's filled button is the one primary action on the host area where it is placed; the host places it beside the field it serves (section 2, Where the helper is placed) | `primary-button` | — | `ai.open` |
| Floating window container | `m3.Card` (`card_ai_window`, elevated) | The floating window over the current page; elevated for emphasis (DESIGN.md cards: elevated only where emphasis is needed) | `elevated-card` | mobile | — |
| Window title | `m3.Text` (`text_ai_title`) | The assist's name | `title-medium` | — | set per assist, e.g. `ai.assist.bio.title` |
| Assist selector | `m3.DropdownMenu` (`dd_assist`) | The theme's dropdown menu lists the ten assists; the host's context preselects the matching one, and the team member can switch | `outlined-select` | — | `ai.assist.label` |
| Working area | Anvil `ColumnPanel` (`col_ai_inputs`) | The selected assist's input fields, loaded by the component (dynamic content region) | — | mobile | — |
| Voice input button | `m3.IconButton` (`ibtn_mic`, icon `mi:mic`) | The microphone starts speech-to-text through the server (Groq Whisper via Mgmt); the transcription fills the assist's fields as if typed (voice tier 1) | `icon-button` | — | `ai.speak` |
| Generate button | `m3.Button` (`btn_generate`, filled) | The request's one primary action | `primary-button` | — | `ai.generate` |
| Result area | Anvil `ColumnPanel` (`col_ai_result`) | The generated result, readable and editable before use | — | mobile | — |
| Result text | `m3.Text` (`text_ai_result`) | The generated text | `body-medium` | — | — |
| Spoken-output button | `m3.IconButton` (`ibtn_speak`, icon `mi:volume_up`) | Reads the result aloud by Amazon Polly; browser SpeechSynthesis in the same language if Polly does not answer (G-23) | `icon-button` | — | `ai.speak_result` |
| Copy action | `m3.Button` (`btn_copy`, text) | Low-emphasis action (spec-ui-standards section 8.1) | `tertiary-button` | — | `ai.result.copy` |
| Insert action | `m3.Button` (`btn_insert`, outlined) | Places the result into the host field the component was opened from | `secondary-button` | — | `ai.result.insert` |
| Replace action | `m3.Button` (`btn_replace`, text) | Replaces the host field's content | `tertiary-button` | — | `ai.result.replace` |
| Append action | `m3.Button` (`btn_append`, text) | Appends to the host field's content | `tertiary-button` | — | `ai.result.append` |
| Cancel action | `m3.Button` (`btn_cancel`, text) | Closes the window; the host form keeps working | `tertiary-button` | — | `ai.result.cancel` |
| Loading indicator | `m3.LoadingIndicator` (`load_ai`, hidden, contained) | Shown while the request runs, over other content | — | — | — |
| Failure message | `m3.Text` (`text_ai_error`, hidden) | A clear message when the AI is unavailable; the host form keeps working (ticket 09, SR-43) | `body-small` | — | `ai.unavailable` |

### 9.3 Data

| Element | Table | Column |
|---|---|---|
| Assist list | — | The ten assists held in `server_ai/assists` (ticket 43) |
| Host context | — | The host passes its context; the component preselects the matching assist |
| Voice transcript | — | Speech-to-text through `server_ai/ai_request_layer`; never stored or logged anywhere (ticket 09) |
| Result | — | Held in the component state only; nothing of the AI channel is stored or logged in the instance or Mgmt (AC-S13) |

### 9.4 Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Open the window | `btn_ai_trigger_click` | — | The floating window opens over the current page with the matching assist preselected |
| Switch assist | `dd_assist_change` | — | The working area loads the assist's fields |
| Generate | `btn_generate_click` | `request(assist, inputs, context)` (`server_ai/ai_request_layer`; routed through Mgmt) | The result appears in the result area; failures show `ai.unavailable` and the host form keeps working |
| Speak the input | `ibtn_mic_click` | `request` with the audio transcript (`server_ai/voice_service` path via Mgmt) | The transcription fills the assist's fields as if typed |
| Speak the result | `ibtn_speak_click` | None | The result is spoken by Amazon Polly, or by browser SpeechSynthesis if Polly does not answer (open point 1, section 11) |
| Copy | `btn_copy_click` | None | `navigator.clipboard.writeText` copies the result |
| Insert / Replace / Append | `btn_insert_click` / `btn_replace_click` / `btn_append_click` | None | The result goes into the host field; the window closes |
| Cancel | `btn_cancel_click` | None | The window closes; nothing is written |

### 9.5 Empty State

| Part | Content |
|---|---|
| Icon | None — the window opens with the assist's fields |
| Heading | The assist's title |
| Body text | `ai.assist.hint` states what the selected assist does and what to fill in |
| Primary action | Generate (`ai.generate`) |

### 9.6 Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | none |
| SignedOut | none |

The helper is placed on the host forms whose roles the access matrix allows; UF-30 lists Owner, Manager, Admin, Staff. Data-dependent assists 9 and 10 give results on the sample data from the first day and on real data once it is cleared; on thin real data they say what they need (UF-30).

### 9.7 Text

| Phrase key | English text |
|---|---|
| `ai.open` | Get AI help |
| `ai.assist.label` | Assist |
| `ai.generate` | Generate |
| `ai.speak` | Speak your request |
| `ai.speak_result` | Read the result aloud |
| `ai.result.copy` | Copy |
| `ai.result.insert` | Insert |
| `ai.result.replace` | Replace |
| `ai.result.append` | Append |
| `ai.result.cancel` | Cancel |
| `ai.unavailable` | The AI helper is unavailable right now. You can keep working — nothing was lost. |
| `ai.assist.hint` | Set per assist with the assist's own text |

### 9.8 Help Videos

| Process | Help video |
|---|---|
| Using the AI helper | `master_template` help entry `ai.helper` — played in the app language |
| Speaking instead of typing | `master_template` help entry `ai.voice` |

### 9.9 User Flows

| Flow | Part this form plays |
|---|---|
| UF-30 Using the AI helper | The whole flow: open, switch assist, fill, generate, insert |
| UF-31 WhatsUp voice | Voice input is tier 1 of the same component; the mobile view is `ai.WhatsUpForm` |
| UF-16 Content management and edit mode | The website-text function in edit mode uses this helper (G-27, G-28, G-30) |
| UF-42 Sharing a blog post | The social caption assist runs through this component's request layer |
| UF-43 Clearing the sample data | Assists 9 and 10 move from sample data to the client's own data when it is cleared |

## 10. Build plan, AI and voice

### Phases

| Phase | Delivers | Aim |
|---|---|---|
| 1. Foundation | The AI helper component shell: trigger button, floating window, assist selector, shared request pipeline, result handling, clipboard support, and Groq Whisper microphone input wired to the text fields. Voice tier 1, since it requires only wiring the microphone to the existing input fields | The reusable framework rather than breadth of feature count. It establishes the canonical data flow of every assist (section 5); once this loop works well, the rest of the rollout is mostly repeatable prompt and field design work |
| 2. First-value assists and WhatsUp task creation | The bio/profile writer first, because it combines high appeal to team members with low implementation complexity. Service description and FAQ generation follow quickly, because they fit onboarding and setup workflows and reuse very similar prompt handling. Voice tier 2 (task creation), alongside the task-related AI assists. The mobile-optimised WhatsUp shortcut, published as a bookmarkable browser link | Validate the interaction model, prompt quality and save-back workflow while delivering clear value to team members early |
| 3. Revenue and workflow assists plus voice questions | Once the first-value assists are stable: quote generation, blog post drafts, email response suggestions, invoice message generation and the plain-language terms explainer. Voice tier 3 (spoken questions with text-to-speech responses), which adds the data retrieval and spoken response layer | Extend AI from onboarding into recurring daily workflow usage, turning AI from a novelty into an ongoing retention feature inside the application |
| 4. Data-dependent intelligence and deeper voice | The sample data first, because every data-dependent feature is built and shown on it. Then customer sentiment summaries, booking and availability insights, voice tier 4 (voice form filling), voice tier 5 (business intelligence by voice), and the deeper voice features: morning briefing, follow-up questions and the natural-sounding voice | Build the data-dependent and deeper voice features on top of the established voice foundation |

### Development sequence

1. Reserve clean architectural space in relevant forms for AI helper usage.
2. Build the reusable AI helper component shell and shared request pipeline, including Groq Whisper microphone input.
3. Implement the bio/profile writer as the first production assist (voice-addressable immediately).
4. Add service description and FAQ generation.
5. Deliver WhatsUp task creation (tier 2) and the mobile shortcut.
6. Expand into quotes, blog drafts, email suggestions, invoice messaging, and terms explanation.
7. Add tier 3 voice questions with the spoken response layer.
8. Build the sample data, the `sample_rows` record and the Clear sample data button.
9. Add sentiment summary and booking and availability insights, built and shown on the sample data.
10. Add voice tier 4 (voice form filling) for booking, contact, invoice, task and quote.
11. Add voice tier 5 (business intelligence by voice) with its analysis functions.
12. Add the morning briefing, follow-up questions and the natural-sounding voice.
13. Add the website-text function in edit mode and the social caption assist.

### Delivery estimate

- **Helper architecture plus all ten assists:** roughly three to four days including prompt tuning, because the architecture avoids rebuilding the same pattern repeatedly.
- **Voice module** (Groq Whisper wiring, text-to-speech and tiers 1 to 3): approximately one more day, given the shared pipeline architecture.
- **Deeper voice features, assists 9 and 10, voice tiers 4 and 5, the sample data and the further AI functions:** estimated separately when their phases are planned.

The credibility of this estimate depends on keeping the design centralised. The first assist consumes the most effort, because it establishes the API connection, result-handling logic and UX conventions for the rest. After that, expansion is much more mechanical.

### Ticket 09 — Shared component: AIHelperComponent

**Feature:** G-22, G-23; shared custom component 6 of 11.
**Depends on:** 02 (phrase keys), 04 (the `ai_request_layer` seam).

#### Forms

- `components.AIHelperComponent` — trigger button placed on the host form; floating window over the current page with the assist selector, working area and result area; the host passes its context and the component preselects the matching assist; result actions copy, insert, replace, append, cancel; microphone input (speech-to-text through the server) and spoken output; on failure a clear message and the host form keeps working

#### Server functions

- `server_ai/ai_request_layer.request(assist, inputs, context)` — already created at ticket 04; this ticket completes the request/response contract the component needs (no assist logic — the ten assists are ticket 43)

#### Tables

- None — AI and speech content is never stored or logged anywhere (design doc §23.9; AC-S13).

#### Acceptance tests

- `SR-43` — every AI failure returns a clear message and leaves the host form working
- `SR-53a`, `SR-45a` — payload rules: no personal data beyond placeholder labels; nothing stored or logged
- Tests 4.8–4.9 (spec-test-specification) — AI channel isolation

#### Security criteria

- B5 — every request carries the instance's Bearer token to Mgmt, which alone holds Mybizz's Groq keys; Groq Zero Data Retention on
- AC-S13 — a customer's name is never sent to the AI layer; nothing of the channel is stored or logged in the instance or Mgmt

### Ticket 43 — G-22 AI assistance

**Feature:** G-22 AI assistance (UF-30; `spec-ai-implementation.md` in full — architectural model, ten assists, rollout phases, data-dependent assists, sample data, further AI functions, data flow, technical approach, risks and guardrails, development sequence; SR-42–SR-44b; FR-26).
**Depends on:** 09 (AIHelperComponent and the request layer's contract), 25 (the dashboard's summaries the data-dependent assists read).

#### Forms

- None new. The AIHelperComponent (ticket 09) is integrated by its host forms' own tickets (section 2, Where the helper is placed).

#### Server functions

- `server_ai/assists` — the ten assists behind the request layer; the website-text and social-caption functions
- `server_settings/sample_data_service` — the sample data loaded for the client's trade (loaded by Mgmt at provisioning; this instance-side service records every row in `sample_rows`, sample contacts at `example.com`), and Clear sample data: removes every recorded row, empties the links from real rows, recomputes the summaries, refused for every role but Owner (UF-43)

#### Tables

- `sample_rows` and every table the sample data populates; the summary tables (recompute)

#### Acceptance tests

- `SR-42`–`SR-44b`; tests 4.10–4.11 (sample-data isolation: no email, payment, reminder or export ever touches a sample record)
- Assists 9 and 10 give results on the sample data from the first day and on the client's own data once cleared; on thin real data they say what they need
- UF-30, UF-43

#### Security criteria

- B5, AC-S13 — no AI content stored or logged in the instance or Mgmt; Groq Zero Data Retention on; no AI key in any instance
- Sample data: never emailed, never paid, never exported (SR-44b); Clear is Owner-only and audited

## 11. Open points

| # | Point | What the texts say |
|---|---|---|
| 1 | How the helper's read-aloud button gets its voice | The screen (16 December) names no server function for it, because the browser spoke the result. Amazon Polly (decision 21) is called from the server |

## 12. Replaced wording

Wording of earlier versions that sections 1 to 10 no longer use, and what replaced it.

| Subject | Earlier wording | Version | Replaced because |
|---|---|---|---|
| Voice of the helper | "A text-to-speech output function: browser SpeechSynthesis by default, and Groq TTS for the natural-sounding voice." | Specification, 16 December | Decision 21: Amazon Polly |
| Voice of a response | "Speak the response via browser SpeechSynthesis where appropriate (Tier 3 queries)." | Specification, 16 December | Decision 21 |
| Cost of the default voice | "Text to speech (default)", Browser SpeechSynthesis, paid by no one, zero | Specification, 16 December | Decision 21 |
| Cost of the natural voice | "Text to speech (natural voice)", Groq TTS, paid by Mybizz, "Same negligible range as Groq Whisper" | Specification, 16 December | Decision 21 |
| Stop at £16.80 | "spoken answers to the browser's built-in voice", without "in the same language" | Specification, 16 December | Specification, 17 December |
| Read-aloud button | "Browser SpeechSynthesis by default; Groq TTS where the natural-sounding voice is on (G-23)"; result: "The browser speaks the result (SpeechSynthesis or Groq TTS)" | AI helper screen, 16 December | Decision 21 |
| App languages | `app_language` list with `pt` (Portuguese) | Architecture reference, 16 December | Decision 21 names the five languages, without Portuguese |
| Deals | Deals in the sample data, and in development step 10 ("booking, contact, invoice, task, quote and deal") | Specifications, 16 and 17 December | Decision 30: the separate deals board and `deals` table are dropped; the 18 December specification leaves deal out of step 10 |

## 13. Source files

| Original file | Holds | Title | Status | Labels | Created | Updated | doc-id |
|---|---|---|---|---|---|---|---|
| `02-spec-ai-implementation-LAST-FULL-2026-12-17.md` | The specification of 17 December | spec-ai-implementation |  |  |  | 2026-12-17 | mb-c145dbbc |
| `spec-ai-implementation-full-16-december.md` | The fullest AI and voice specification, including sample data | spec-ai-implementation |  |  |  | 2026-12-16 | mb-c145dbbc |
| `spec-ai-implementation.md` | The same specification as it stood on 18 December, before scoping removed it | spec-ai-implementation |  |  |  | 2026-12-18 |  |
| `ai-sections-from-concept-and-architecture.md` | AI and voice sections of the concept, architecture reference and explainer, as of 16 December | Mybizz-CS AI sections of the concept and architecture reference |  |  |  | 2026-12-22 |  |
| `AIHelperComponent-requirement.md` | The AI helper screen | AIHelperComponent-requirement | draft |  |  | 2026-12-16 | mb-ba2646e2 |
| `ticket-component-ai-helper.md` | Build ticket | 09 — Shared component: AIHelperComponent | open | [ready-for-agent] | 2026-11-17 | 2026-12-16 | mb-e00bab3a |
| `ticket-ai-assistance.md` | Build ticket | 43 — G-22 AI assistance | open | [ready-for-agent] | 2026-11-17 | 2026-12-16 | mb-87c74219 |
| `readme.md` | The list of these files | Mybizz-CS AI scoping, held together |  |  |  | 2026-12-22 |  |

The readme's rule for the original files: "David's scoping of the AI assists and WhatsUp voice, kept word for word. No file here is edited, trimmed or deleted until every part is confirmed to be in the folders of f-022 and f-023."
