---
title: "shared-f-003-specification"
doc-id: "mb-edfcb7ed"
updated: "2026-12-25"
---
# shared-f-003 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Registration (f-003.1)

1. The visitor opens the registration page of one product, served by Mgmt at `mybizz.live/register/{product}`; a referral link (f-013) opens it with the referral code filled in.
2. The visitor enters the fields of rule 1 and accepts Mybizz's Terms of Service and Privacy Policy. `register_start` checks rule 2, writes a `registrations` row with `state` `email_sent`, and emails the confirmation link.
3. The link calls `register_confirm_email`; the row moves to `email_confirmed` and the page shows the Cloudflare guide (rule 4).
4. The client chooses "I have sent the invitation". `register_check_cloudflare` asks Cloudflare's API for the pending invitation to Mybizz's Cloudflare user whose sender (`invited_by`) is the Owner's email, accepts it, keeps the account's id on the row, and looks in that account for the client's domain where one is needed. When all is found, the row moves to `cloudflare_ready`; otherwise the page says what is missing, and a later check looks again in the accepted account.
5. The page opens Paddle's checkout with the plan, assisted setup (where the product sells it) and referral code, and the registration id in Paddle's `custom_data` (f-013).
6. On Paddle's `subscription.activated` for that registration id, Mgmt creates the registry record and the client reference number from the row (`mb-5-mgmt` f-070), runs New client (`mb-5-mgmt` f-071), and deletes the row.
7. `registration_cleanup`, daily, deletes every row older than 7 days, first leaving the Cloudflare account that its check joined, unless a client in the registry uses that account.

### 1.2 The wizard (f-003.2)

1. New client creates one `onboarding_steps` row, `state` `open`, for each step of the product in 1.4, and sets `business_profile.onboarding_status` to `in_progress`.
2. While `onboarding_status` is `in_progress`, every Owner sign-in opens the wizard at the first step not `done` or `skipped`. Other team members see a page saying setup is under way.
3. Each step shows its title, a short text, its help video and an action: a form shown in the wizard, or a button that opens the Settings tab with "Return to setup" (rule 11).
4. "Done" calls `complete_step`, which runs the owning feature's check. A check that passes sets the step `done`; one that fails returns the feature's message and the step stays `open`.
5. "Skip" is offered only on a step marked skippable in 1.4; it sets the step `skipped`. A skipped step stays in the progress list and can be completed later.
6. When every required step is `done`, `complete_step` sets `onboarding_status` to `completed` and `onboarding_completed_at`, pushes `onboarding_completed` to Mgmt, in the platform applications starts f-019 `load_ready_made`, f-022 `first_website_text` and f-015 `load_sample_set`, and opens the finish screen of 1.4.
7. After completion, Settings → Setup shows the steps with their states; an Owner may reopen any step that is not fixed (rule 12).

### 1.3 Going live

1. While `onboarding_status` is `in_progress`, every public page answers with a holding page in the application's language, and every channel, booking and order entry point refuses the public with "This business is getting ready".
2. A signed-in Owner's own tests go through (for example `mb-1-fda`'s test enquiry).
3. On completion every entry point opens at once.

### 1.4 Steps

The order of the table is the order of the wizard. R: required. S: skippable. Empty: the product has no such step.

| Key | Step | Feature | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|---|
| `language` | App language | f-006 | R | R | R | R |
| `business_profile` | Business profile | f-004 | R | R | R | R |
| `tone` | Tone of voice and signature | f-043 | R | | | |
| `services` | Services, "from" prices and qualifying questions | f-043 | R | | | |
| `lead_rules` | Lead rules: qualified, urgent, politely declined | f-048 | R | | | |
| `team` | Team members and their calendars | f-031 | S | | | |
| `channels` | Channel connections | f-018.1, f-044, f-046, f-047 | R | | | |
| `storage` | Storage check | f-008 | R | | | |
| `approval` | Approval policy and the one-to-one pledge | f-049 | R | R | R | R |
| `follow_up` | Follow-up rules | f-021.1 | R | | | |
| `palette` | Brand palette | f-003.3, f-010 | | S | S | S |
| `tax_country` | Tax country and system currency | f-034 | | R | R | R |
| `sells_to` | Who the shop sells to | f-037 | | | | R |
| `legal` | Legal acknowledgement; the Clause Builder is offered, and no policy has to be published | f-026.2 | R | R | R | R |
| `payment_gateway` | Payment gateway | f-003.3, f-032 | | R | R | R |
| `domain` | Email for the client's domain: forwarding or domain mailboxes | f-003.3, f-018.1, f-018.3 | | R | R | R |
| `website_code` | Lead capture line for the client's website | f-020.1 | S | | | |
| `contact_import` | Import existing contacts | f-016 | S | S | S | S |
| `ai_line` | AI key and monthly spending ceiling | f-022.2 | R | | | |

Finish screen: `mb-1-fda` runs a test enquiry through the web form channel end to end and shows the channel status, booking link, first AI draft, the contact created and the follow-up status. The platform applications load the sample business of the client's trade, then open the Dashboard with the sample data banner (f-015 specification 1.2).

### 1.5 Domain step (f-003.3)

