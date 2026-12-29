---
title: "shared-f-020-specification"
updated: "2026-12-28"
doc-id: "mb-5318a13f"
type: feature
tags: ["contacts", "website pages", "security"]
aliases: ["mb-5318a13f"]
---
# shared-f-020 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The line of code (f-020.1)

1. `/_/api/embed.js` is one small script per instance; the client's line of code is `<script src="https://{instance address}/_/api/embed.js" async></script>`. The script adds the enquiry form where the client places an element with the id `mybizz-form`, and the chat bubble of f-044 when it is on.
2. The form is an iframe of the instance's page `/_/embed/form`, a small HTML page served by an HTTP endpoint and not an Anvil form, so that it loads fast inside another website and needs no Anvil session; it posts to the same address, which calls `submit_enquiry`. f-020 registers `/_/embed/form` as an embed path (`spec-client-instance-hosting`), so its `frame-ancestors` lists the domains in `config.allowed_origins` (f-004) instead of `'self'`; any other website cannot show the form.
3. `get_website_code()` returns the line for the wizard (f-003 `website_code`), Settings → Channels and Settings → Webchat (f-044).

### 1.2 Submitting

1. `submit_enquiry(fields, started_at, source)` for f-020.1 and `submit_capture(capture_id, fields, started_at, source)` for f-020.2 are public server functions.
2. Each first checks, in order: `account_state.public` is not `closed` (else `unavailable`); the hidden field is empty; at least 3 seconds have passed since `started_at`; `check_rate("form:" + HMAC-SHA-256 of the network address with `encryption_key`, 5, 1 hour)` (f-009) does not raise. A failed spam check adds to the day's `spam_blocked` and returns the normal thank-you, creating nothing.
3. It validates the fields (email format; telephone to E.164 by the business country; message up to 1,000 characters; at least an email or a telephone for f-020.1, an email for f-020.2), then in one transaction calls `find_or_create_contact` with the consent given (`pending` when the box is ticked, with `source` the form; f-016 then sends the confirmation email of the double opt-in, f-016 specification 1.1 step 4) and `create_lead` with `source`, `capture_id`, `landing_page_id` and `source_detail` (`utm_source`, `utm_medium`, `utm_campaign`, referrer, page).
4. f-020.1: it passes the enquiry to f-048 as a `messages` row with channel `webform`.
5. f-020.2: it calls f-021 `fire_event("lead_captured", contact, lead_id)` and, when the form names a sequence, `enrol_contacts(campaign_id, [contact])`; f-019 enrols a contact once. When the form has a download, it sends the thank-you text and the link through f-018 `send_email` with `kind` `transactional`. The link is a signed bucket link valid for 7 days.
6. It adds to the day's `submissions` and returns the thank-you text.

### 1.3 Capture forms (f-020.2)

1. Marketing → Capture forms lists each form with its status, views, submissions and customers won in the last 30 days.
2. `save_capture` sets the fields of rule 8; a download file is uploaded to the bucket under `captures/` (f-008). Status `draft` → `active` ↔ `inactive`; only an active form accepts submissions.
3. A capture form is placed on a page by the page editor of f-027 or f-028, which stores the `capture_id`; a page view of a page holding a form adds to the form's `views`.

### 1.4 Figures

`capture_metrics` holds views, submissions and stopped spam per form and day; the enquiry form is the row with no `capture_id`. Customers won are the form's leads whose contact has `status` `customer` (f-016), counted when the figures are read.

### 1.5 Personal data and sample rows

The contact, lead and message are registered by f-016 and f-048. The rate-limit row holds only a hash of the address and is deleted by f-009 after the hour. Public forms leave out sample rows (f-015) and outside demo mode count no sample submission.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `submit_enquiry`, `submit_capture` | Visitor | As 1.2 | Thank-you text | `unavailable`, `invalid_field`, `form_inactive` |
| `get_website_code` | Owner, Manager | — | The line of code | `not_allowed` |
| `list_captures`, `get_capture`, `get_capture_figures` | Owner, Manager | Filters / id, dates | Forms and figures | `not_allowed` |
| `save_capture`, `delete_capture` | Owner, Manager | Form fields | The form | `not_allowed`, `file_too_large` |
| `get_channel_settings` | Owner | — | Allowed domains and each channel state | `not_allowed` |
| `save_allowed_origins` | Owner | Domains | Settings | `not_allowed`, `invalid_setting` |

Server-only: `/_/api/embed.js` and `/_/embed/form` (HTTP endpoints).

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `lead_captures` | Pages, submitting | `save_capture` |
| `capture_metrics` | Figures, f-005 | Submitting, page views |
| `rate_limits` (f-009) | `check_rate` | `check_rate` |
| `contacts`, `leads` (f-016) | Figures | Submitting, through f-016 |
| `messages` (f-048) | — | f-020.1 submitting, through f-048 |
| `config.allowed_origins` (f-004) | Embed path | f-004 |

## 4. Integrations

None of its own: email through f-018, files in the client's bucket (f-008).

## 5. Security

- The form can be framed only by the client's listed domains; submissions are public, checked for spam and rate-limited per hashed network address.
- Marketing consent from a public form counts only once the address owner confirms it (double opt-in), so a stranger typing someone's address gives no consent.
- The public functions return the same answer for spam as for success, so a sender learns nothing.
- The download link is signed and expires after 7 days.

## 6. Text and languages

Screens are in the user's language (f-006). Forms, thank-you texts and emails are in the business language; fixed form texts exist in all five languages.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (public functions, endpoints and rate limits); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (public server functions); [[[default:security-global/threat-models/sec-injection-unsafe-input]]](C:/dev/project-library-global/security-global/threat-models/sec-injection-unsafe-input.md) (public form input); [[[default:security-global/threat-models/sec-denial-of-service-resource-exhaustion]]](C:/dev/project-library-global/security-global/threat-models/sec-denial-of-service-resource-exhaustion.md) (spam and submission limits); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (embed paths and frame rules); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (marketing consent); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (embed.js and the form page); [[[default:anvil-docs/how-to/serving-ui-from-http-routes]]](C:/dev/project-library-global/anvil-docs/how-to/serving-ui-from-http-routes.md) (an HTML form served by an endpoint); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (contact and lead in one transaction); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (allowed origins); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate counting); [[[default:shared-features/shared-f-016/specification]]](C:/dev/project-library-global/shared-features/shared-f-016/specification.md) (find or create contact and lead); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (confirmation and download emails); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (enrolment in a sequence); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (the lead_captured event); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (the page editor); [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md) (landing page editor); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (the chat bubble); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (the web form message); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-020/shared-f-020-schema]]](C:/dev/project-library-global/shared-features/shared-f-020/shared-f-020-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-020/tests]]](C:/dev/project-library-global/shared-features/shared-f-020/tests.md).
- **Topics:** contacts; website pages; security.
