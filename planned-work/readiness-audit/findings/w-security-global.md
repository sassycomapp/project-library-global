---
title: "w-security-global"
doc-id: "mb-386b186c"
updated: "2026-12-24"
type: record
aliases: ["mb-386b186c"]
---
# Readiness audit: security-global

Counts: high 7, medium 16, low 13.

Path roots: `SG/` = `/mnt/c/dev/project-library-global/security-global/`; `PLG/` = `/mnt/c/dev/project-library-global/`; `SF/` = `PLG/shared-features/`; `MGMT/` = `/mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/`; `PDLF/` = `/mnt/c/pdlf/`.

The file list came from the GBrain index (no file-listing tool was available): 54 files. A file added since the last sync would not appear.

---

## High

### SG/cloud/sec-email-service-trust-boundary.md — AWS keys and SES password placed in the Vault and banned from Anvil Secrets
- Kind: contradiction
- Severity: high
- Evidence:
  - SG line 22: "The AWS access keys and the SES SMTP password are read only from the Vault"; line 30 bans them "in Anvil Secrets"; line 46 "its Vault credentials".
  - SF/shared-f-002/scope.md line 21: platform credentials, AWS keys included, "are held in the instance's settings on the application server, never in the Vault". specification.md lines 18-19: AWS keys are App Server `secret` options read by `get_platform_secret`; the SMTP password is the `smtp-password` option.
  - PLG/adr-global/adr-amazon-ses-email-and-crm.md line 52 agrees.
- Which side is right: f-002 (technical).
- Smallest correction:
  - `The AWS access keys and the SES SMTP password are read only from the Vault, per` → `The AWS access keys and the SES SMTP password are platform credentials in the instance's settings file, never in the Vault; the keys are read only with get_platform_secret() and the password only by Anvil's Email service, per`
  - `AWS keys or the SES SMTP password in code, in Anvil Secrets, in logs or in any document.` → `AWS keys or the SES SMTP password in code, in the Vault or any table, in logs or in any document.`
  - `Amazon SES, its flows and its Vault credentials` → `Amazon SES, its flows and its credentials`

### SG/requirements/sec-requirements-third-party-integration.md and sec-requirements-server-function.md — every credential forced into the Vault
- Kind: contradiction
- Severity: high
- Evidence:
  - third-party line 16: "Its credentials are stored in the Vault ... never in Anvil Secrets"; line 24 names Amazon SES as a working reference that "follows this pattern".
  - server-function line 20: "If it reads a secret, it reads it via `get_vault_secret()`".
  - SF/shared-f-002/specification.md lines 18 and 91: SES, R2, Google and Meta credentials are App Secrets read by `get_platform_secret`.
  - A reviewer would fail SES, R2, calendar sync and WhatsApp, or a builder would move platform credentials into the Vault.
- Which side is right: f-002 (technical).
- Smallest correction:
  - third-party: `1. Its credentials are stored in the Vault, per` → `1. Its credentials are held as f-002 sets out (a client's own key in the Vault; a credential Mybizz creates or supplies as a platform credential in the instance's settings file), per`; and `never in \`payment_config\` or an equivalent plain table, never in Anvil Secrets.` → `never in \`payment_config\` or any other settings table.`
  - server-function: `it reads it via \`get_vault_secret()\`, never hardcoded` → `it reads it via \`get_vault_secret()\` (a client key) or \`get_platform_secret()\` (a platform credential), never hardcoded`

### SG/threat-models/sec-authentication-session.md — says Anvil enforces the 30-minute timeout; the approved code skips the session check
- Kind: wrong
- Severity: high
- Evidence:
  - SG line 44: "Session timeout (30 minutes) is enforced by Anvil's own session mechanism". Lines 19-25: approved `get_my_invoices` has no decorator, raises `PermissionDenied`, searches `app_tables.invoices` by `customer`.
  - SF/shared-f-001/specification.md lines 55-56: the decorator enforces the 30-minute idle limit and `sessions_valid_after`, "on Anvil's hosted service and the App Server", and a refusal raises `not_allowed`.
  - PLG/specifications-global/spec-security.md line 19: every such function carries an RBAC decorator.
  - Code copied from the pattern keeps serving idle and deactivated sessions.
- Which side is right: f-001 (technical).
- Smallest correction:
  - Code lines 19-24 → `@anvil.server.callable` / `@require_role('customer')` / `def get_my_invoices():` / `    user = anvil.users.get_user()` / `    return app_tables.invoice.search(contact_id=user['contact_id'])`
  - Line 27: `Session validity checked server-side, every call, via \`anvil.users.get_user()\`` → `Session validity checked server-side, every call, by f-001's decorator`
  - `Session timeout (30 minutes) is enforced by Anvil's own session mechanism; confirm this has not been overridden or extended anywhere in code.` → `The 30-minute idle limit and \`sessions_valid_after\` are enforced by f-001's decorator (specification 1.5), not by Anvil; confirm every callable carries it.`