1. The Owner chooses the email mode: forwarding (f-018.1) or domain mailboxes (f-018.3). The step saves the choice in f-018's setting.
2. The step lists the records of that mode, each with its state. Forwarding: the sending records (three DKIM CNAME records, MAIL FROM, SPF and DMARC); MX is not touched. Domain mailboxes: the sending records and MX to Amazon SES. In both modes SPF goes on the MAIL FROM domain `mail.{domain}` only, never on the root domain, and DMARC is written only where the domain has no DMARC record; an existing one is kept.
3. For domain mailboxes, if the domain has MX records pointing elsewhere, the Owner must confirm that all of the domain's email moves into the Team Inbox.
4. `request_domain_records` asks Mgmt, through an instance request to Mgmt (f-012), to write the mode's records in the client's Cloudflare DNS (`mb-5-mgmt` f-071).
5. `check_domain_records` looks each record up in public DNS and asks SES for the domain identity's state; the form calls it every 30 seconds while open, and the Owner may leave and come back.
6. The step's check passes when every record is live and SES reports the identity verified. Forwarding: the step then shows the unique inbound address to forward enquiries to (f-018.1). Domain mailboxes: f-018 creates the Owner's personal address and the default sender address.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `register_start` (Mgmt, public) | Visitor | Fields of rule 1, acceptance of Mybizz's terms | — | `country_not_served`, `instance_name_invalid`, `instance_name_taken`, `email_invalid`, `rate_limited` |
| `register_confirm_email` (Mgmt, public) | Visitor with the link | `token` | — | `link_invalid`, `link_expired` |
| `register_check_cloudflare` (Mgmt, public) | Visitor with a confirmed registration | `registration_id` | Ready, or what is missing | `not_confirmed`, `invitation_not_found`, `domain_not_in_account` |
| `get_wizard` | Owner | — | Steps of the product with states, the current step | `not_allowed` |
| `complete_step` | Owner | `key`, the step's values where shown in the wizard | New state | `not_allowed`, `unknown_step`, `check_failed` with the feature's message, `step_fixed` |
| `skip_step` | Owner | `key` | — | `not_allowed`, `not_skippable` |
| `request_domain_records` | Owner | `mode` (`forwarding` / `mailboxes`); confirmation when `mailboxes` and MX points elsewhere | — | `not_allowed`, `invalid_mode`, `confirmation_needed`, `mgmt_unavailable`, `zone_unavailable` |
| `check_domain_records` | Owner | — | Each record's state; SES state | `not_allowed` |

Server-only functions:

| Function | Used by | Does |
|---|---|---|
| `register_step(key, check)` | Each feature named in 1.4 | Adds the feature's check for its step |
| `create_wizard_steps(product, trade, language)` | New client, through the management endpoint (f-012) | 1.2 step 1; writes `business_profile.trade` and `app_language` from the registration |
| `is_live()` | Every public page, channel, booking and order entry point | True when `onboarding_status` is `completed` |
| `registration_cleanup` (Mgmt, scheduled daily) | — | 1.1 step 7 |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `registrations` (Mgmt) | Registration functions; Paddle `subscription.activated` | Registration functions; deleted at provisioning or by cleanup |
| `onboarding_steps` | `get_wizard`, `complete_step` | `create_wizard_steps`, `complete_step`, `skip_step` |
| `business_profile` (f-004): `onboarding_status`, `onboarding_completed_at`, `trade`, `app_language` | `is_live`, sign-in | `create_wizard_steps` (`trade` and `app_language` from the registration), `complete_step` |
| Each step's own tables | That feature's check | That feature's form |

## 4. Integrations

| Provider | Sent and received | On failure |
|---|---|---|
| Cloudflare API (Mgmt) | The pending invitation to Mybizz's Cloudflare user and its acceptance, the account's zones, and leaving the account of an unpaid registration | The page says Mybizz cannot check yet and offers to try again; the failure is in Mgmt's `error_log` |
| Paddle checkout (f-013) | Plan, assisted setup, referral code, registration id | The client stays on the page and may pay again; nothing is provisioned without `subscription.activated` |
| Email through Amazon SES (f-018.2) | The confirmation link | `register_start` shows "Email not sent" and offers to resend |
| Mgmt (f-012) | Domain record requests, completion and fixed confirmations | The step shows "Mybizz could not be reached" and offers to try again; events are retried with the next heartbeat |
| Public DNS and SES | Record states, identity verification | The record stays "waiting" |

## 5. Security

- **Role scope:** the wizard functions are Owner only; the registration functions are public, in Mgmt, and rate limited per address (f-009).
- **Fresh second factor:** none of its own; a step that needs one asks through its feature (for example f-032's entry of the restricted key).
- **Audited:** every `complete_step` and `skip_step`, and every domain record request, in `activity_log` (f-001); in Mgmt, every registration state change.
- **Level 3 controls:** the payment gateway step follows f-032 and f-002.
- **Personal data:** a registration holds the Owner's name and email only until provisioning or 7 days; the confirmation token is stored as a SHA-256 hash.

## 6. Text and languages

The registration page, its emails and the Cloudflare guide videos exist in English, French, German, Spanish and Italian, in the language the visitor chooses. Every wizard text, help video, holding page and finish screen exists in the five languages, in the language chosen in the `language` step. Each step's own texts are its feature's.
