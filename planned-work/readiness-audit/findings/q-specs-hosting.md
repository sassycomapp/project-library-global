---
title: "q-specs-hosting"
updated: "2026-12-24"
doc-id: "mb-c21a8db9"
type: record
aliases: ["mb-c21a8db9"]
---
# Findings: hosting, activation, deployment, security, compliance and testing specifications

Paths: `spec-*` files are in `/mnt/c/dev/project-library-global/specifications-global/`. Shared features are in `/mnt/c/dev/project-library-global/shared-features/`. Mgmt features are in `/mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/`. Architecture references are `/mnt/c/dev/dev-{slug}/{slug}-project-library/docs-local/{slug}-architecture-reference.md`.

Counts: High 4, Medium 13, Low 9.

## High

### spec-regulatory-compliance-baseline — client data stated to be hosted in London
- Kind: wrong
- Severity: high
- Evidence: `spec-regulatory-compliance-baseline.md:38` "Client data is hosted in London. The United Kingdom holds an adequacy decision from the European Union, so data from clients in the European Union may be held there without further transfer safeguards." Against `spec-client-instance-hosting.md:23-24` and `:98`: `CPX42` servers in Nuremberg (`nbg1`), Ubicloud managed PostgreSQL in Germany; `mb-5-mgmt-f-074/specification.md:25` "orders a `CPX42` in `nbg1`".
- Which side is right, and why: Hosting and Mgmt f-074. Technical. The Baseline states a false legal fact.
- Smallest correction: "Client data is hosted in London. The United Kingdom holds an adequacy decision from the European Union, so data from clients in the European Union may be held there without further transfer safeguards." → "The application servers and the database service that hold client data are in Germany, inside the European Union."

### spec-client-app-and-deploy — section 6 omits scheduled tasks that every product needs
- Kind: missing
- Severity: high
- Evidence: `spec-client-app-and-deploy.md:115` "These tasks serve global features that every project applies, so every App 3 holds them." The table (`:119-121`) lists only the heartbeat, the nightly storage run and the dashboard run. The tasks below are named by shared features and are in neither section 6 nor the architecture references named:

| Task | Schedule (UTC) | Owner | Missing for |
|---|---|---|---|
| `vault_monthly_summary` | 1st of month 06:00 | f-002 spec 1.7 | FDA, Subs, CS, Ecom |
| `vault_age_check` | daily 06:00 | f-002 spec 1.7 | all four |
| `send_help_outbox` | every 15 minutes | f-007 spec 1.1, 2 | all four |
| `clean_rate_limits` | hourly | f-009 spec:16 | all four |
| `update_lifecycle_stages` | hourly | f-016 spec:23, :88 | all four |
| `purge_trash_and_spam` (also removes old email logs) | nightly | f-018 spec:66, :72, :100 | all four |
| `purge_anonymous_chats` | daily | f-044 spec | all four |
| `escalate_items` | hourly | f-049 spec | all four |
| `run_followups` | hourly | f-021 spec:14, :66 | Subs, CS, Ecom (FDA reference:97 has it) |
| `check_sms_device` | every 15 minutes | f-047 spec | Subs, CS, Ecom (FDA reference:96 has it) |

- Which side is right, and why: The features. Technical. An App 3 built from section 6 never runs these tasks.
- Smallest correction: add the ten rows to the section 6 table (after `:121`), and remove the `run_followups` and `check_sms_device` rows from the FDA reference.

### spec-client-app-and-deploy — product scheduled tasks missing from the architecture references that section 6 relies on
- Kind: missing
- Severity: high
- Evidence: `spec-client-app-and-deploy.md:115` "Each project's own tasks are added in its architecture reference." The tasks below are not in the listed product's task table (FDA reference lines 92-99, CS 94-107, Subs 92-105, Ecom 118-129):

