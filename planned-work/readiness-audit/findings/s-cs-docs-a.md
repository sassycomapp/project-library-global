---
title: "s-cs-docs-a"
updated: "2026-12-28"
doc-id: "mb-3be2eefa"
type: record
aliases: ["mb-3be2eefa"]
---

# Sanity audit: Mybizz-CS docs-local

Short paths: REF = `mb-3-cs-architecture-reference.md`, CON = `mb-3-cs-concept.md`, EXP = `mb-3-cs-architecture-explainer.md`, GLO = `GLOSSARY.md` (all in `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/`). SF = `/mnt/c/dev/project-library-global/shared-features/`. PF = `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/features/`. REG = `/mnt/c/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md`.

Counts: high 4, medium 11, low 7.

---

## HIGH

### mb-3-cs-architecture-reference.md — §12 omits 15 features the product uses
- Kind: missing
- Severity: high
- Evidence: REF:10 "Agents build from this document." REF:290 "Each feature below states its packages, data, rules and links." §12 (REF:292-435) has no entry for f-019, f-033, f-036, f-037, f-038, f-039, f-040, f-041, f-043, f-044, f-045, f-046, f-047, f-048, f-049. REG:70, 188, 191-192, 198-201, 216-222 give each ✔ to mb-3-cs. REF §7 (REF:164-181) has no `products/`, `inventory/` or `storefront/` package, which `spec-ui-standards.md` section 4 rule 10 (lines 51, 69-71) names for catalogue and stock forms.
- Which side is right, and why. The register. Technical.
- Smallest correction: REF:435 `- Packages: `settings/`, `server_settings/`.` under "### f-013 Plan, billing and referrals" (REF:433-435): after that block add, one entry each, in this form:
  `### f-019 Marketing email: sequences and broadcasts` / `- Designed in [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md). Packages: `crm/`, `server_marketing/`.`
  and the same "Designed in" line for: f-033 Tax by Stripe Tax Basic; f-036 Stripe disputes; f-037 Consumer protection rule sets; f-038 Catalogue of physical and digital products; f-039 Stock; f-040 Orders and counter sales; f-041 Collection and digital downloads; f-043 Knowledge, FAQs and saved replies; f-044 Webchat channel; f-045 Voice in webchat; f-046 WhatsApp channel; f-047 SMS channel; f-048 Enquiry handling: every channel in one place, replies drafted; f-049 Approval modes and action queue.
  REF:172 old `  sales/          accounts/` → new `  sales/          accounts/       products/       inventory/` / `  storefront/`

### mb-3-cs-architecture-reference.md — AdminLayout navigation has no way to reach screens the used features define
- Kind: missing
- Severity: high
- Evidence: REF:217-251 (only "Orders (always)" at REF:222 for the selling side). Feature specs open: `SF/shared-f-038/specification.md:14,24,25` "Products → New", "Products → Categories", "Products → Collections"; `SF/shared-f-039/specification.md:16` "Products → Stock"; `SF/shared-f-040/specification.md:32,53` "Sales → New order", "Sales → Orders"; `SF/shared-f-041/specification.md:15` "Sales → Collections"; `PF/mb-3-cs-f-055/specification.md:21` "Sales → Work orders (team members)"; `SF/shared-f-036/specification.md:21` "Finance & Reports → Disputes"; `SF/shared-f-043/specification.md:26,32,39` "Knowledge → Preview / FAQs / Saved replies"; `SF/shared-f-020/specification.md:29` "Marketing → Capture forms".
- Which side is right, and why. The feature specs: these screens exist and the layout must open them. Technical.
- Smallest correction:
  `  Orders                           (always)` → `  Orders                           (always)` / `  New order                        (always)` / `  Work orders                      (always)` / `  Collections                      (always)` / `  Products                         (always)`
  `  Segments                         (marketing_enabled)` → `  Segments                         (marketing_enabled)` / `  Capture forms                    (always)` / `  Knowledge                        (always)`
  `  Payments                         (always)` → `  Payments                         (always)` / `  Disputes                         (Owner / Manager)`