### SG/cloud/sec-management-service-authentication.md — wrong status code and "token rotation is manual"
- Kind: contradiction
- Severity: high
- Evidence:
  - SG lines 14 and 30: invalid token gets "HTTP 403", per spec-security-architecture §2. Line 26: "Token rotation is manual in V1, via re-provisioning ... no automated rotation exists".
  - PLG/specifications-global/spec-security-architecture.md line 42: "HTTP 401"; line 50: rotation is f-002 rules 2 and 18.
  - SF/shared-f-012/specification.md line 14: "returns 401". SF/shared-f-002/scope.md line 52 and MGMT/mb-5-mgmt-f-071/specification.md line 73: Mgmt replaces management tokens automatically every year.
  - SG/secrets/sec-secret-rotation-policy.md line 38 repeats "manual rotation in V1".
- Which side is right: f-012, f-002 and f-071 (technical).
- Smallest correction:
  - `rejected at HTTP 403.` → `rejected at HTTP 401.`; `confirm HTTP 403 and no state change` → `confirm HTTP 401 and no state change`
  - Line 26 paragraph → `Mgmt replaces each client's management token automatically once a year (f-002 rule 18; \`mb-5-mgmt\` f-071 specification 1.7).`
  - rotation line 38: `token lifecycle, manual rotation in V1` → `token lifecycle`

### SG/requirements/sec-requirements-pre-merge-master-template.md — requires a test that can only run after the push
- Kind: contradiction
- Severity: high
- Evidence:
  - SG lines 14 and 20: "Before a release is pushed into `master_template` ... The whole test suite passes on the release image".
  - PLG/specifications-global/spec-deployment.md lines 49-52: push (step 5), then build the image (6), then test it (8). PDLF/app-factory/phase-f-ship-and-monitor/f42-build-plan.md lines 28-30 agree: the image is built from App 2.
  - The requirement cannot be met, so Step 42 cannot pass it.
- Which side is right: spec-deployment (technical); its own line 66 already applies this test before Mgmt's Release action.
- Smallest correction:
  - `Before a release is pushed into \`master_template\`, all of the following are explicitly true:` → `Items 1 to 3 are explicitly true before a release is pushed into \`master_template\`; items 4 and 5 are true before Mgmt's Release action moves any client instance:`
  - `Release only after items 1–5 are confirmed, in that order, not released first and verified after.` → `Push only after items 1–3 are confirmed, and run Mgmt's Release action only after items 4 and 5, not released first and verified after.`
  - `Before any release into \`master_template\`, confirm items 1–5 directly` → `Before the push (items 1–3) and before Mgmt's Release action (items 4–5), confirm each item directly`

### SG/cloud/sec-github-repository-access-control.md — bans the agent from writing App 3's table changes
- Kind: contradiction
- Severity: high
- Evidence:
  - SG line 14: "No automated process or AI agent pushes a release into `master_template` or changes `blank_client_template`; only the developer does".
  - PDLF/app-factory/phase-f-ship-and-monitor/f42-build-plan.md line 27 and PLG/specifications-global/spec-deployment.md line 49: "the agent writes the release's table changes into App 3's table definitions", and the developer does Resolve.
- Which side is right: spec-deployment and Step 42; schema editing is Claude's work (technical).
- Smallest correction: `No automated process or AI agent pushes a release into \`master_template\` or changes \`blank_client_template\`; only the developer does, after approving the release.` → `No automated process or AI agent pushes a release into \`master_template\`; only the developer does, after approving the release. The agent writes the release's table changes into \`blank_client_template\`'s table definitions (Step 42), and the developer does the Resolve step in Anvil.`

### SG/cloud/sec-regulatory-compliance-cloud-processors.md — processors that receive client personal data are missing
- Kind: missing
- Severity: high
- Evidence:
  - SG line 27: every processor is in the table, added "before it handles any client data"; line 45: "confirm every outside service the application calls appears".
  - The table (lines 14-22) omits Groq and Amazon Polly (SF/shared-f-012/scope.md line 24: gateway content "Mgmt passes to Groq or Amazon Polly"), Meta/WhatsApp, SMSGate and Easyship (spec-api-specification.md line 18; Vault names in shared-f-002), Google Calendar (shared-f-002/specification.md line 18; shared-f-031 rule 11) and OpenRouter for Mybizz-FDA (mybizz-suite-decisions.md line 16).
  - The Cloudflare row lists R2 and DNS only, but every client's web traffic is proxied through Cloudflare (spec-client-instance-hosting.md line 178).
