---
title: "shared-f-022-specification"
updated: "2026-12-22"
doc-id: "mb-f4483a3a"
---
# shared-f-022 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The AI layer

1. `ai_request(purpose, messages, contact_ids, audience)` in `server_ai` is the only way code reaches an AI model. `purpose` is a registered assist or a server task (for example `front_desk_draft`, `followup`); `audience` is `team` or `public`.
2. Before the call it checks `is_restricted` (f-009) for every contact in `contact_ids`; a restricted contact's records are not sent, and an assist about that person returns `restricted`. With `audience` `public`, sample rows are left out of the context outside demo mode (f-015 `is_sample`).
3. f-022.1 sends the call to Mgmt's gateway (`mb-5-mgmt` f-079) as the instance request `ai_text` (f-012 specification 1.3), authenticated by the instance's `event_push_token`; f-022.2 sends it to OpenRouter with the client's key from the Vault and the preset's model, with the provider preferences `data_collection` `deny` and zero data retention on every call, so only providers that keep no data serve it.
4. It writes one `ai_usage` row with the purpose, provider, model, tokens, outcome and, for OpenRouter, the cost; no prompt or answer is stored.
5. Outcomes: `ok`; `invalid_output` (the answer failed the purpose's format check); `provider_error`; `capped` (the gateway's hard limit or the client's ceiling); `rate_limited` (the gateway asks the instance to wait); `restricted`. Every outcome but `ok` returns a plain message to the caller, and `provider_error` and `invalid_output` are written to `error_log`.

### 1.2 The AI helper and assists (f-022.1)

1. `register_assist(key, feature, label, host_pages, inputs, prompt_template, output_check, save_target)` is called by each feature at start-up. The assists and their features are: `bio` (f-004), `service_description` (f-031), `faq` (f-043), `quote_text` (f-017), `blog_draft` and `social_captions` (f-030), `email_reply` (f-018 team inbox, f-048), `invoice_message` (f-032), `terms_explained` (f-026), `contact_summary` (f-016), `booking_insights` (f-031), `website_text` (f-027, f-028).
2. The helper button sits on each page in an assist's `host_pages`; the panel opens over the page with that page's assist chosen, and lists the page's other assists.
3. `run_assist(key, inputs, context_ids)` composes the prompt from the template, the page's context and the inputs, calls `ai_request` with `audience` `team`, checks the output, and returns it; the user then edits it and chooses insert, replace, copy or discard. `save_target` names the field an insert fills; nothing is saved until the host page saves.
4. `contact_summary` and `booking_insights` first count the data they need (three months of activity or bookings). On less, outside sample data, they return what is missing without calling the AI. `booking_insights` sends figures and labels only.
5. Customer-facing outputs (`bio`, `service_description`, `faq`, `quote_text`, `blog_draft`, `social_captions`, `email_reply`, `invoice_message`, `website_text`) are written in the business language; `terms_explained`, `contact_summary` and `booking_insights` are written in the user's language (f-006).
6. When the gateway returns `capped`, the helper shows that AI is paused until the first day of next month, or in a demo that today's demo AI limit is reached; the page works as before.
7. In demo mode each call first passes `check_rate("ai_demo:" + user_id, 20, 1 day)` (f-009); at the limit the helper shows that today's demo AI limit is reached (f-014).

### 1.3 The client's own key (f-022.2)

1. Settings → AI (f-004 `ai`) holds the key (in the Vault), the preset (`ai_preset`) and the ceiling (`ai_monthly_ceiling`); `test_ai_key` sends one small request and shows the result (f-003 `ai_line`).
2. The month's spend is the sum of the month's `ai_usage.cost`; each call reads its cost from OpenRouter's usage data for the generation.
3. The fallback: no AI call is made, and each enquiry waits in the action queue for a team member to write and send the reply (f-049). It starts:
   - when the month's spend reaches the ceiling (`ai_request` returns `capped`), with one high-priority `ai_ceiling_reached` item; it ends on the first day of the next month or when the Owner raises the ceiling;
   - when OpenRouter answers 401 (key invalid) or 402 (no credit), or after 3 `provider_error` results in a row, with one high-priority `ai_error` item naming the cause; it ends when `test_ai_key` succeeds after the Owner's fix.
   `config.ai_fallback` (f-004) holds `none`, `ceiling` or `error` while the fallback lasts.
4. The usage page lists the month's calls by purpose, model and outcome with the estimated spend, against the ceiling.

### 1.4 Figures

f-022 registers with f-005 the daily `ai_outcomes` (successes and failures per reason) from `ai_usage`. Spend on Mybizz's keys is counted only by Mgmt's gateway; the instance holds no figure of it. `ai_usage` rows are deleted after 90 days.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_assists` | Team member | Page | The page's assists | — |
| `run_assist` | Team member, by the assist's feature roles | Key, inputs, context ids | Text | `not_allowed`, `capped`, `rate_limited`, `restricted`, `ai_failed` |
| `get_ai_settings`, `save_ai_settings`, `test_ai_key` | Owner (f-022.2) | Preset, ceiling | Settings, test result | `not_allowed`, `key_invalid` |
| `get_ai_usage` | Owner | Month | Calls and spend | `not_allowed` |

Server-only: `ai_request` (every feature that uses AI); `register_assist` (features at start-up).

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `ai_usage` | Usage page, spend, f-005 | `ai_request` |
| `config` (f-004): `ai_preset`, `ai_monthly_ceiling` | `ai_request` | Settings |
| Vault (f-002): the OpenRouter key | `ai_request` | Settings |
| `rate_limits` (f-009) | Demo allowance | `check_rate` |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Mgmt's AI and voice gateway (`mb-5-mgmt` f-079) | f-022.1 | `provider_error`; the page works without AI |
| OpenRouter, the client's key | f-022.2 | `provider_error`; a high-priority action-queue item (f-049) |

## 5. Security

- No Mybizz AI key in a client instance; the client's key only in the Vault.
- On the client's own key, every call asks OpenRouter for providers with no data collection and zero data retention.
- No prompt or answer is stored by the instance, the gateway or the providers.
- Restricted people's records never reach the AI; analysis assists send figures, not names.
- Public AI answers never show sample rows outside demo mode.

## 6. Text and languages

The helper's texts exist in all five languages; outputs follow 1.2 step 5.