### mb-3-cs-concept.md — assisted setup promises that Mybizz configures the client's instance for them
- Kind: contradiction
- Severity: high
- Evidence: CON:528 "| Assisted setup | Mybizz configures the client's instance on their behalf | One month's subscription (one-time) |"; CON:468 "A client who wants Mybizz to do the setup pays **one month's subscription, once,** for assisted setup: £119."; EXP:124 "a paid done-for-you setup is available (f-003)". `SF/shared-f-003/scope.md:39` "Assisted setup is Mybizz taking the Owner through the wizard on a call. The Owner operates the instance throughout; Mybizz never signs in to it (f-001)." `adr-global/adr-tiers-model.md:51` "Mybizz sets up the instance with the client."
- Which side is right, and why. f-003 and the ADR; Mybizz has no sign-in to a client instance. Technical. (The same loose wording is at `specifications-global/GLOSSARY.md:283` "Mybizz sets a client's business up for it".)
- Smallest correction:
  CON:528 `Mybizz configures the client's instance on their behalf` → `Mybizz takes the Owner through the onboarding wizard on a call; the Owner operates the instance throughout`
  CON:468 `A client who wants Mybizz to do the setup pays` → `A client who wants Mybizz to take the Owner through the setup on a call pays`
  EXP:124 `a paid done-for-you setup is available (f-003)` → `a paid assisted setup, in which Mybizz takes the Owner through the wizard on a call, is available (f-003)`

### mb-3-cs-concept.md — costs outside the monthly price omit WhatsApp and SMS
- Kind: missing
- Severity: high
- Evidence: CON:26 "The costs a client pays outside the monthly price are listed in section 9.5."; CON:474-477 lists only Stripe, Domain name and Cloudflare R2 as "Paid by the client". `SF/shared-f-046/scope.md:21` "The client holds its own WhatsApp Business account and pays Meta directly for messages." `SF/shared-f-047/scope.md:10` "sent from the client's own Android phone, so the client pays only its phone plan." REG:219-220 give both to mb-3-cs.
- Which side is right, and why. The feature scopes; the list is what a client is promised. Technical.
- Smallest correction: after the CON:477 bullet beginning `- **Cloudflare R2:**` add:
  `- **WhatsApp (f-046):** the client holds its own WhatsApp Business account and pays Meta directly for messages.`
  `- **SMS (f-047):** texts go from the client's own Android phone and number, on the client's own phone plan.`

---

## MEDIUM

### mb-3-cs-architecture-reference.md — customer portal lacks My Orders and the EU withdrawal section
- Kind: missing
- Severity: medium
- Evidence: REF:256-262 (no My Orders, no Withdraw); REF:391 "Mybizz-CS's own sections: My Bookings (...) and My Packages (f-056: balance and expiry)."; CON:372 "My Dashboard, My Bookings, My Packages, My Quotes, My Invoices, My Reviews, Account"; EXP:106 "their own bookings, packages, quotes, invoices, reviews and account". `SF/shared-f-040/specification.md:55` "f-040 registers My Orders with f-025 `register_portal_section("orders", …)`"; `PF/mb-3-cs-f-055/specification.md:25` "Within the customer's My Orders"; `SF/shared-f-037/specification.md:86` portal section `withdraw` for clients with EU consumers; `SF/shared-f-025/specification.md:23` "Product features add theirs between My Dashboard and My Invoices, as each product's architecture reference lists."
- Which side is right, and why. The feature specs. Technical.
- Smallest correction:
  REF:258 `My Packages                        (always)` → `My Packages                        (always)` / `My Orders                          (always)` / `Withdraw                           (clients with EU consumers)`
  REF:391 `and My Packages (f-056: balance and expiry).` → `My Packages (f-056: balance and expiry), My Orders (f-040: orders, delivered work and downloads) and, for clients with EU consumers, Withdraw (f-037).`
  CON:372 `My Packages, ` → `My Packages, My Orders, `
  EXP:106 `their own bookings, packages, quotes,` → `their own bookings, packages, orders, quotes,`

### mb-3-cs-architecture-reference.md — Vault shown as its own sidebar item; it is a Settings tab
- Kind: contradiction
- Severity: medium
- Evidence: REF:248-249 "Settings ... (Owner / Manager only)" / "Vault ... (Owner only)"; EXP:106 "then Settings, the Vault and Help". `SF/shared-f-004/specification.md:50` "| `vault` | Vault | f-002 | Owner |" (a Settings tab); `SF/shared-f-002/specification.md:26` "The Owner chooses Vault in Settings."
- Which side is right, and why. The feature specs. Technical.
- Smallest correction: REF:249 delete the line `Vault                              (Owner only)`. EXP:106 `then Settings, the Vault and Help` → `then Settings (which holds the Vault) and Help`

