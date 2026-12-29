---
title: "shared-f-003-specification"
doc-id: "mb-edfcb7ed"
updated: "2026-12-28"
type: feature
tags: ["screens", "outside services", "payments", "hosting"]
aliases: ["mb-edfcb7ed"]
---
# shared-f-003 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Registration (f-003.1)

1. The visitor opens the registration page of one product, served by Mgmt at `mybizz.live/register/{product}`; a referral link (f-013) opens it with the referral code filled in. The page first asks `get_registration_page` whether registration is open to this visitor (1.6); when not, it shows the closed page and no form.
2. The visitor enters the fields of rule 1 and accepts Mybizz's Terms of Service, Privacy Policy, Acceptable Use Policy and Data Processing Agreement, each named and linked. `register_start` checks rule 2, writes a `registrations` row with `state` `email_sent`, and emails the confirmation link.
3. The link calls `register_confirm_email`; the row moves to `email_confirmed` and the page shows the Cloudflare guide (rule 4).
4. The client chooses "I have sent the invitation". `register_check_cloudflare` asks Cloudflare's API for the pending invitation to Mybizz's Cloudflare user whose sender (`invited_by`) is the Owner's email, accepts it, keeps the account's id on the row, and looks in that account for the zone of the client's domain where one is needed, with `find_zone` (`mb-5-mgmt` f-071). When all is found, the row moves to `cloudflare_ready`; otherwise the page says what is missing, and a later check looks again in the accepted account.
5. The page calls `register_checkout`, which checks 1.6 once more, and opens Paddle's checkout, in the environment and with the client-side token and price ids that `paddle_checkout_settings()` returns (`mb-5-mgmt` f-076, specification 1.8), with the plan, assisted setup (where the product sells it) and referral code, and the registration id in Paddle's `custom_data` (f-013).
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

### 1.6 Opening registration (f-003.1)

