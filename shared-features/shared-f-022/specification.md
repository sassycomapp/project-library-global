---
title: "shared-f-022-specification"
updated: "2026-12-28"
doc-id: "mb-f4483a3a"
type: feature
tags: ["AI and voice", "outside services", "security"]
aliases: ["mb-f4483a3a"]
---
# shared-f-022 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The AI layer

1. `ai_request(purpose, messages, contact_ids, audience)` in `server_ai` is the only way code reaches an AI model. `purpose` is a registered assist or a server task (for example `front_desk_draft`, `followup`); `audience` is `team` or `public`.
2. Before the call it checks `is_restricted` (f-009) for every contact in `contact_ids`; a restricted contact's records are not sent, and an assist about that person returns `restricted`. With `audience` `public`, sample rows are left out of the context outside demo mode (f-015 `is_sample`).
3. f-022.1 sends the call to Mgmt's gateway (`mb-5-mgmt` f-079) as the instance request `ai_text` (f-012 specification 1.3), authenticated by the instance's `event_push_token`; f-022.2 sends it to OpenRouter with the client's key from the Vault and the preset's model, with the provider preferences `data_collection` `deny` and zero data retention on every call; with the account's "ZDR only" setting (1.3 step 1), only providers that keep no data serve it.
4. It writes one `ai_usage` row with the purpose, provider, model, tokens, outcome and, for OpenRouter, the cost; no prompt or answer is stored.
5. Outcomes: `ok`; `invalid_output` (the answer failed the purpose's format check); `provider_error`; `capped` (the gateway's hard limit or the client's ceiling); `rate_limited` (the gateway asks the instance to wait); `restricted`. Every outcome but `ok` returns a plain message to the caller, and `provider_error` and `invalid_output` are written to `error_log`.

### 1.2 The AI helper and assists

1. `register_assist(key, feature, label, host_pages, inputs, prompt_template, output_check, save_target)` is called by each feature at start-up. The assists and their features are: `bio` (f-004), `service_description` (f-031), `faq` (f-043), `quote_text` (f-017), `blog_draft` and `social_captions` (f-030), `email_reply` (f-018 team inbox, f-048), `invoice_message` (f-032), `terms_explained` (f-026), `customer_sentiment` (f-016), `booking_insights` and `availability_insights` (f-031), `website_text` (f-027, f-028), `product_description` (f-038).
2. The helper button sits on each page in an assist's `host_pages`; the panel opens over the page with that page's assist chosen, and lists the other assists as in 1.5 step 3.
3. `run_assist(key, inputs, context_ids)` composes the prompt from the template, the page's context and the inputs, calls `ai_request` with `audience` `team`, checks the output, and returns it; the user then edits it and chooses insert, replace, append, copy or cancel. `save_target` names the field an insert fills; nothing is saved until the host page saves.
   For `email_reply`, `invoice_message` and `quote_text`, `run_assist` first replaces the name, email address and telephone number of every contact in `context_ids`, and the name of that contact's company (f-017), with labels (`customer_1`, `company_1`) wherever they appear in the prompt, and puts them back in the answer before it is shown.
4. `customer_sentiment`, `booking_insights` and `availability_insights` first count the data they need (three months of activity or bookings). On less, outside sample data, they return what is missing without calling the AI. `booking_insights` and `availability_insights` send figures and labels only.
5. Customer-facing outputs (`bio`, `service_description`, `product_description`, `faq`, `quote_text`, `blog_draft`, `social_captions`, `email_reply`, `invoice_message`, `website_text`) are written in the business language; `terms_explained`, `customer_sentiment`, `booking_insights` and `availability_insights` are written in the user's language (f-006).
6. When the gateway returns `capped`, the helper shows that AI is paused until the first day of next month, or in a demo that today's demo AI limit is reached; the page works as before.
7. In demo mode each call first passes `check_rate("ai_demo:" + user_id, 20, 1 day)` (f-009); at the limit the helper shows that today's demo AI limit is reached (f-014).

### 1.3 The client's own key (f-022.2)

1. Settings → AI (f-004 `ai`) holds the key (in the Vault), the preset (`ai_preset`) and the ceiling (`ai_monthly_ceiling`); `test_ai_key` sends one small request and shows the result (f-003 `ai_line`). The wizard step and Settings → AI tell the Owner to set the OpenRouter account's privacy setting to "ZDR only", for Google and for other models, before the key is tested; no request can set it.
2. The month's spend is the sum of the month's `ai_usage.cost`; each call reads its cost from OpenRouter's usage data for the generation.
3. The fallback: no AI call is made, and each enquiry waits in the action queue for a team member to write and send the reply (f-049). It starts:
   - when the month's spend reaches the ceiling (`ai_request` returns `capped`), with one high-priority `ai_ceiling_reached` item; it ends on the first day of the next month, when the first AI request or hourly run of that month clears it, or when the Owner raises the ceiling;
   - when OpenRouter answers 401 (key invalid or expired), 402 (no credit) or 403 with `limit_source` `openrouter_key_limit` (the key's own limit spent), or after 3 `provider_error` results in a row, with one high-priority `ai_error` item naming the cause; it ends when `test_ai_key` succeeds after the Owner's fix.
   `config.ai_fallback` (f-004) holds `none`, `ceiling` or `error` while the fallback lasts.
4. The usage page lists the month's calls by purpose, model and outcome with the estimated spend, against the ceiling.

### 1.4 Figures

f-022 registers with f-005 the daily `ai_outcomes` (successes and failures per reason) from `ai_usage`. Spend on Mybizz's keys is counted only by Mgmt's gateway; the instance holds no figure of it. `ai_usage` rows are deleted after 90 days.

### 1.5 The assists of f-022.8 to f-022.18 and f-022.30

1. Each part and its key: f-022.8 `bio`; f-022.9 `service_description`; f-022.10 `faq`; f-022.11 `quote_text`; f-022.12 `blog_draft`; f-022.13 `email_reply`; f-022.14 `invoice_message`; f-022.15 `terms_explained`; f-022.16 `customer_sentiment`; f-022.17 `booking_insights`; f-022.18 `availability_insights`; f-022.30 `product_description` (f-038). A product registers only the assists the register gives it, so Mybizz-FDA registers `bio`, `service_description`, `faq` and `terms_explained`.
2. In Mybizz-FDA `run_assist` calls OpenRouter as in 1.1 step 3. When `config.ai_fallback` is not `none`, the helper says why AI is paused and the page works as before.
3. `list_assists(page)` returns every assist the product has and the user's role allows, the page's own assists first and the first of them chosen. An assist without its record returns `needs_record`, and the helper asks for the record. Away from its host page an assist offers copy only, because the page has no field for it.
4. `customer_sentiment` reads the contact's timeline (f-016 `get_timeline`), newest first, up to 50,000 characters, and the contact's counts of bookings, orders, invoices and late payments, as the product has them. The person's name, email address and telephone number are replaced by the label `customer_1` wherever they appear, and the instance puts the name back before showing the result. The answer is checked for its four fields: `standing` (`good` / `mixed` / `at_risk` / `unclear`), `reasons`, `recent_change`, `take_care`. Nothing of it is stored.
5. `booking_insights` receives from f-031 the bookings per weekday and hour, and per service with cancellations and no-shows, for the last 12 months. `availability_insights` receives the open hours and booked hours per weekday and hour for the same period. Neither receives a name.
6. `quote_text`, `invoice_message` and `email_reply` return text only; prices, amounts and dates come from the record and are checked against it, and a figure that differs returns `invalid_output`.

### 1.6 Website text and captions

1. `website_text` takes `action`: `write`, `shorter`, `warmer`, `professional` or `translate`, with the selected text and the page's context. Only the Owner and Managers may run it (f-027).
2. `first_website_text()` runs once, during onboarding, when the business profile is complete. It writes the registered text elements of the home, about, services and contact pages as unpublished text; an element that already holds the client's own text is left as it is.
3. `social_captions` runs on a post's first publishing and on Regenerate (f-030 specification 1.4).

### 1.7 Reading a result aloud

The helper's read-aloud button calls f-023 `speak(text)`, which returns Amazon Polly's audio, or lets the device's own voice speak when Polly does not answer or the limit is reached. It is present in the products that have f-023.

### 1.8 Usage

1. The warning and the hard limit are measured by `mb-5-mgmt` f-075 and f-079; the instance shows what the gateway returns and holds no figure of spend.
2. On `rate_limited` the helper keeps the request, shows that it is waiting, and sends it again after 5 seconds, up to 12 times.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_assists` | Team member | Page | The page's assists | — |
| `first_website_text` | Owner | — | Unpublished page texts | `not_allowed`, `needs_profile`, `capped`, `ai_failed` |
| `run_assist` | Team member, by the assist's feature roles | Key, inputs, context ids | Text | `not_allowed`, `needs_record`, `not_enough_data`, `capped`, `rate_limited`, `restricted`, `ai_failed` |
| `get_ai_settings`, `save_ai_settings`, `test_ai_key` | Owner (f-022.2) | Preset, ceiling | Settings, test result | `not_allowed`, `key_invalid` |
| `get_ai_usage` | Owner | Month | Calls and spend | `not_allowed` |

Server-only: `ai_request` (every feature that uses AI); `register_assist` (features at start-up).

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `ai_usage` | Usage page, spend, f-005 | `ai_request` |
| `config` (f-004): `ai_preset`, `ai_monthly_ceiling` | `ai_request` | Settings |
| `config.ai_fallback` (f-004) | `run_assist`, `ai_request` | `ai_request`, `test_ai_key`, the monthly reset |
| Vault (f-002): the OpenRouter key | `ai_request` | Settings |
| `rate_limits` (f-009) | Demo allowance | `check_rate` |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Mgmt's AI and voice gateway (`mb-5-mgmt` f-079) | f-022.1 | `provider_error`; the page works without AI |
| OpenRouter, the client's key | f-022.2 | `provider_error`; a high-priority action-queue item (f-049) |

## 5. Security

- No Mybizz AI key in a client instance; the client's key only in the Vault.
- On the client's own key, every call asks OpenRouter for providers with no data collection and zero data retention, and the client's account is set to "ZDR only".
- No prompt or answer is stored by the instance, the gateway or the AI providers; Amazon Polly holds a text it reads aloud only as f-023 rule 12 states.
- Restricted people's records never reach the AI; booking and availability insights send figures, not names; the customer sentiment summary sends messages with the person's name, email address and telephone number replaced by a label, and its result is never stored; the email reply, invoice message and quote text assists send labels in place of the customer's name, email address, telephone number and company.
- Public AI answers never show sample rows outside demo mode.

## 6. Text and languages

The helper's texts exist in all five languages; outputs follow 1.2 step 5.

## Links

- **Governs:** [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the hard limit and rate); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md) (calls to OpenRouter and the gateway); [[[default:security-global/threat-models/sec-injection-unsafe-input]]](C:/dev/project-library-global/security-global/threat-models/sec-injection-unsafe-input.md) (prompts built from stored text); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (calling OpenRouter); [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) (the ai_text instance request); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (the client's key in the Vault); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (restriction and rate limits); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows left out of public answers); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (action queue items); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (front desk drafts and email replies); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (reading a result aloud); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (bio writer and AI settings); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (customer sentiment); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (quote text); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email reply assist); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (terms explainer); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (website text); [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md) (landing page text); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) (blog drafts and captions); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (service descriptions and insights); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (invoice message); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (product descriptions); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (the FAQ assist); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md).
- **Built from:** [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-022/shared-f-022-schema]]](C:/dev/project-library-global/shared-features/shared-f-022/shared-f-022-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-022/tests]]](C:/dev/project-library-global/shared-features/shared-f-022/tests.md).
- **Topics:** AI and voice; outside services; security.