- Which side is right: the features (technical).
- Smallest correction:
  - `| Amazon Web Services: SES, SNS, S3 |` → `| Amazon Web Services: SES, SNS, S3, Polly |`
  - `| Cloudflare: R2 and DNS |` → `| Cloudflare: R2, DNS and the proxy with web application firewall in front of every client domain |`
  - Add rows: Groq (AI writing and speech-to-text on Mybizz's account, through Mgmt); and, on the client's own account, Meta (WhatsApp messages), SMSGate (SMS), Google (Calendar), Easyship (delivery names and addresses) and OpenRouter (Mybizz-FDA AI writing).

---

## Medium

### SG/requirements/sec-requirements-pre-merge-master-template.md and SG/cloud/sec-github-repository-access-control.md — only "high-risk" releases staged
- Kind: contradiction
- Severity: medium
- Evidence:
  - pre-merge line 19 and github line 18: "High-risk releases use the/a staged rollout".
  - PLG/specifications-global/spec-deployment.md line 75: "Every release is staged"; adr-dependency-update-model.md line 62 agrees.
- Which side is right: every release (technical).
- Smallest correction:
  - pre-merge item 4 → `4. The release goes out by the staged rollout of spec-deployment §3, as every release does.`
  - github: `High-risk releases use a staged rollout — a subset of clients moved to the release image first.` → `Every release is staged: the test client instance, then 10% of clients, then all.`

### SG/requirements/sec-requirements-data-table-creation.md — bans the nightly move of the financial audit log
- Kind: contradiction
- Severity: medium
- Evidence:
  - SG line 22: `financial_audit_log` is append-only: "no server function updates or deletes their rows".
  - SF/shared-f-008/specification.md lines 42 and 52: the nightly task writes rows older than 30 days to the bucket and deletes them from the table.
- Which side is right: f-008 (technical).
- Smallest correction: `no server function updates or deletes their rows.` → `no server function updates or deletes their rows, except f-008's nightly move of \`financial_audit_log\` rows older than 30 days to the client's bucket.`

### SG/cloud/sec-client-provisioning-security.md — says both token copies are encrypted at rest
- Kind: wrong
- Severity: medium
- Evidence:
  - SG line 18: "encrypted at rest in both locations"; line 35 bans storing the token in plaintext "even temporarily".
  - PLG/specifications-global/spec-client-instance-hosting.md line 62: the client's settings file is "readable only by the system administrator account"; no encryption of it (only Mgmt's backup copy, line 82). MGMT/mb-5-mgmt-f-071/specification.md line 29 writes it.
  - A reviewer would fail every provisioning.
- Which side is right: hosting specification (technical).
- Smallest correction:
  - `encrypted at rest in both locations` → `encrypted in Mgmt's Vault and, on the application server, in the settings file readable only by the system administrator account`
  - `storing the freshly generated token in plaintext even temporarily during the provisioning process.` → `storing the freshly generated token in plaintext anywhere but the client's settings file during the provisioning process.`
  - line 45: `confirm each is stored encrypted where required` → `confirm each is stored only where Security Requirement says`

### SG/threat-models/sec-multi-tenant-assumption-leakage.md — a `tenant` grep that correct code fails
- Kind: contradiction
- Severity: medium
- Evidence:
  - SG line 26: any reference to a "tenant" concept; line 34: grep for `tenant`, "confirm zero real matches outside comments".
  - SF/shared-f-018/specification.md lines 15 and 49: each client has an SES tenant, held in the `config` key `ses` and used on every send. Table `client_resources` has `ses_tenant_arn`.
  - PLG/adr-global/adr-dependency-based-not-multi-tenant.md line 17: the rule governs client applications; Mgmt's tables link to `clients`.
- Which side is right: the ADR and f-018 (technical).
- Smallest correction: `Grep the codebase for \`tenant\`, \`tenant_id\`, or similar terms; confirm zero real matches outside comments explicitly explaining why the pattern is prohibited.` → `Grep the client applications for \`tenant\`, \`tenant_id\` or similar terms; confirm the only matches are comments and Amazon SES's per-client sending tenant (f-018).` And line 26 `referencing a "tenant" concept` → `referencing a data "tenant" concept`.