### mb-3-cs-architecture-reference.md — usage reporting is described the wrong way round
- Kind: wrong
- Severity: medium
- Evidence: REF:134 "each client instance reports its memory use, storage, email volume, heavy-job activity, last team-member sign-in and last booking date to Mgmt through the management endpoints, on a schedule." `SF/shared-f-012/scope.md:19` "Mgmt calls the instance only at `/_/api/management/{action}`"; `scope.md:25` "Every 15 minutes the instance sends its health; once per local day the heartbeat also carries the usage figures"; `specifications-global/spec-client-instance-hosting.md:41` "The provisioning runner reports each container's memory use to Mgmt."
- Which side is right, and why. f-012 and the hosting spec. Technical.
- Smallest correction: `each client instance reports its memory use, storage, email volume, heavy-job activity, last team-member sign-in and last booking date to Mgmt through the management endpoints, on a schedule.` → `each client instance sends its storage, email volume, heavy-job activity, last team-member sign-in and last booking date to Mgmt in the heartbeat, once per local day (f-012); the provisioning runner reports each container's memory use.`

### mb-3-cs-architecture-explainer.md — restore drill said to run on the test client app
- Kind: wrong
- Severity: medium
- Evidence: EXP:80 "once a month a backup is restored on the test client app to prove it works." `SF/shared-f-008/scope.md:27` "a monthly restore drill loads one client's copy into a scratch instance on its own server"; `spec-client-instance-hosting.md:201` same. REF:62 "The test client instance is a client instance of its own, holding test data only."
- Which side is right, and why. f-008; a client's data never goes into the test client. Technical.
- Smallest correction: `once a month a backup is restored on the test client app to prove it works.` → `once a month a client's latest backup is restored into a temporary scratch copy on that client's own server, which is then removed, to prove it works.`

### mb-3-cs-architecture-reference.md — client recorded and reference issued before payment
- Kind: contradiction
- Severity: medium
- Evidence: REF:142 "1. The client registers. Mgmt creates the client record and the client reference number."; EXP:52 "Mgmt records the client and issues the client reference number."; CON:527 "Registration creates the client's reference number and records the client in the Mybizz management app." `SF/shared-f-003/scope.md:26` "Mgmt issues the client reference number (`mb-5-mgmt` f-070) and runs New client (`mb-5-mgmt` f-071) only after the first payment."
- Which side is right, and why. f-003. Technical.
- Smallest correction:
  REF:142 `1. The client registers. Mgmt creates the client record and the client reference number. As part of registration,` → `1. The client registers, then pays in Paddle's checkout (f-013); only after the first payment does Mgmt create the client record and the client reference number. As part of registration,`
  EXP:52 `Mgmt records the client and issues the client reference number.` → `The client then pays, and only after the first payment does Mgmt record the client and issue the client reference number.`
  CON:527 `Registration creates the client's reference number and records the client in the Mybizz management app.` → `After the first payment Mybizz issues the client reference number and records the client in the Mybizz management app.`

### mb-3-cs-concept.md — the assist list is wrong
- Kind: wrong
- Severity: medium
- Evidence: CON:386 "Ten assists: bio/profile writer, service description generator, FAQ generator, proposal generator, blog post drafts, email response suggestions, invoice message generator, terms and conditions plain-language explainer, client sentiment summary, booking and availability insights". REG:86-96 and 108 give mb-3-cs f-022.8 to .18 and .30: quote generator (not proposal), customer sentiment summary, booking insights, availability insights, product description generator.
- Which side is right, and why. The register; "client" means the subscribing business, so "client sentiment" is wrong too. Technical.
- Smallest correction: `- Ten assists: bio/profile writer, service description generator, FAQ generator, proposal generator, blog post drafts, email response suggestions, invoice message generator, terms and conditions plain-language explainer, client sentiment summary, booking and availability insights` → `- Twelve assists: bio/profile writer, service description generator, FAQ generator, quote generator, blog post drafts, email response suggestions, invoice message generator, terms and conditions plain-language explainer, customer sentiment summary, booking insights, availability insights, product description generator`