| Task | Schedule | Owner | Missing from reference of |
|---|---|---|---|
| `release_expired_holds` | every 5 minutes | f-031 spec:40, :118 | Subs |
| `renew_calendar_watches` | daily | f-031 spec:118 | Subs, CS |
| `expire_quotes` | hourly | f-017 spec 1.3 step 8 | Subs, CS, Ecom |
| `send_review_requests` | hourly | f-024 spec | Subs, CS, Ecom |
| `publish_scheduled_posts` | every 15 minutes | f-030 spec | Subs, CS, Ecom |
| `refresh_stripe_status` | daily | f-032 spec | Subs, CS, Ecom |
| `refresh_tax_display`, `refresh_tax_numbers` | hourly | f-033 spec | Subs, CS, Ecom |
| `remind_disputes` | hourly | f-036 spec | Subs, CS, Ecom |
| `send_subscription_notices` | hourly | f-037 spec:80, :97 | Subs |
| `release_downloads` | hourly | f-041 spec | Subs, CS, Ecom |
| `check_tracking` | daily 05:30 | f-042 spec | Subs, Ecom |
| `remove_expired_work_files` | hourly | mb-3-cs-f-055 spec:26, :54 | CS |
| `advance_price_lists` | every 5 minutes | mb-4-ecom-f-059 spec:19, :43 | Ecom |
| `remove_return_photos` | hourly | mb-4-ecom-f-063 spec:32, :56 | Ecom |
| `advance_discounts` | every 5 minutes | mb-4-ecom-f-064 spec:20, :48 | Ecom |
| `build_feeds` | hourly | mb-4-ecom-f-066 spec:16, :40 | Ecom |
| `send_gift_cards` | every 15 minutes | mb-4-ecom-f-067 spec:16, :47 | Ecom |

- Which side is right, and why: The features. Technical. Holds, renewals, price changes, discounts and gift cards would never run.
- Smallest correction: add the rows above to each named architecture reference's scheduled-task table.

### spec-client-activation-runbook — step order and manual steps contradict the New client job
- Kind: contradiction
- Severity: high
- Evidence: `spec-client-activation-runbook.md:8` "Complete all steps in order." Step 1 (`:49-50`) creates and starts the container before storage (Step 4), email (Step 5) and the management token (Step 6). Step 2 (`:64`) needs SES SMTP credentials "which mb-5-mgmt sets in Step 5". Step 6 (`:101-103`) generates the token by hand and omits `event_push_token`. Step 7 (`:107`) sets state `active` before the Owner exists (Step 9). No step sets the instance's platform settings or creates the wizard steps, which Phase 4 needs. Against `mb-5-mgmt-f-071/specification.md:22-35`: one job in the order server, database, storage, email, secrets, container, dns, start, settings, domain_ready, owner, finish.
- Which side is right, and why: f-071. Technical. The steps cannot be carried out in the runbook's order.
- Smallest correction: replace Steps 1-9 with f-071's order, all run by **New client**: server; database; storage (bucket, lock rules, CORS rule, token); email; secrets (`encryption_key`, two container keys, `mgmt_bearer_token`, `event_push_token`); container (settings file, SMTP settings included); DNS; start and health check; settings (`set_platform_config`, `create_wizard_steps`, platform settings); domain ready (not Mybizz-FDA); Owner account (`create_owner_account`, which sends the welcome email); finish (state `active`). Keep the verify boxes under their steps.

## Medium

### spec-client-activation-runbook — health call has the wrong method and path
- Kind: wrong
- Severity: medium
- Evidence: `:114` "GET [base_url]/management/health". `shared-f-012/specification.md:14`: `@anvil.server.http_endpoint("/management/:action", methods=["POST"])`, served at `/_/api/management/{action}`.
- Which side is right, and why: f-012. Technical.
- Smallest correction: "GET [base_url]/management/health" → "POST [base_url]/_/api/management/health"

### spec-client-activation-runbook — a client phone number Mgmt has no column for
- Kind: wrong
- Severity: medium
- Evidence: `:34` "The client's primary contact email and phone number are recorded in mb-5-mgmt". The table list has `clients.owner_emails` and no phone column in `clients` or `registrations`.
- Which side is right, and why: the schema. Technical.
- Smallest correction: "The client's primary contact email and phone number are recorded in mb-5-mgmt" → "The client's primary contact email is recorded in mb-5-mgmt"