### SG/threat-models (four files) — approved code names tables and columns that do not exist
- Kind: wrong
- Severity: medium
- Evidence:
  - sec-insecure-direct-object-reference.md lines 24-27: `app_tables.invoices.get(id=...)`, `invoice['customer']`, `get_private_r2_object`.
  - sec-broken-access-control-within-instance.md lines 25 and 36: `assigned_staff`.
  - sec-payment-manipulation.md lines 21-22: `bookings.get(id=...)`, `booking['service']['price']`.
  - sec-injection-unsafe-input.md line 19: `bookings.search(customer_name=...)`.
  - Schema: table `invoice` with `invoice_id`, `contact_id`; `bookings` has `booking_id`, `practitioner_id`, `service_id`, `total_price`, no `customer_name`. SF/shared-f-008/specification.md line 87: `r2_service` is the only access to the bucket.
- Which side is right: the schema (technical).
- Smallest correction:
  - IDOR: → `invoice = app_tables.invoice.get(invoice_id=invoice_id)`; `if invoice['contact_id'] != user['contact_id'] and user['role'] not in ('owner', 'manager'):`; `return r2_service.get(invoice['pdf_r2_key'])`; line 37 the same names.
  - Broken access: `assigned_staff=user` → `practitioner_id=user`; `assigned_staff=staff_id` → `practitioner_id=staff_id`.
  - Payment: `app_tables.bookings.get(id=booking_id)` → `app_tables.bookings.get(booking_id=booking_id)`; `booking['service']['price']` → `booking['total_price']`.
  - Injection: `app_tables.bookings.search(customer_name=q.text)` → `app_tables.contacts.search(first_name=user_input)`.

### SG/threat-models/sec-business-logic-race-conditions.md — approved pattern uses an API and a constraint Anvil does not have
- Kind: wrong
- Severity: medium
- Evidence:
  - SG line 21: `with app_tables.bookings.transaction():`; lines 14 and 19: "database-level constraint", "the uniqueness constraint itself prevents the double-booking"; line 22 column `slot`.
  - Anvil's API (anvil-docs/api/anvil.tables, data-tables/transactions) is `tables.Transaction()`; Data Tables have no uniqueness constraints; `bookings` has no `slot`. SF/shared-f-031/scope.md rule 4: the check is repeated inside the transaction.
- Which side is right: Anvil and f-031 (technical).
- Smallest correction:
  - `a database-level constraint or transaction` → `a Data Tables transaction`; line 41 `a transaction or a database-level uniqueness constraint` → `a transaction`
  - Code comment → `# Atomic: the check and the write are in one transaction.`; `with app_tables.bookings.transaction():` → `with tables.Transaction():`; `slot=slot_id` → `practitioner_id=practitioner, start_datetime=start` (lines 22, 24, 30, 34).

### SG/secrets/sec-secret-exposure-response.md — approved pattern calls a function that does not exist
- Kind: wrong
- Severity: medium
- Evidence:
  - SG lines 24 and 34: `anvil.server.log(...)`. No such function in anvil.server; `error_log` is the application's record, and test ST-05 (PLG/test-suite/ts-catalogue.md line 57) bans `print` in server code.
- Which side is right: Anvil and the schema (technical).
- Smallest correction: line 24 → `app_tables.error_log.add_row(function_name='charge', error_type='GatewayError', error_message=e.code, severity='error', timestamp=now, created_at=now)  # error code only, never the secret`; line 34 `anvil.server.log(` → `print(`.

### SG/secrets/sec-secret-exposure-response.md — "rotate immediately" has no way to be done for platform credentials
- Kind: missing
- Severity: medium
- Evidence:
  - SG line 42: an exposed secret "must be rotated immediately".
  - MGMT/mb-5-mgmt-f-071/specification.md line 73 and server functions lines 85-92: platform credentials are replaced only by the daily task when over 364 days old; no function starts it for one client. (`encryption_key` and container keys are never replaced, scope rule 12.)
- Which side is right: the security rule; f-071 lacks the means (technical).
- Smallest correction: MGMT/mb-5-mgmt-f-071/specification.md 1.7, append `The Mgmt Owner, with a fresh second factor, can start the same job for one client at once when a credential is exposed.` and add that function to section 2.

### SG/secrets/sec-secret-rotation-policy.md — platform keys list leaves out Paddle, Groq and Polly
- Kind: missing
- Severity: medium
- Evidence:
  - SG line 30: "Mgmt's Hetzner and Ubicloud API keys ... are replaced every year".
  - MGMT/mb-5-mgmt-f-074/scope.md line 47: "Each Hetzner, Ubicloud, Paddle and Groq API key and the Polly keys are replaced every year".
- Which side is right: f-074 (technical).
- Smallest correction: `Mgmt's Hetzner and Ubicloud API keys (` → `Mgmt's Hetzner, Ubicloud, Paddle and Groq API keys and the Polly keys (`