### mb-3-cs-concept.md — when the insights use the client's own data
- Kind: wrong
- Severity: medium
- Evidence: CON:389 "Client sentiment summary and booking insights work from the client's first day on sample data, and on the client's real data once the sample data is cleared". `SF/shared-f-022/scope.md:62` "works on the sample data from the first day and on the client's own data once it has three months of it; on thinner data it says what is missing instead of guessing."
- Which side is right, and why. f-022; CON promises results on real data as soon as the sample is cleared. Technical.
- Smallest correction: `- Client sentiment summary and booking insights work from the client's first day on sample data, and on the client's real data once the sample data is cleared` → `- Customer sentiment summary, booking insights and availability insights work from the client's first day on sample data, and on the client's own data once it has three months of it; on thinner data they say what is missing`

### mb-3-cs-architecture-reference.md — time entries: columns and who records them are wrong
- Kind: wrong
- Severity: medium
- Evidence: REF:348 "contact, practitioner, service, optional booking, start, end, calculated duration, hourly rate, calculated total, description, billable flag, invoiced flag." Schema `time_entries` has `user_id` (no practitioner column), `billed_minutes`, `invoice_id`, `invoice_item_id`, and no invoiced flag. `PF/mb-3-cs-f-057/specification.md:25` "An entry is invoiced while its `invoice_id` names an invoice whose status is not `cancelled`." `PF/mb-3-cs-f-057/scope.md:10` "Records the time team members work"; also REF:349, 351, CON:250, 252, EXP:150, GLO:99 say practitioner(s).
- Which side is right, and why. Schema and f-057. A builder would add a flag, and would limit time tracking to practitioners. Technical.
- Smallest correction:
  REF:348 `contact, practitioner, service, optional booking, start, end, calculated duration, hourly rate, calculated total, description, billable flag, invoiced flag.` → `team member (`user_id`), contact, service, optional booking, start, end, calculated duration, billed duration, hourly rate, calculated total, description, billable flag, and the invoice and invoice line that hold it (an entry is invoiced while its invoice is not cancelled).`
  REF:349 `Practitioners log entries` → `Team members log entries`; REF:351 `per practitioner` → `per team member`; CON:250 `Practitioners log time` → `Team members log time`; CON:252 `per practitioner` → `per team member`; EXP:150 `Practitioners record time` → `Team members record time` and `by practitioner, customer and service` → `by team member, customer and service`; GLO:99 `by a practitioner` → `by a team member`

### mb-3-cs-architecture-explainer.md — 15 features are not explained, although CON says each one is
- Kind: missing
- Severity: medium
- Evidence: CON:16 the explainer "explains how each feature is built"; CON:182 "Each feature carries the same number in the architecture explainer and the architecture reference." EXP §10 (EXP:116-206) has no f-019, f-033, f-036, f-037, f-038 to f-041, f-043 to f-049.
- Which side is right, and why. CON and REG. Technical.
- Smallest correction: before EXP:178 `### Help, AI and voice` add:
  `**f-019 Marketing email: sequences and broadcasts.** Timed email series and one-off mailings to chosen contacts, sent through f-018.`
  `**f-033, f-036 and f-037 Tax, disputes and consumer rules.** Stripe Tax works out the tax; a card dispute is answered from the app with its evidence gathered; each sale carries the customer's cancellation rights.`
  `**f-038 to f-041 Products and counter sales.** A catalogue, stock, orders online and at the counter, collection and downloads.`
  `**f-043 to f-049 Front desk.** Approved FAQs and saved replies, webchat with voice, WhatsApp and SMS, every enquiry in one place with a drafted reply, and approval before sending.`

### mb-3-cs-architecture-reference.md — package sessions returned only for cancellations "within the allowed window"
- Kind: contradiction
- Severity: medium
- Evidence: REF:344 "cancellations within the allowed window return the session."; GLO:29 "returned when the booking is cancelled inside the cancellation window." `PF/mb-3-cs-f-056/specification.md:26` "so a cancellation by the customer or the business returns the session (f-031 1.6 step 3), and a `no_show` or `completed` booking keeps it used."; `scope.md:23` "a cancelled booking returns its session."
- Which side is right, and why. f-056; the business can cancel at any time and the session must return. Technical.
- Smallest correction:
  REF:344 `cancellations within the allowed window return the session.` → `a cancellation by the customer or the business returns the session, and a no-show keeps it used.`
  GLO:29 `returned when the booking is cancelled inside the cancellation window.` → `returned when the booking is cancelled.`

