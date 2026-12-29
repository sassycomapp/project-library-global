---
title: "o-records-b"
updated: "2026-12-28"
doc-id: "mb-cd962e4c"
type: record
aliases: ["mb-cd962e4c"]
---
# Findings: global decision records (second half) and policies

Paths are under /mnt/c/dev/project-library-global/.

Counts: high 1, medium 5, low 7.

---

### adr-onboarding-finality, adr-onboarding-vs-settings-boundary, adr-stripe-only — Stripe and tax onboarding imposed on every instance, including Mybizz-FDA
- Kind: contradiction
- Severity: high
- Evidence:
  - [[[default:adr-global/adr-onboarding-finality]]](C:/dev/project-library-global/adr-global/adr-onboarding-finality.md):18 "A `Client` exits onboarding strictly upon `Owner` confirmation of all mandatory onboarding inputs (`tax_country`, `system_currency`, `rate_source`, `rate_timing`, connected Stripe account with `settlement_currency == system_currency`, and active Stripe Tax)."
  - [[[default:adr-global/adr-onboarding-finality]]](C:/dev/project-library-global/adr-global/adr-onboarding-finality.md):25 "Online payment gateway provider (`Stripe`) and tax engine (`Stripe Tax`) are mandatory and non-substitutable across all `App4` instances."
  - [[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md):13 "inside every `App4` Client Instance"; :19 "Enforces connection of a Stripe account ... and activation of Stripe Tax"
  - [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md):21 "Every `Client` must connect its own Stripe account ... and activate **Stripe Tax**"
  - Against: [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md):55 (`tax_country`) and :58 (`payment_gateway`) have an empty FDA column; [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md):9 and [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md):9 "Mybizz Front Desk Assistant takes no payments".
- Which side is right: f-003 and the Stripe documents (technical). A Mybizz-FDA client built to these ADRs could never leave onboarding. The list at :18 also is not the whole exit gate: f-003 requires further steps such as `legal`.
- Smallest correction:
  - onboarding-finality:18 → "A `Client` exits onboarding when every step shared-f-003 marks required for the product is complete. In Mybizz-Subs, Mybizz-CS and Mybizz-Ecom these include `tax_country`, `system_currency`, `rate_source`, `rate_timing`, a connected Stripe account with `settlement_currency == system_currency` and active Stripe Tax. Mybizz-FDA takes no payments and has none of these."
  - onboarding-finality:25 "across all `App4` instances." → "across all `App4` instances of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom."
  - onboarding-vs-settings-boundary:13 "inside every `App4` Client Instance." → "inside every Mybizz-Subs, Mybizz-CS and Mybizz-Ecom `App4` Client Instance."
  - stripe-only:18 "across all `App4` instances" → "across all `App4` instances of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom"; :21 "Every `Client` must" → "Every `Client` of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom must".

### adr-real-time-and-background-tasks — task schedules differ from the feature specifications
- Kind: contradiction
- Severity: medium
- Evidence (all in [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md)):
  - :87-88 reminders (24h) and (1h) "Hourly check" / [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md):64 "`send_booking_reminders` runs every 15 minutes". An hourly check misses the 1-hour reminder's timing.
  - :86 "Campaign enrollment | Hourly" / [[[default:shared-features/shared-f-019/specification]]](C:/dev/project-library-global/shared-features/shared-f-019/specification.md):33 "`send_due_campaigns` runs every 15 minutes"
  - :89 "Lifecycle stage updates | Daily 02:00" / [[[default:shared-features/shared-f-016/specification]]](C:/dev/project-library-global/shared-features/shared-f-016/specification.md):23 "runs every hour in UTC ... and acts once per local date, at the business's local 02:00 or later"
  - :109 "picked up by the hourly reconciliation task" / [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md):71 "A background task every 5 minutes retries orphaned (unprocessed) webhook rows"
  - :66 "Booking list (active) | 15 seconds" / shared-f-031/specification.md:91 "The open calendar refreshes every 60 seconds"
- Which side is right: the feature and API specifications (newer, audited; technical).
- Smallest correction:
  - :66 "| Booking list (active) | 15 seconds | Higher frequency during active use |" → "| Booking calendar (open) | 60 seconds | f-031 specification 1.11 |"
  - :86 "Hourly" → "Every 15 minutes"
  - :87 and :88 "Hourly check" → "Every 15 minutes"
  - :89 "Daily 02:00" → "Hourly; acts once per local date at local 02:00 or later"
  - :105 "send on next hourly run if missed" → "send on next run if missed"
  - :109 "the hourly reconciliation task" → "the 5-minute reconciliation task"

### adr-real-time-and-background-tasks — polling code sample uses an Anvil Timer that does not exist
- Kind: wrong
- Severity: medium
- Evidence: [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md):48 `self.poll_timer = anvil.Timer(interval=30, callback=self.check_for_updates)`, :52 `self.poll_timer.stop()`. [[[default:anvil-docs/components/standard-components/basic]]](C:/dev/project-library-global/anvil-docs/components/standard-components/basic.md):277 "The Timer raises its `tick` event repeatedly"; :287 "To stop the Timer, set `interval` to `0`". There is no `callback` argument and no `stop()`.
- Which side is right: the Anvil documentation (technical).
- Smallest correction: DELETE the code block at :31-59, and after "**Pattern:**" at :29 add "A `Timer` component on the form, with its `tick` event handler calling the server; `interval = 0` stops it."

### adr-shared-selling-module — tax recording rule wrong for invoices paid online
- Kind: contradiction
- Severity: medium
- Evidence: [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md):30 "by Stripe Checkout for an online or QR payment, and by the Stripe Tax API for a sale paid by cash or bank transfer". [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md):22 "an invoice issued before payment is recorded by the application at issue ..., and any Checkout session that pays it has automatic tax off"; [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md):159 says the same, including "later card".
- Which side is right: stripe-only and stripe-config (technical). Following :30 records an invoice paid by card twice.
- Smallest correction: "Every sale is recorded in Stripe Tax exactly once, by Stripe Checkout for an online or QR payment, and by the Stripe Tax API for a sale paid by cash or bank transfer" → "Every sale is recorded in Stripe Tax exactly once: by Stripe Checkout with automatic tax when paid online or by QR code with no invoice issued first, and by the Stripe Tax API when the invoice is issued before payment, however it is paid"

### pol-stripe-payments-and-tax, adr-shared-selling-module — Mybizz-Subs left out of the payment rules
- Kind: wrong
- Severity: medium
- Evidence: [[[default:policy-global/pol-stripe-payments-and-tax]]](C:/dev/project-library-global/policy-global/pol-stripe-payments-and-tax.md):8 "**Binding.** Mybizz-CS and Mybizz-Ecom conform.", while its own R-10 (:27) rules "Mybizz-Subs memberships". [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md):26 "Three ways to pay, the same in Mybizz-CS and Mybizz-Ecom", while :22 applies the selling module to Mybizz-Subs. [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md):187-188 gives f-032 and f-033 to mb-2-subs.
- Which side is right: the register (technical). A Mybizz-Subs builder is told the Stripe policy does not bind it.
- Smallest correction: pol:8 "Mybizz-CS and Mybizz-Ecom conform." → "Mybizz-Subs, Mybizz-CS and Mybizz-Ecom conform."; shared-selling:26 "the same in Mybizz-CS and Mybizz-Ecom" → "the same in Mybizz-Subs, Mybizz-CS and Mybizz-Ecom". ([[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md):9 carries the same two-product scope.)

### adr-structured-b2b-e-invoicing — Xero, QuickBooks and Wave files said to carry exchange rates they do not have
- Kind: contradiction
- Severity: medium
- Evidence: [[[default:adr-global/adr-structured-b2b-e-invoicing-and-canonical-accounting-exports]]](C:/dev/project-library-global/adr-global/adr-structured-b2b-e-invoicing-and-canonical-accounting-exports.md):20 "**Xero** (carrying invoice `exchange_rate` and payment `actual_rate`), **QuickBooks Online** (carrying ... ), **Wave** (... alongside payment `actual_rate`)". [[[default:shared-features/shared-f-035/specification]]](C:/dev/project-library-global/shared-features/shared-f-035/specification.md):57-58, :67-68, :77-78 list the columns of those files: none has `exchange_rate` or `actual_rate`. Only the ledger CSV does (:82).
- Which side is right: the f-035 specification (technical; it follows each importer's columns).
- Smallest correction: ":20 **Xero** (carrying invoice `exchange_rate` and payment `actual_rate`), **QuickBooks Online** (carrying invoice `exchange_rate` and payment `actual_rate`), **Wave** (respecting Wave's native XE invoice conversion convention alongside payment `actual_rate`)," → "**Xero**, **QuickBooks Online**, **Wave**,"

### adr-real-time-and-background-tasks — degradation plan for a hosting limit that does not exist
- Kind: wrong
- Severity: low
- Evidence: [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md):120 "If Anvil enforces per-account background task limits", :124 "reduce heartbeat frequency ... to every 30 min", :138 "scheduled at different minute offsets per client"; also :19 "plan-dependent limits". The same file :79 says each instance runs its own App Server. [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md):40 "App 3 holds the schedule only" (one schedule in one release image, so no per-client offsets); [[[default:specifications-global/spec-observability]]](C:/dev/project-library-global/specifications-global/spec-observability.md):80 treats a heartbeat "More than 30 minutes old" as a fault.
- Which side is right: the hosting and observability specifications (technical).
- Smallest correction: DELETE the section "Task Priority for Graceful Degradation" (:118-138) and, at :19, the sentence "Background tasks have plan-dependent limits."

### adr-responsive-behaviour-mechanism — FlowPanel has no wrap_on
- Kind: wrong
- Severity: low
- Evidence: [[[default:adr-global/adr-responsive-behaviour-mechanism]]](C:/dev/project-library-global/adr-global/adr-responsive-behaviour-mechanism.md):20 "`wrap_on` is available on ColumnPanel, FlowPanel, and DataGrid"; :40 says FlowPanel does not rearrange without it. [[[default:anvil-docs/api/anvil]]](C:/dev/project-library-global/anvil-docs/api/anvil.md):1728 the `FlowPanel(...)` constructor has no `wrap_on`; [[[default:anvil-docs/components/standard-components/containers]]](C:/dev/project-library-global/anvil-docs/components/standard-components/containers.md), "FlowPanel": "display components in lines with wrapping".
- Which side is right: the Anvil documentation (technical).
- Smallest correction: :20 "ColumnPanel, FlowPanel, and DataGrid" → "ColumnPanel and DataGrid (FlowPanel wraps by itself and has no `wrap_on`)"; :40 "(ColumnPanel, FlowPanel, DataGrid)" → "(ColumnPanel, DataGrid)".

### adr-strict-one-way-schema-dependency — columns that do not exist
- Kind: wrong
- Severity: low
- Evidence: [[[default:adr-global/adr-strict-one-way-schema-dependency]]](C:/dev/project-library-global/adr-global/adr-strict-one-way-schema-dependency.md):21 "(`work_orders`, `customer_packages`, memberships) link to its order and line": `memberships` has no `order_id` or `order_item_id` (the order link is `membership_charges.order_id`). :22 "`invoice_items` and `credit_note_items` store ... `discount_amount`": `credit_note_items` has no `discount_amount` ([[[default:shared-features/shared-f-032/shared-f-032-schema]]](C:/dev/project-library-global/shared-features/shared-f-032/shared-f-032-schema.md):127-139).
- Which side is right: the feature schemas (technical).
- Smallest correction: :21 "(`work_orders`, `customer_packages`, memberships) link to its order and line." → "(`work_orders`, `customer_packages`) link to its order and line; `membership_charges` link to their order."; :22 "`tax_amount`, and `discount_amount`." → "and `tax_amount`; `invoice_items` also stores `discount_amount`."

### adr-single-contacts-table — names a table that does not exist
- Kind: wrong
- Severity: low
- Evidence: [[[default:adr-global/adr-single-contacts-table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md):25 "`client_notes.contact_id`". No `client_notes` table is in any schema; notes are `note` events in `contact_events` ([[[default:shared-features/shared-f-016/specification]]](C:/dev/project-library-global/shared-features/shared-f-016/specification.md):29).
- Which side is right: f-016 (technical).
- Smallest correction: "`client_notes.contact_id`" → "`contact_events.contact_id`"

### adr-payment-security-boundary-vault — masking rule for SMTP fields that do not exist
- Kind: wrong
- Severity: low
- Evidence: [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md):59 "The same rule applies to `get_email_config()` for SMTP credentials." `email_config` (shared-f-018 schema) has no SMTP column; [[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md):30 the SES SMTP password is a platform credential and :154 "`email_config` holds only sender names and addresses".
- Which side is right: spec-integration and the schema (technical).
- Smallest correction: DELETE "The same rule applies to `get_email_config()` for SMTP credentials."

### adr-tiers-model — says prices are set in pounds only, and also fixed per client currency
- Kind: contradiction
- Severity: low
- Evidence: [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md):29 and :33 "charged at the fixed price for the client's currency (below)"; :46 (the "below") "Mybizz prices are set in pounds sterling (GBP) only, before tax." [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md):16 "USD in the United States, CAD in Canada, EUR in the European Union ... one price override per other market currency"; shared-f-013/scope.md:24 "at a fixed price in each market's currency".
- Which side is right: f-013 (technical). The USD, CAD and EUR amounts themselves were not found in the documents read or searched; setting them is INTENT.
- Smallest correction: :46 "Mybizz prices are set in pounds sterling (GBP) only, before tax." → "Mybizz prices are stated in pounds sterling (GBP), before tax; each other market currency has its own fixed price in Paddle (Client Billing section 1.1)."

### adr-real-time-and-background-tasks, pol-common-aspects — reference to a "Webhook Architecture" that does not exist
- Kind: broken-reference
- Severity: low
- Evidence: [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md):109 "(Webhook Architecture)"; [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md):40 "... never charges or fulfils twice. Webhook Architecture." No document or section of that name was found; the rules are in [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) section 2.4.
- Which side is right: spec-api-specification (technical).
- Smallest correction: in both places "Webhook Architecture" → "[[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) section 2.4"

---

## Files read in full

Audited:
- adr-global/adr-onboarding-finality: 1 (shared)
- adr-global/adr-onboarding-vs-settings-boundary: 1 (shared)
- adr-global/adr-payment-security-boundary-vault: 1
- adr-global/adr-real-time-and-background-tasks: 4
- adr-global/adr-responsive-behaviour-mechanism: 1
- adr-global/adr-role-property-assignment-mechanism: clean
- adr-global/adr-shared-selling-module: 2
- adr-global/adr-single-contacts-table: 1
- adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes: clean
- adr-global/adr-single-tenant-database-isolation-and-repository-hierarchy: clean
- adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock: clean
- adr-global/adr-strict-one-way-schema-dependency: 1
- adr-global/adr-stripe-direct-client-account-without-connect: clean
- adr-global/adr-stripe-official-python-library-not-anvil-stripe-service: clean
- adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic: 1 (shared)
- adr-global/adr-structured-b2b-e-invoicing-and-canonical-accounting-exports: 1
- adr-global/adr-supported-languages: clean
- adr-global/adr-tiers-model: 1
- adr-global/adr-timezone-utc-storage-display-conversion: clean
- adr-global/adr-ui-customization-approach: clean
- policy-global/pol-anvil-first-development: clean
- policy-global/pol-common-aspects-for-mybizz-anvil-applications: 1 (shared)
- policy-global/pol-documentation-and-decisions: clean
- policy-global/pol-security-and-data-governance: clean
- policy-global/pol-stripe-payments-and-tax: 1 (shared)
- policy-global/pol-testing-and-quality: clean

Read for reference only (not audited): mybizz-suite-decisions.md, mybizz-feature-register.md, shared-f-002 scope, shared-f-003 scope and specification, shared-f-005 specification, shared-f-012 specification, shared-f-013 scope and specification, shared-f-031 specification, shared-f-032 specification and schema, shared-f-033 specification, shared-f-035 specification, f-034 and f-035 currency ADRs, adr-htmltemplate-use, adr-monetary-precision, adr-amazon-ses-email-and-crm, spec-stripe-payments-and-tax, spec-integration, spec-api-specification, spec-client-app-and-deploy, spec-observability, spec-ui-standards, stripe-config, authoritative-schema, mb-5-mgmt-f-070 schema.