1. `set_registration_state(product, state)`, on Mgmt's Registration screen, sets `registration_state`. It refuses `no_release` for `rehearsal` and `open` while the product has no `completed` release, and refuses `paddle_sandbox` for `open` while `paddle_environment` is `sandbox` (`mb-5-mgmt` f-076, specification 1.8). The screen names the product, its current release and what the new state means, and asks for confirmation. Every change ends the product's private link.
2. `new_rehearsal_link(product)` refuses `not_rehearsal` in any other state. It makes a token of 32 random bytes, stores its SHA-256 hash with an end 24 hours on, in place of any earlier link, and shows `mybizz.live/register/{product}?invite={token}` once.
3. `get_registration_page(product, invite)` answers `open` when the state is `open` and `paddle_environment` is `live`, or when it is `rehearsal` and the link is the current one, unused and not ended; otherwise `closed`. Opening the page does not use the link. An unknown, used and ended link get the same answer as none.
4. `register_start` makes the same check on the server before it reads any other field. In `rehearsal` it marks the link used in the transaction that writes the row, with `rehearsal` true; of two calls at the same moment only one succeeds. A refused registration (rule 2) does not use the link.
5. `register_confirm_email`, `register_check_cloudflare` and `register_checkout` go on only when the state is `open` with `paddle_environment` `live`, or is `rehearsal` and the row's `rehearsal` is true; otherwise `registration_closed`, and the page shows the closed page. The row stays until `registration_cleanup`. A `subscription.activated` for a registration id is always carried out (1.1 step 6), whatever the state.
6. **The closed page** shows the product's name and "Registration is not open yet", with a link to `mybizz.live`. It has no form, takes no email address and does not say whether a rehearsal is running.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_registration_page` (Mgmt, public) | Visitor | Product, the private link's token where there is one | `open` or `closed` | `unknown_product`, `rate_limited` |
| `register_start` (Mgmt, public) | Visitor | Fields of rule 1, acceptance of Mybizz's terms, the private link's token where there is one | — | `registration_closed`, `country_not_served`, `instance_name_invalid`, `instance_name_taken`, `email_invalid`, `rate_limited` |
| `register_confirm_email` (Mgmt, public) | Visitor with the link | `token` | — | `link_invalid`, `link_expired`, `registration_closed` |
| `register_check_cloudflare` (Mgmt, public) | Visitor with a confirmed registration | `registration_id` | Ready, or what is missing | `not_confirmed`, `invitation_not_found`, `domain_not_in_account`, `registration_closed` |
| `register_checkout` (Mgmt, public) | Visitor with a registration at `cloudflare_ready` | `registration_id` | What the checkout needs (f-013) | `not_ready`, `registration_closed` |
| `get_registration_states` (Mgmt) | Mgmt Owner | — | Each product's state, and whether a private link waits, was used or ended | `not_allowed` |
| `set_registration_state` (Mgmt) | Mgmt Owner, fresh second factor | Product, state | — | `not_allowed`, `invalid`, `no_release`, `paddle_sandbox` |
| `new_rehearsal_link` (Mgmt) | Mgmt Owner, fresh second factor | Product | The link, once | `not_allowed`, `not_rehearsal` |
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
| `config` (`mb-5-mgmt` f-070): `registration_state`, `rehearsal_link` | Every registration function | `set_registration_state`, `new_rehearsal_link`, `register_start` (`used_at`) |
| `releases` (`mb-5-mgmt` f-072) | `set_registration_state` | — |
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
- **Opening registration:** the state is checked on the server in every registration function, not only by the page; a missing or unreadable value counts as `closed`. The private link's token is stored only as a hash, compared in constant time, never logged, and the page sends no referrer, so the link does not leak to another site.
- **Fresh second factor:** `set_registration_state` and `new_rehearsal_link`. In the wizard none of its own; a step that needs one asks through its feature (for example f-032's entry of the restricted key).
- **Audited:** every `complete_step` and `skip_step`, and every domain record request, in `activity_log` (f-001); in Mgmt, every step a registration takes, every change of a product's registration state, and every private link made or used, by product and never with the token.
- **Level 3 controls:** the payment gateway step follows f-032 and f-002.
- **Personal data:** a registration holds the Owner's name and email only until provisioning or 7 days; the confirmation token is stored as a SHA-256 hash.

## 6. Text and languages

The registration page, the closed page, the registration emails and the Cloudflare guide videos exist in English, French, German, Spanish and Italian, in the language the visitor chooses. Every wizard text, help video, holding page and finish screen exists in the five languages, in the language chosen in the `language` step. Each step's own texts are its feature's.

## Links

- **Governs:** [[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md) (what the wizard fixes); [[[default:adr-global/adr-onboarding-finality]]](C:/dev/project-library-global/adr-global/adr-onboarding-finality.md) (steps that cannot be reopened); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions, roles and rate limits); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function, the public ones included); [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md) (Cloudflare, Paddle and DNS calls); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (registration and wizard texts in five languages).
- **Uses:** [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) (provisioning after payment); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (the daily registration clean-up); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (calls to the Cloudflare API); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits on the public functions); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample data loaded at completion); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (ready-made items loaded at completion); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the first website text); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (step business profile); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (steps tone and services); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (step lead rules); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (step team calendars); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (step email and channels); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (step webchat channel); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (step WhatsApp channel); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) (step SMS channel); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (step storage); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (step approval policy); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (step follow-up rules); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (step brand palette); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (step tax country and currency); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md) (step who the shop sells to); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (step legal acknowledgement); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (step payment gateway); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (step website lead capture); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (step contact import); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md).
- **Built from:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-003/shared-f-003-schema]]](C:/dev/project-library-global/shared-features/shared-f-003/shared-f-003-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-003/tests]]](C:/dev/project-library-global/shared-features/shared-f-003/tests.md).
- **Topics:** screens; outside services; payments; hosting.