### mb-3-cs-architecture-reference.md — "practitioner" written where "provider" is meant (AI text)
- Kind: wrong
- Severity: medium
- Evidence: REF:452 "| AI text | Groq (practitioner configurable in Mgmt) | Called through Mgmt |". `specifications-global/GLOSSARY.md:31` Practitioner = "A team member of a client's business who delivers a service"; line 35 Provider = "An outside service".
- Which side is right, and why. The common glossary (past search-and-replace). Technical.
- Smallest correction: `Groq (practitioner configurable in Mgmt)` → `Groq (provider configurable in Mgmt)`

---

## LOW

### mb-3-cs-architecture-reference.md — wrong owner for the `/services` routes
- Kind: broken-reference
- Severity: low
- Evidence: REF:310 "`/services` and `/services/:slug` (f-031)". `PF/mb-3-cs-f-054/specification.md:24` "f-054 registers `/services` and `/services/{slug}`".
- Which side is right, and why. f-054. Technical.
- Smallest correction: `` `/services` and `/services/:slug` (f-031) `` → `` `/services` and `/services/:slug` (f-054) ``

### mb-3-cs-architecture-reference.md — scheduled task `send_subscription_notices` missing
- Kind: missing
- Severity: low
- Evidence: REF:96-119 has no such row. `SF/shared-f-037/specification.md:80` "`send_subscription_notices` runs hourly in UTC"; line 97 lists it as the feature's task; REG:192 gives f-037 to mb-3-cs. (Mybizz-CS sells no subscriptions, so it sends nothing.)
- Which side is right, and why. The task list must hold every task the used features define. Technical.
- Smallest correction: `| Disputes: `remind_disputes` | Hourly | f-036 |` → the same row followed by `| Consumer notices: `send_subscription_notices` | Hourly | f-037 |`

### mb-3-cs-architecture-reference.md — task rows do not name the App 2 task they call
- Kind: missing
- Severity: low
- Evidence: REF:98-102 and 105-107 give no function name. `specifications-global/spec-client-app-and-deploy.md:105` "scheduled tasks, each with its schedule and the App 2 background task it calls". Names from the specs: f-014 `demo_reset`, f-032 `mark_overdue_invoices`, f-034 `fetch_exchange_rates`, `refresh_storefront_prices`, f-031 `send_booking_reminders`, `release_expired_holds`, f-056 `expire_packages`, f-019 `send_due_campaigns`, f-021 `run_automations`, `send_task_reminders`; REF:104 also needs f-057 `flag_long_timers`.
- Which side is right, and why. The deploy spec. Technical.
- Smallest correction:
  `| Demo reset: as` → `| Demo reset: `demo_reset`, as`
  `| Overdue invoices: marks` → `| Overdue invoices: `mark_overdue_invoices` marks`
  `| Exchange rates fetched when published;` → `| `fetch_exchange_rates` and `refresh_storefront_prices`: exchange rates fetched when published;`
  `| Booking reminders: email` → `| Booking reminders: `send_booking_reminders` emails`
  `| Payment-pending bookings: releases` → `| Payment-pending bookings: `release_expired_holds` releases`
  `| Long timers: flags` → `| Long timers: `flag_long_timers` flags`
  `| Package expiry: sends` → `| Package expiry: `expire_packages` sends`
  `| Email sequences and broadcasts: sends` → `| Email sequences and broadcasts: `send_due_campaigns` sends`
  `| Automation: runs` → `| Automation: `run_automations` and `send_task_reminders` run`

### mb-3-cs-concept.md — several feature names are not the register's names
- Kind: contradiction
- Severity: low
- Evidence: REG:10 "The single home of every feature's base number, name and folder". CON:198 "f-004 Settings Hub" (REG:33 "Settings hub and business profile"); CON:210 "f-058 Homepage templates" (REG:238 "Website layouts for consulting and service businesses"); CON:339 "f-020 Lead capture and marketing funnel" (REG:71 "Lead capture forms"); CON:345 "f-021 Tasks and automation" (REG:74 "Tasks, follow-up and automation"); CON:359 "f-026 Clause Builder" (REG:156 "Clause Builder, legal acknowledgement and consent records"); CON:381 "f-006 Ease of use, in-app help and language" (REG:35 "Ease of use, tooltips, help videos and language"); CON:384 "f-022 AI assistance" (REG:78 "AI layer and assists..."); CON:435 "f-014 Demo apps" (REG:52 "Demo and trial"). CON:345-349 also leave out f-021.1 automatic follow-up, which REG:75 gives mb-3-cs. REF and EXP headings copy these names.
- Which side is right, and why. The register. Technical.
- Smallest correction: replace each heading's name with the register's name quoted above (CON, REF §12, EXP §10), and add after CON:346 `- Manual tasks linked to contacts, with due dates and notes` the bullet `- Automatic follow-up of a quiet conversation, stopping on reply, opt-out or the set number of attempts`