### spec-client-activation-runbook — steps impossible for Mybizz-FDA and for forwarding mail
- Kind: contradiction
- Severity: medium
- Evidence: `:8` "Every new client onboarding. No exceptions." `:36` asks every client to add its domain to Cloudflare DNS; Step 10 (`:146-149`) writes website and domain records; Step 11 (`:151-158`) connects Stripe; `:189` "A test email sent to an address on the client's domain arrives in the instance's inbox". Mybizz-FDA has no payments, website or domain: `mb-5-mgmt-f-071/specification.md:30, :33, :79`. In forwarding mode no domain mail record points at the instance (f-018 spec:29).
- Which side is right, and why: the features. Technical.
- Smallest correction: "added its domain to Cloudflare DNS" → "added its domain to Cloudflare DNS (not Mybizz-FDA)"; "### Step 10 — Domain" → "### Step 10 — Domain (not Mybizz-FDA)"; "### Step 11 — Payment Gateway" → "### Step 11 — Payment Gateway (not Mybizz-FDA)"; "A test email sent to an address on the client's domain arrives in the instance's inbox" → "Domain mailboxes: an email sent to an address on the client's domain arrives in the instance's inbox. Forwarding: an email forwarded to the instance's inbound address arrives".

### spec-client-activation-runbook — welcome terms leave out the annual plan
- Kind: wrong
- Severity: medium
- Evidence: `:202` "the monthly price in the client's currency, before tax, billed by Paddle, month to month, cancel at any time, effective at the end of the paid month". `:32` and `adr-global/adr-tiers-model.md:25-37` give an annual plan and yearly cancellation at the end of the paid year.
- Which side is right, and why: the Tiers Model. Technical. An annual or Enterprise client would receive wrong terms.
- Smallest correction: the quoted text → "the plan's price (monthly or annual) in the client's currency, before tax, billed by Paddle, cancel at any time, effective at the end of the paid period"

### spec-client-instance-hosting — sign-in keys for methods that are switched off
- Kind: contradiction
- Severity: medium
- Evidence: `:74` "`google-*`, `microsoft-*`, `facebook-*` | Mybizz's own sign-in keys, for each sign-in method the application uses". `shared-f-001/specification.md:25`: `use_google`, `use_facebook`, `use_microsoft`, `use_saml` are `false`. The Google and Meta values an instance receives are calendar and WhatsApp platform values (`mb-5-mgmt-f-074/specification.md:41`).
- Which side is right, and why: f-001. Technical.
- Smallest correction: delete the `:74` row.

### spec-deployment — a back-up of every instance before the push
- Kind: contradiction
- Severity: medium
- Evidence: `:48` "**Back up** every client instance to its own R2 bucket" (step 4, before push and build) and `:129` "Before a release (Step 42) | Every client instance copies its data to its own R2 bucket". `mb-5-mgmt-f-072/specification.md:29` calls `pre_release_backup` as each instance is moved; no action backs up all clients at Step 42.
- Which side is right, and why: f-072. Technical.
- Smallest correction: delete step 4 at `:48` and renumber; in `:54` "Mgmt's Release action (Step 44)" → "Mgmt's Release action (Step 44), which backs up each instance as it moves it"; `:129` "Before a release (Step 42) | Every client instance copies its data to its own R2 bucket" → "Before an instance is moved to a release | Mgmt calls the instance's `pre_release_backup`".

### spec-deployment — instance settings said to be in Mgmt's Vault
- Kind: wrong
- Severity: medium
- Evidence: `:178` "Release images in GitHub's registry; settings and keys in Mgmt's Vault". `spec-client-instance-hosting.md:82` and `mb-5-mgmt-f-071/specification.md:29`: an encrypted copy of each settings file in Mgmt's database, its private key in the developer's password manager.
- Which side is right, and why: hosting and f-071. Technical. This is a recovery instruction.
- Smallest correction: "settings and keys in Mgmt's Vault" → "encrypted settings copies in Mgmt's database, the private key in the developer's password manager"

### spec-five-app-architecture-model — staged rollout stated as optional
- Kind: contradiction
- Severity: medium
- Evidence: `:49` "For high-risk releases, a staged rollout moves a subset of clients first". `spec-deployment.md:75` "Every release is staged"; `mb-5-mgmt-f-072/specification.md:37-39`.
- Which side is right, and why: Deployment and f-072. Technical.
- Smallest correction: "For high-risk releases, a staged rollout moves a subset of clients first, with the remainder following once stability is confirmed" → "Every release is staged: the test client instance, then 10% of client instances, then all the others"