### SG/testing/sec-testing-regression-prevention.md — demands a regression test for every CLEAR result
- Kind: contradiction
- Severity: medium
- Evidence:
  - SG line 14: "Every real, confirmed security finding (a `triage_findings` row resolved, not `wontfix`'d) gets a permanent, automated test"; line 30 samples resolved rows.
  - mb-sentinel-review SKILL.md Section 2 Step 6: a CLEAR writes a row with `triage_label = 'clear'` and `resolved_at` set.
- Which side is right: Sentinel's procedure (technical).
- Smallest correction: `resolved, not \`wontfix\`'d)` → `resolved, labelled neither \`wontfix\` nor \`clear\`)`; line 30 `resolved \`triage_findings\` rows` → `resolved \`triage_findings\` rows other than \`clear\` and \`wontfix\``.

### SG/secrets/sec-ai-agent-secret-visibility.md and SG/infrastructure/sec-development-environment-credential-hygiene.md — approve an agent reading the ledger password
- Kind: contradiction
- Severity: medium
- Evidence:
  - visibility lines 12 and 20: the agent reading `PGPASSWORD` from `.env` and using it is the approved pattern. hygiene lines 18 and 34 give the same, citing the ledger specification's Connection table.
  - PDLF/pdlf-library/specifications-local/spec-postgres-ledger.md line 23: "Held on the Windows side; an agent never sets, reads or passes one"; line 26: agents use `pdlf-sql.sh`. Sentinel reads both SG files at Step 11.
- Which side is right: the ledger specification (technical).
- Smallest correction:
  - visibility line 20 → `An agent reaches the ledger through \`pdlf-sql.sh\`, and never sets, reads or passes its password.`; line 12 `was read directly from \`.env\` and used in a live PowerShell command` → `must never be read by an agent`; line 36 delete the `PGPASSWORD` bullet's "as the working example".
  - hygiene line 18: `(e.g. the PowerShell bridge reading \`PGPASSWORD\` for a direct database connection)` → `(never an agent for the ledger password, which stays on the Windows side)`; line 34 `confirming \`.env\`-based credential storage as the current, real pattern` → `the ledger password is held on the Windows side`.

### SG/infrastructure/sec-ai-agent-execution-sandbox.md — says sub-agents are denied everywhere; Claude Code, which runs PDLF, uses them
- Kind: contradiction
- Severity: medium
- Evidence:
  - SG line 14: the `task` tool, "the sole real mechanism for sub-agent creation", "is denied globally" by opencode.json and Cupcake.
  - mybizz-config-docs/claude-code/claude-code-explainer.md line 12: Cupcake governs OpenCode only; line 19: "Use helper agents, which are held to exactly the same controls as the main session."
- Which side is right: the Claude Code record (technical).
- Smallest correction: `The \`task\` tool (the sole real mechanism for sub-agent creation) is denied globally, at three independent layers` → `In OpenCode, the \`task\` tool is denied globally, at three independent layers`, and add `Claude Code's helper agents are allowed and are held to the same permission rules and sandbox as the main session.`

### SG/infrastructure/sec-local-filesystem-access-boundary.md — checks OpenCode's boundary only, not the one PDLF runs inside
- Kind: wrong
- Severity: medium
- Evidence:
  - SG line 14: the boundary is OpenCode's `external_directory`, "for every project".
  - claude-code-explainer.md line 10: Claude Code runs PDLF; claude-code-config.md lines 65-67: each project's boundary is `permissions.deny` and `sandbox.filesystem` in its workspace settings.
- Which side is right: the Claude Code record (technical).
- Smallest correction: `Through OpenCode's native permission system, \`external_directory\` scoping is correctly configured and verified, not assumed, for every project.` → `For every project, Claude Code's workspace permission rules and sandbox, and OpenCode's \`external_directory\` scoping, are correctly configured and verified, not assumed.`

### SG/infrastructure/sec-service-lifecycle-management.md — contradicts itself on whether a service manager exists
- Kind: contradiction
- Severity: medium
- Evidence:
  - SG line 10: the governor's API and worker "run as systemd services ... started at boot".
  - SG line 38: "no supervisor or service-manager currently exists for these processes; this is a real, open gap".
  - GBrain fact 2026-09-15-memory-governor-auto-start-verified: two enabled systemd user units with `Restart=on-failure`.
- Which side is right: line 10 (technical).
- Smallest correction: line 38 → `None identified.`; line 26 `or any other manually-managed service` → `or any other service`.