### mb-3-cs-architecture-explainer.md — when the 30-minute payment hold starts
- Kind: wrong
- Severity: low
- Evidence: EXP:144 "If an online payment fails, the slot is held for 30 minutes while the customer is sent a payment link". `SF/shared-f-031/specification.md:30` "For `full` or `deposit`, the booking is `pending` with `hold_expires_at` 30 minutes ahead ... the emailed payment link is that same session, so it ends with the hold."
- Which side is right, and why. f-031: the hold runs from booking creation, not from a failure. Technical.
- Smallest correction: `If an online payment fails, the slot is held for 30 minutes while the customer is sent a payment link,` → `While an online payment is awaited, the slot is held for 30 minutes from the booking and the customer is emailed the payment link,`

### mb-3-cs-concept.md — "a knowledge base" out of scope, but f-043 Knowledge is in
- Kind: contradiction
- Severity: low
- Evidence: CON:544 "- A knowledge base, events management" (under "not part of Mybizz-CS"); CON:316 "**f-043 Knowledge, FAQs and saved replies**". `SF/shared-f-043/scope.md:31` "A structured profile only: no search across document libraries, websites or uploaded files."
- Which side is right, and why. REG and f-043: the feature is in; only document libraries are out. Technical.
- Smallest correction: `- A knowledge base, events management` → `- A document library or website search for the AI (f-043 holds approved FAQs and saved replies only), events management`

### GLOSSARY.md — "Order" defined as delivered work only
- Kind: wrong
- Severity: low
- Evidence: GLO:86-88 "**Order**: A customer's order of delivered work — a unit service, no slot — ... moves from ordered to in progress to delivered, or is cancelled." `SF/shared-f-040/specification.md:14-15` an order (`sales_orders`: draft, placed, completed, cancelled) holds products, packages and services; `PF/mb-3-cs-f-055/scope.md:22` "A work order goes from ordered, to in progress, to delivered".
- Which side is right, and why. f-040 and f-055: two different records. Technical.
- Smallest correction: `A customer's order of delivered work — a unit service, no slot — which is never deleted: it moves from ordered to in progress to delivered, or is cancelled.` → `What a customer buys on the selling module (f-040): delivered work, session packages or products; never deleted. Each piece of delivered work on an order has a **work order** (f-055), which moves from ordered to in progress to delivered, or is cancelled.`

---

## Documents read

Audited (all read in full):

| Document | Findings (by heading file) |
|---|---|
| [[[mb-3-cs-project-library:docs-local/mb-3-cs-architecture-reference]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/mb-3-cs-architecture-reference.md) | 12 |
| [[[mb-3-cs-project-library:docs-local/mb-3-cs-concept]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/mb-3-cs-concept.md) | 6 |
| [[[mb-3-cs-project-library:docs-local/mb-3-cs-architecture-explainer]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/mb-3-cs-architecture-explainer.md) | 3 |
| [[[mb-3-cs-project-library:docs-local/glossary]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/GLOSSARY.md) | 1 |
| [[[mb-3-cs-project-library:docs-local/docs-local-readme]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/docs-local-readme.md) | clean |
| [[[mb-3-cs-project-library:docs-local/design/design-readme]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/design/design-readme.md) | clean |
| [[[mb-3-cs-project-library:docs-local/releases/releases-readme]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/releases/releases-readme.md) | clean |
| [[[mb-3-cs-project-library:docs-local/releases/releases]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/releases/releases.md) | clean |

Sources of truth: the register, suite decisions, suite design, common glossary, table list, and the scope and specification files of the features cited above were read, in full or in the parts needed. `user-flows.md`, `DESIGN.md`, the component matrix, vault-implementation, the calendar and test specs, the CRM package ADR, spec-nomenclature, the Mgmt concept, the CS business plan and the global ADRs and specs linked from REF were mostly opened only to confirm that they exist (not read in full).

Limits of this audit: Grep and Glob were not available, so there was no full-text search; checks rest on Read alone. `user-flows.md` content was not audited.