### spec-security-architecture — management tokens said to be in the client registry
- Kind: contradiction
- Severity: medium
- Evidence: `:39-40` "management tokens stored encrypted in mb-5-mgmt's client registry." Its own `:32` says "Mgmt's Vault"; `mb-5-mgmt-f-070/specification.md:80` "The registry holds no credential"; `mb-5-mgmt-f-071/specification.md:28`.
- Which side is right, and why: the Mgmt features. Technical.
- Smallest correction: "management tokens stored encrypted in mb-5-mgmt's client registry." → "management tokens stored encrypted in Mgmt's Vault; the client registry holds none."

### spec-security-architecture — wrong status for a bad token
- Kind: contradiction
- Severity: medium
- Evidence: `:42` "invalid tokens receive HTTP 403". `shared-f-012/specification.md:14`: a missing or wrong token returns 401. (Test `IN-12` in the test-suite catalogue also says 403.)
- Which side is right, and why: f-012. Technical.
- Smallest correction: "HTTP 403" → "HTTP 401"

### spec-security-architecture — all keys said to be only in the Vault
- Kind: contradiction
- Severity: medium
- Evidence: `:81` "credentials and keys only in the Vault". `mybizz-suite-decisions.md:273` (decision 25) and `shared-f-002/scope.md:21` (rule 2): platform credentials are held in the instance's settings file, never in the Vault.
- Which side is right, and why: decision 25 and f-002. Technical.
- Smallest correction: "credentials and keys only in the Vault" → "the client's credentials and keys only in the Vault, platform credentials only in the instance's settings file (f-002 rule 2)"

### spec-security-architecture — GDPR stated as conditional
- Kind: contradiction
- Severity: medium
- Evidence: `:60-61` "**GDPR applies conditionally** — if an app serves EU customers". `spec-regulatory-compliance-baseline.md:21-23` "UK GDPR — Mandatory, Every App".
- Which side is right, and why: the Baseline, which this document itself cites as the standard. Technical.
- Smallest correction: "**GDPR applies conditionally** — if an app serves EU customers (determined by actual client base, not fixed at build time)." → "**UK GDPR applies to every app**; the client's own privacy law, the EU GDPR included, applies as the Baseline sets out."

### spec-regulatory-compliance-baseline — completed-task deletion that no feature performs
- Kind: missing
- Severity: medium
- Evidence: `:64` "Completed tasks | Auto-deleted after 90 days". `shared-f-021/scope.md` rules 6-9 and `specification.md` (tasks `run_followups`, `send_task_reminders`, `run_automations`) have no deletion; `shared-f-008/specification.md` section 1.2 has no task move or deletion.
- Which side is right, and why: the Baseline (a stated retention default); the step is missing on the feature side. Technical.
- Smallest correction: in `shared-f-008/specification.md` section 1.2 step 5, "data requests closed for 2 years are deleted," → "data requests closed for 2 years and tasks completed 90 days ago are deleted,"

## Low

### spec-client-activation-runbook — "Activation checklist filed in mb-5-mgmt"
- Kind: wrong
- Severity: low
- Evidence: `:208` "Activation checklist filed in mb-5-mgmt". No Mgmt table or function holds a checklist; the job and its steps are the record (f-071 `get_jobs`).
- Which side is right, and why: Mgmt features. Technical.
- Smallest correction: delete line `:208`.

### spec-client-instance-hosting — New client waits for a new server
- Kind: contradiction
- Severity: low
- Evidence: `:174` "when the project's last server has 2 places left, Mgmt runs **Add server** first." `mb-5-mgmt-f-074/specification.md:24`: it starts `add_server` at once "and waits for it only when no server has room".
- Which side is right, and why: f-074. Technical.
- Smallest correction: "Mgmt runs **Add server** first." → "Mgmt starts **Add server**, and waits for it only when no server has room."