### SG/compliance/sec-cyber-essentials-compliance.md — whole-organisation cloud list is incomplete
- Kind: missing
- Severity: medium
- Evidence:
  - SG line 24: "Every cloud service Mybizz uses: Hetzner ... IASME portal"; line 27: none can be excluded.
  - MGMT/mb-5-mgmt-f-002-a/scope.md line 12: Mybizz's own keys include UptimeRobot, "the Google calendar client and the Meta app", none listed.
- Which side is right: f-002-a (technical).
- Smallest correction: `Paddle, GitHub, Groq,` → `Paddle, GitHub, Groq, UptimeRobot, Google Cloud, Meta,`

### PLG/test-suite/ts-catalogue.md — allows 30 days for a High fix; Cyber Essentials allows 14
- Kind: contradiction
- Severity: medium
- Evidence:
  - ts-catalogue line 67 (ST-13): "past its fix window (Critical 7 days, High 30)".
  - SG/compliance/sec-cyber-essentials-compliance.md lines 35 and 42: every high or critical fix within 14 days, else the assessment fails; adr-dependency-update-model.md line 79 agrees.
- Which side is right: Cyber Essentials (technical).
- Smallest correction: `(Critical 7 days, High 30)` → `(Critical 7 days, High 14)`

---

## Low

### SG/cloud/sec-email-service-trust-boundary.md and SG/requirements/sec-requirements-third-party-integration.md — wrong API section numbers
- Kind: broken-reference
- Severity: low
- Evidence: email lines 10, 17, 47 and third-party line 17 cite spec-api-specification §2.4 for the SES endpoints and §2.5 for handler requirements. spec-api-specification.md lines 47 and 61: §2.3 is SES, §2.4 is the handler requirements; there is no §2.5.
- Which side is right: the API specification.
- Smallest correction: email line 10 `§2.4` → `§2.3`; line 17 `§2.5` → `§2.4`; line 47 `§2.4, §2.5` → `§2.3, §2.4`. third-party line 17 `§2.5` → `§2.4`.

### SG (least-privilege, broken-access-control, privilege-escalation, data-table-creation, bulk-export) — role table cited where there is none
- Kind: broken-reference
- Severity: low
- Evidence: sec-least-privilege.md line 14, sec-broken-access-control-within-instance.md lines 41 and 55, sec-privilege-escalation.md lines 16, 42, 50, sec-requirements-data-table-creation.md lines 18 and 43, sec-data-exfiltration-bulk-export.md line 34 cite "spec-security-architecture §1" for roles or a "role table". That section (lines 17-19) only points to f-001. SF/shared-f-001/scope.md rule 3 defines the roles; it also gives Admin bookings and customers, which broken-access lines 41 and 60 leave out of the exception.
- Which side is right: f-001.
- Smallest correction: in each place `spec-security-architecture §1` → `f-001 scope rule 3`; broken-access line 41 `and Manager (operational management across bookings/customers)` → `, Manager (day-to-day management) and Admin (bookings and customers)`; line 60 `Owner and Manager roles'` → `Owner, Manager and Admin roles'`.

### SG (supply-chain, data-table-creation, ai-agent-introduced, independent-review) — "Sentinel plan" sections that do not exist
- Kind: broken-reference
- Severity: low
- Evidence: sec-dependency-skill-supply-chain.md line 26 (Section 3), sec-requirements-data-table-creation.md line 34 (Section 9), sec-ai-agent-introduced-vulnerabilities.md lines 21 (9) and 31 (5), sec-testing-independent-review.md line 38 (9). No "Sentinel plan" document found; mb-sentinel-review SKILL.md has Sections 0-3, the intensity table is Section 1, the cycle Section 2. Line 38 also lets low-risk security changes skip review, against SC-15 (ts-catalogue.md line 135).
- Which side is right: SKILL.md and SC-15.
- Smallest correction: `the Sentinel plan` / `Section 9` → `\`mb-sentinel-review\` Section 1`; `core loop (Section 5)` → `cycle (Section 2)`; supply-chain `, per the Sentinel plan Section 3` → delete; independent-review line 38 → `None.`