### spec-client-instance-hosting — cost of 10 clients breaks the two-free-places rule
- Kind: wrong
- Severity: low
- Evidence: `:235` "10 | 1 | £69.96 | £116.22 | £186.18". With the test client (`:231`), one 12-place server has 1 place free, against `:202` "at least 2 free places" and `mb-5-mgmt-f-074/specification.md:24`.
- Which side is right, and why: the rule. Technical.
- Smallest correction: "| 10 | 1 | £69.96 | £116.22 | £186.18 |" → "| 10 | 2 | £139.92 | £116.22 | £256.14 |"

### spec-client-app-and-deploy — heartbeat said to carry AI and voice spend
- Kind: contradiction
- Severity: low
- Evidence: `:119` "database size, AI and voice spend, health". `spec-client-instance-hosting.md:89` "Mybizz's AI gateway counts the AI and voice spend itself"; the heartbeat fields in `shared-f-012/specification.md:50-61` have no spend.
- Which side is right, and why: f-012 and hosting. Technical.
- Smallest correction: "database size, AI and voice spend, health" → "database size, usage figures, health"

### spec-deployment — Rebuild started before the new service exists
- Kind: contradiction
- Severity: low
- Evidence: `:206-207` "1. The developer starts **Rebuild** in Mgmt. 2. The developer creates a new Ubicloud service". `mb-5-mgmt-f-074/specification.md:35`: Rebuild runs "after the developer has created the new service and entered its address and provisioning role in Mgmt's Vault".
- Which side is right, and why: f-074. Technical.
- Smallest correction: swap steps 1 and 2.

### spec-observability — example uses tables that do not exist
- Kind: wrong
- Severity: low
- Evidence: `:67-69` "Daily revenue is not queried from `appointments` joined with `payments` on every dashboard load. A daily task computes `daily_revenue` and writes one row to `daily_metrics`." The schema has no `appointments`, `daily_metrics` or `daily_revenue`; it has `daily_summary.total_revenue`, written by f-005's hourly run.
- Which side is right, and why: the schema. Technical.
- Smallest correction: the quoted text and the sentence after it → "Daily revenue is not queried from `payments` on every dashboard load. The hourly dashboard run writes the day's `total_revenue` to `daily_summary`, and the dashboard reads that row."

### spec-security-architecture — folder that does not exist
- Kind: broken-reference
- Severity: low
- Evidence: `:48-49` "Client Activation Runbook ... in `specifications/`". The folder is `specifications-global/`.
- Which side is right, and why: the file system. Technical.
- Smallest correction: delete " in `specifications/`".

### spec-security-architecture — whose Stripe account takes payments
- Kind: wrong
- Severity: low
- Evidence: `:58-59` "**PCI DSS applies** — Mybizz processes payments via Stripe". `spec-client-activation-runbook.md:153`: the Owner connects the client's own Stripe account and Mybizz never handles the keys; Mybizz-FDA takes no payments; Mybizz bills through Paddle.
- Which side is right, and why: the runbook and Client Billing. Technical.
- Smallest correction: "Mybizz processes payments via Stripe, placing it in SAQ A scope per the Mybizz-wide standard." → "an app that takes card payments through the client's own Stripe account is in SAQ A scope; Mybizz-FDA takes none."

### spec-regulatory-compliance-baseline — offboarding log has no user for an automatic exit
- Kind: wrong
- Severity: low
- Evidence: `:91` "Offboarding is logged with timestamp, the identity of the Mybizz user who did it". `mb-5-mgmt-f-071/specification.md:47`: `start_exit` is called by f-076 with cause `cancelled` or `unpaid`, with no user; only withdrawal (`:62`) has one.
- Which side is right, and why: f-071. Technical.
- Smallest correction: "the identity of the Mybizz user who did it" → "its cause or the Mybizz user who did it"

## Documents read in full

- spec-client-instance-hosting.md: 3 findings
- spec-client-activation-runbook.md: 6 findings
- spec-client-app-and-deploy.md: 3 findings
- spec-deployment.md: 3 findings
- spec-five-app-architecture-model.md: 1 finding
- spec-observability.md: 1 finding
- spec-security.md: clean
- spec-security-architecture.md: 6 findings
- spec-regulatory-compliance-baseline.md: 3 findings
- spec-testing-methodology-standards.md: clean