### SG/testing/sec-testing-regression-prevention.md — regression rule cited from files that do not exist
- Kind: broken-reference
- Severity: low
- Evidence: line 14 "`step-15-plan-eng-review.md` Section 9", line 34 "`15-plan-eng-review.md` Section 9"; no file of either name (PDLF's Step 15 files are `b15-*`). The rule is test LG-07 (ts-catalogue.md line 81).
- Which side is right: the test catalogue.
- Smallest correction: line 14 `per \`step-15-plan-eng-review.md\` Section 9's mandatory REGRESSION RULE` → `per test LG-07`; line 34 → `test LG-07 (\`[[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md)\`)`.

### SG/secrets (master key, rotation, exposure) — wrong f-002 section numbers
- Kind: broken-reference
- Severity: low
- Evidence: sec-master-encryption-key-protection.md line 14 and sec-secret-rotation-policy.md line 43 cite specification §1 for "never rotated"; it is scope rule 5. rotation line 39 "§3 — Vault contents": §3 is Data flow. sec-secret-exposure-response.md lines 16 and 52 cite §2 for masking and say error paths are not addressed; masking is §1.8 and specification.md line 96 does address error paths.
- Which side is right: f-002.
- Smallest correction: `specification]]] §1` (never rotated) → `scope]]] rule 5`; rotation line 39 `§3` → `§1.1`; exposure line 52 `§2` → `§1.8 and §2`; line 16 `to cover error paths specifically, which that document does not explicitly address` → `and its section 2 rule to every error path`.

### SG/infrastructure/sec-development-environment-credential-hygiene.md and SG/requirements/sec-requirements-pre-merge-master-template.md — malformed PDLF links
- Kind: broken-reference
- Severity: low
- Evidence: hygiene line 34 and pre-merge line 18: the link is wrapped in backticks and followed by a second `.md` (`...spec-postgres-ledger.md).md`), so it does not work as a link.
- Which side is right: technical.
- Smallest correction: remove the surrounding backticks and the trailing `.md` after the closing bracket.

### SG/requirements/sec-requirements-release-readiness.md — monitoring cited to a table that sets none
- Kind: broken-reference
- Severity: low
- Evidence: line 20: "Monitoring for the release (per the `mb-sentinel-review` step-intensity table, Step 45)"; that table gives only "45 | Medium". sentinel-reference.md names spec-observability as the monitoring standard.
- Which side is right: sentinel-reference.
- Smallest correction: `(per the \`mb-sentinel-review\` step-intensity table, Step 45)` → `(per \`[[[default:specifications-global/spec-observability]]](C:/dev/project-library-global/specifications-global/spec-observability.md)\`)`

### SG/infrastructure/sec-backup-recovery-integrity.md — rebuild drill "in another region", and a ban the audited features break
- Kind: wrong
- Severity: low
- Evidence: line 36: Rebuild proven "in another region (spec-deployment section 10)"; neither spec-deployment §10 nor hosting §10 says another region (a new database service). Line 24 bans any backup Mybizz's keys can delete; client copies are deleted once unlocked (f-008 specification line 41) and Mgmt's own daily copy is unlocked (mb-5-mgmt-f-070 specification line 47).
- Which side is right: the specifications.
- Smallest correction: `in another region` → `into a new database service`; `Keeping backups that the keys Mybizz holds can delete or overwrite.` → `Keeping a client's nightly copies where the keys Mybizz holds can delete or overwrite them while they are retained under lock.`

### SG/cloud/sec-payment-gateway-trust-boundary.md — calls `payment_config` client-accessible
- Kind: wrong
- Severity: low
- Evidence: line 14: "stored client-accessible (`payment_config` table)"; authoritative-schema.md line 12: every table is `client: none`.
- Which side is right: the schema.
- Smallest correction: `Only publishable keys are ever stored client-accessible (\`payment_config\` table)` → `Only the publishable key may reach the browser (held in \`payment_config\`, sent by a server function)`

### SG/cloud/sec-client-provisioning-security.md — runner's function list is partial
- Kind: wrong
- Severity: low
- Evidence: line 20: "only fixed functions (create, release, resize, suspend, resume and remove an instance, update its settings, approve a domain, run a restore drill)". spec-client-instance-hosting.md line 153 also has export settings, set database connection limit, create database, refresh test copy and replace token.
- Which side is right: hosting specification.
- Smallest correction: `run a restore drill)` → `run a restore drill, export settings, set a database connection limit, create a database, refresh a test copy, replace its token)`

### SG/secrets/sec-secret-rotation-policy.md — container keys missing from the exceptions
- Kind: contradiction
- Severity: low
- Evidence: line 16 "Every secret has a defined maximum age"; line 43 excepts only the master key. MGMT/mb-5-mgmt-f-071/scope.md rule 12: "`encryption_key` and container keys are never replaced".
- Which side is right: f-071.
- Smallest correction: `The master encryption key in Anvil Secrets is explicitly never rotated` → `Each instance's two container keys are never replaced (\`mb-5-mgmt\` f-071 rule 12), and the master encryption key in Anvil Secrets is explicitly never rotated`

### SG/infrastructure/sec-dependency-version-currency.md — open task left in the document
- Kind: missing
- Severity: low
- Evidence: line 26: the GBrain gap "should become a genuine, standalone task"; it is not on master-task-list.md, and gbrain-config.md lines 22-23 record a standing decision tied to the next upgrade. Installed 0.59.18.0; an update is available.
- Which side is right: the document's own requirement (line 14: tracked or deferred with a reason).
- Smallest correction: line 26 → `The GBrain upgrade is deferred until the developer decides it, together with the writer and ownership model (\`mybizz-config-docs/gbrain/gbrain-config.md\`).`

### SG/threat-models/sec-business-logic-race-conditions.md — open note in place of sources
- Kind: missing
- Severity: low
- Evidence: line 49: "None yet formally documented ... a newly identified gap, not yet cross-referenced". f-031 scope rule 4 and test IN-05 cover it.
- Which side is right: technical.
- Smallest correction: line 49 → `- \`[[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md)\` rule 4; test IN-05 (\`[[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md)\`)`

---

## Files read in full

| File (under SG/) | Findings |
|---|---|
| cloud/sec-anvil-platform-responsibility-boundary.md | clean |
| cloud/sec-client-provisioning-security.md | 2 |
| cloud/sec-email-service-trust-boundary.md | 2 |
| cloud/sec-github-repository-access-control.md | 2 |
| cloud/sec-management-service-authentication.md | 1 |
| cloud/sec-payment-gateway-trust-boundary.md | 1 |
| cloud/sec-regulatory-compliance-cloud-processors.md | 1 |
| compliance/sec-cyber-essentials-compliance.md | 2 |
| infrastructure/sec-ai-agent-execution-sandbox.md | 1 |
| infrastructure/sec-audit-log-integrity.md | clean |
| infrastructure/sec-backup-recovery-integrity.md | 1 |
| infrastructure/sec-database-access-control.md | clean |
| infrastructure/sec-dependency-skill-supply-chain.md | 1 |
| infrastructure/sec-dependency-version-currency.md | 1 |
| infrastructure/sec-development-environment-credential-hygiene.md | 2 |
| infrastructure/sec-local-filesystem-access-boundary.md | 1 |
| infrastructure/sec-local-network-exposure.md | clean |
| infrastructure/sec-service-lifecycle-management.md | 1 |
| principles/sec-defense-in-depth.md | clean |
| principles/sec-detective-vs-preventive-controls.md | clean |
| principles/sec-explicit-responsibility-assignment.md | clean |
| principles/sec-fail-closed.md | clean |
| principles/sec-least-privilege.md | 1 |
| principles/sec-review-before-trust.md | clean |
| principles/sec-server-side-authority.md | clean |
| principles/sec-simplicity-as-security-property.md | clean |
| principles/sec-verify-dont-trust-claims.md | clean |
| requirements/sec-requirements-architecture-review.md | clean |
| requirements/sec-requirements-data-table-creation.md | 3 |
| requirements/sec-requirements-pre-merge-master-template.md | 3 |
| requirements/sec-requirements-release-readiness.md | 1 |
| requirements/sec-requirements-server-function.md | 1 |
| requirements/sec-requirements-third-party-integration.md | 2 |
| secrets/sec-ai-agent-secret-visibility.md | 1 |
| secrets/sec-master-encryption-key-protection.md | 1 |
| secrets/sec-secret-access-audit.md | clean |
| secrets/sec-secret-exposure-response.md | 3 |
| secrets/sec-secret-rotation-policy.md | 4 |
| testing/sec-testing-adversarial-verification.md | clean |
| testing/sec-testing-coverage-minimum.md | clean |
| testing/sec-testing-independent-review.md | 1 |
| testing/sec-testing-live-verification-standard.md | clean |
| testing/sec-testing-regression-prevention.md | 2 |
| threat-models/sec-ai-agent-introduced-vulnerabilities.md | 1 |
| threat-models/sec-authentication-session.md | 1 |
| threat-models/sec-broken-access-control-within-instance.md | 2 |
| threat-models/sec-business-logic-race-conditions.md | 2 |
| threat-models/sec-data-exfiltration-bulk-export.md | 1 |
| threat-models/sec-denial-of-service-resource-exhaustion.md | clean |
| threat-models/sec-injection-unsafe-input.md | 1 |
| threat-models/sec-insecure-direct-object-reference.md | 1 |
| threat-models/sec-multi-tenant-assumption-leakage.md | 1 |
| threat-models/sec-payment-manipulation.md | 1 |
| threat-models/sec-privilege-escalation.md | 1 |

PDLF use of the library: the step-to-document file names in `mb-sentinel-review` all exist, including those in `secrets/` and `testing/`.
