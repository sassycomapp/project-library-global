---
title: "n-records-a"
updated: "2026-12-28"
doc-id: "mb-beab8b31"
type: record
aliases: ["mb-beab8b31"]
---
# Findings: global ADRs (first 20)

Paths are under `/mnt/c/dev/project-library-global/` unless they start with `/`. No finding needs a decision of intent.

Counts: high 5, medium 7, low 4.

## High

### [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) — orders the MX record for every client, which takes over the client's mailbox
- Kind: contradiction
- Severity: high
- Evidence:
  - adr:32 "| Received email | MX record on the client's domain → SES ..."; adr:38-44 "DNS records on the client's domain / Written by mb-5-mgmt ... | MX | `inbound-smtp.eu-west-1.amazonaws.com` |"; adr:47-48 SPF and DMARC with no condition.
  - [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md):69 "Forwarding: the sending records ...; MX is not touched. Domain mailboxes: the sending records and MX to Amazon SES. In both modes SPF goes on the MAIL FROM domain `mail.{domain}` only, never on the root domain, and DMARC is written only where the domain has no DMARC record".
  - [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md):26 "Mybizz-FDA uses forwarding only"; :31 "The client keeps its own mailbox and forwards enquiries"; :46 MX "only after the Owner confirms".
- Which side is right: f-018 and f-003, which carry decision 16 (mybizz-suite-decisions.md:175-183). Technical.
- Smallest correction:
  - adr:32 "MX record on the client's domain → SES" → "Domain mailboxes: MX record on the client's domain → SES. Forwarding: the client forwards to the instance's inbound address `{instance-name}@in.{product}.mybizz.live` → SES"
  - adr:44 "| MX |" → "| MX (domain mailboxes only, after the Owner confirms; never in forwarding mode) |"
  - adr:47 "| SPF |" → "| SPF (on `mail.{domain}` only, never the root domain) |"
  - adr:48 "| DMARC |" → "| DMARC (only where the domain has no DMARC record) |"

### [[[default:adr-global/adr-navigation-lambda-link-open-form]]](C:/dev/project-library-global/adr-global/adr-navigation-lambda-link-open-form.md) — the mandatory lambda fails on every navigation click
- Kind: wrong
- Severity: high
- Evidence:
  - adr:24-31 "Lambda click handlers with **mandatory loop variable capture**" `lambda e, f=form_class, a=attr_name: self._nav_click(f, a)`.
  - [[[default:anvil-docs/client/events/_index]]](C:/dev/project-library-global/anvil-docs/client/events/_index.md):41 "Events have arguments that are passed as keyword arguments to the event handler function"; :48 "it should have the `**event_args` as a parameter".
  - Same fault: [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md):139 `lambda e, f=form_class: self._nav_click(f)`.
- Which side is right: the Anvil documentation. Anvil passes no positional argument, so `e` is missing and `sender`/`event_name` are unexpected: TypeError. Technical.
- Smallest correction:
  - adr:27 `lambda e, f=form_class, a=attr_name: self._nav_click(f, a)` → `lambda f=form_class, a=attr_name, **event_args: self._nav_click(f, a)`
  - spec-ui-standards.md:139 `lambda e, f=form_class: self._nav_click(f)` → `lambda f=form_class, **event_args: self._nav_click(f)`

### [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) — "canonical" Stripe event list omits most events
- Kind: contradiction
- Severity: high
- Evidence:
  - adr:21 "Canonical handled events: `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `checkout.session.expired`, `payment_intent.succeeded` ..., `charge.refunded`, `charge.dispute.created`, `charge.dispute.updated`, `charge.dispute.closed`, `payout.paid`, and `payout.failed`."
  - [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md):88-103 also has `checkout.session.async_payment_failed`, `payment_intent.payment_failed`, `customer.subscription.created/updated/deleted`, `invoice.paid`, `invoice.payment_failed`, `invoice.payment_action_required`, `radar.early_fraud_warning.created`, `account.updated`, `tax.settings.updated`.
  - [[[default:shared-features/shared-f-032/specification]]](C:/dev/project-library-global/shared-features/shared-f-032/specification.md):47 "the actions are ... stripe-config 4.1"; :42 handles `async_payment_failed`.
- Which side is right: stripe-config 4.1. A builder who registers only the ADR's list never records Mybizz-Subs renewals and never releases a failed delayed payment. Technical.
- Smallest correction: adr:21 the whole bullet text from "Canonical handled events:" to "and `payout.failed`." → "Canonical handled events: those of `docs-platform/stripe-config.md` section 4.1."

### [[[default:adr-global/adr-form-architecture-and-state]]](C:/dev/project-library-global/adr-global/adr-form-architecture-and-state.md) — orders a custom ColumnPanel shell and rejects the theme layout
- Kind: contradiction
- Severity: high
- Evidence:
  - adr:28 "`AdminLayout` (or `CustomerLayout`) contains a fixed sidebar and a `content_panel` `ColumnPanel`"; :34 "Sidebar (Link components ...)"; :63 `open_form('content_panel', 'contact_detail')`; :98 "Multiple open_form() calls" rejected; :99 "NavigationDrawerLayoutTemplate | M3 native component; not compatible with custom layout approach"; :105 passing data via open_form() arguments "Not available".
  - [[[default:adr-global/adr-navigation-lambda-link-open-form]]](C:/dev/project-library-global/adr-global/adr-navigation-lambda-link-open-form.md):22-23 built on `NavigationDrawerLayout`/`NavigationRailLayout` with "The layouts' own `NavigationLink` components"; :33-37 `open_form(BookingViewerForm(booking_id=...))`.
  - [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md):108 "Every layout form is built on a theme layout"; :138, :140. [[[default:adr-global/adr-htmltemplate-use]]](C:/dev/project-library-global/adr-global/adr-htmltemplate-use.md):18 "the theme's two native layouts".
- Which side is right: the navigation ADR, UI standards and HTMLTemplate ADR agree with each other. Technical.
- Smallest correction:
  - DELETE adr:26-44 (the "Content Panel Pattern" section) and put in its place: "Signed-in screens sit on a layout built on `NavigationDrawerLayout` or `NavigationRailLayout`; navigation follows `adr-navigation-lambda-link-open-form`."
  - adr:63 `open_form('content_panel', 'contact_detail')` → `open_form(ContactDetailForm())`
  - DELETE table rows adr:98, :99, :105 and consequence bullets :117, :119.

### [[[default:adr-global/adr-data-access-patterns]]](C:/dev/project-library-global/adr-global/adr-data-access-patterns.md) — orders denormalised booking columns that do not exist
- Kind: wrong
- Severity: high
- Evidence:
  - adr:33 "`bookings` stores `contact_name` alongside `contact_id` to avoid a second lookup."; :53 `booking_date=date_str`; :66-69 `b.contact_name`, `b.service_name`, `b.booking_date`, `b.total_amount` (attribute access on a row).
  - [[[default:shared-features/shared-f-031/shared-f-031-schema]]](C:/dev/project-library-global/shared-features/shared-f-031/shared-f-031-schema.md):93-139: `bookings` has `contact_id`, `service_id`, `start_datetime`, `total_price`; none of `contact_name`, `service_name`, `booking_date`, `total_amount`.
- Which side is right: the f-031 schema. Technical.
- Smallest correction:
  - adr:33 DELETE the sentence "For example, `bookings` stores `contact_name` alongside `contact_id` to avoid a second lookup."
  - adr:53 `booking_date=date_str` → `start_datetime=q.between(day_start, day_end, max_inclusive=False)`
  - adr:66-70 → `'contact_name': b['contact_id']['first_name'] + ' ' + b['contact_id']['last_name'],` / `'service': b['service_id']['name'],` / `'date': b['start_datetime'],` / `'amount': b['total_price'],` / `'status': b['status']`; delete the "Denormalized" comments at :60, :66, :67.

## Medium

### [[[default:adr-global/adr-data-access-patterns]]](C:/dev/project-library-global/adr-global/adr-data-access-patterns.md) — daily summary pattern writes a missing column and the wrong revenue
- Kind: contradiction
- Severity: medium
- Evidence:
  - adr:81 "Background task — runs daily"; :88 UTC day; :97 `total += b['total_price']`; :102 `total_revenue=total, revenue_by_service=by_service`.
  - [[[default:shared-features/shared-f-005/shared-f-005-schema]]](C:/dev/project-library-global/shared-features/shared-f-005/shared-f-005-schema.md):11 one row per day "by the business's time zone"; :16 `total_revenue` "Payments received less refunds, excluding tax, in cents of the system currency (f-032)"; :17 `booking_count` "Bookings made that day"; no `revenue_by_service`. shared-f-005/specification.md:14: one hourly task `hourly_run`. Per-service figures are `service_performance` (shared-f-031/schema.md:143-154).
- Which side is right: f-005. Technical.
- Smallest correction: DELETE the code block adr:80-109; keep :78 and add "The summary task and its figures are in f-005 specification section 1.1."

### [[[default:adr-global/adr-data-access-patterns]]](C:/dev/project-library-global/adr-global/adr-data-access-patterns.md) — query methods that Anvil does not have
- Kind: wrong
- Severity: medium
- Evidence:
  - adr:21 and :31 "`.limit_to()`"; :54 `order_by='-created_at'`; :62 `search(order_by='-booking_date')`; :117-124 `order_by='last_name', limit_to_page_size=page_size, starting_after=cursor`.
  - [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md):152-153 "paginate with slicing (`[:50]`); sort with `tables.order_by()`".
- Which side is right: the platform standards. Technical.
- Smallest correction:
  - adr:21 "`.get_by_id()`, and `.limit_to()` methods" → "`.get_by_id()` methods"; :31 "`.limit_to()`" → "a slice"
  - :54 `order_by='-created_at'` → `tables.order_by('created_at', ascending=False)` placed as the first argument
  - :62 `order_by='-booking_date'` → `tables.order_by('start_datetime', ascending=False)`
  - :114-125 → `def get_contacts_page(start=0, page_size=50):` / `return app_tables.contacts.search(tables.order_by('last_name'))[start:start + page_size]`

### [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) — bans `client_id` in every application, including mb-5-mgmt which needs it
- Kind: contradiction
- Severity: medium
- Evidence:
  - adr:17 "No Mybizz application is multi-tenant"; :101 "Data Tables in a Mybizz application must never include a column whose purpose is to identify which client a row belongs to."; :230 "it is a bug. Remove it".
  - /tmp/claude-1000/-home-dev-p-claude-workspace-Projects-Global/fa3a99a9-ca8f-4be0-9e21-6a3be83e74fc/scratchpad/base/tables.txt:25, :28, :29, :176: `client_billing` (f-076), `client_health` (f-073), `client_jobs` (f-071), `tickets` (f-078) each have `client_id:link → clients` (mb-5-mgmt).
- Which side is right: the mb-5-mgmt schemas; Mgmt is the client registry. Technical.
- Smallest correction: adr:17 "**No Mybizz application is multi-tenant. Every one is a dependency-based SaaS platform.**" → the same sentence followed by " This record governs the client applications; `mb-5-mgmt` keeps the client registry, and its tables link to `clients`."

### [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) — "required pattern" code uses a table and columns that do not exist
- Kind: wrong
- Severity: medium
- Evidence:
  - adr:154, :172, :190, :192 `app_tables.invoices` (also :66); :158 `tables.order_by('start_time', ...)`; :162 `contacts.search(is_active=True)`; :192 `invoices.search(assigned_to=user)`.
  - Schema: table `invoice` (shared-f-032), no `assigned_to`; `bookings.start_datetime` (shared-f-031/schema.md:115); `contacts` has `status`, no `is_active` (shared-f-016).
- Which side is right: the schemas. Technical.
- Smallest correction: `app_tables.invoices` → `app_tables.invoice` (:66, :154, :172); `'start_time'` → `'start_datetime'` (:158); :161-162 → `def get_active_services():` / `return app_tables.services.search(is_active=True)`; in :187-192 `get_invoices_for_current_user` → `get_bookings_for_current_user`, `app_tables.invoices.search()` → `app_tables.bookings.search()`, `invoices.search(assigned_to=user)` → `bookings.search(practitioner_id=user)`.

### [[[default:adr-global/adr-common-and-trade-modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md) — says invoicing, accounts and the portal are in every application
- Kind: contradiction
- Severity: medium
- Evidence:
  - adr:14 "Much of each application is the same in all of them: ... customers, invoicing, accounts reports, the customer portal, email, help ... The rest belongs to one kind of client only."; :13 lists front-desk answering as one kind of client.
  - mybizz-feature-register.md:155 (f-025), :187 (f-032), :190 (f-035): no mb-1-fda. :216-222: front desk f-043 to f-049 in all four products (decision 17); decision 20 "parts Mybizz-FDA does not have".
- Which side is right: the register and decisions 17 and 20. A builder marking "common" from this record builds invoicing into Mybizz-FDA or marks the front desk as trade. Technical.
- Smallest correction: adr:14 DELETE "invoicing, accounts reports, the customer portal, "; adr:14 "The rest belongs to one kind of client only." → "The front desk features (f-043 to f-049) are in every product. The rest belongs to one kind of client only."

### [[[default:adr-global/adr-observability-architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md) — takes AI/voice spend and billing status from the heartbeat
- Kind: contradiction
- Severity: medium
- Evidence:
  - adr:50 "From the heartbeats it presents:"; :55 "Subscription and billing status"; :57 "Database size, and AI and voice spend for the month, from each heartbeat".
  - [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md):79 "The heartbeat carries the client's database size."; :85 billing is learnt "from Paddle, not from the client instance". [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md):89 "Mybizz's AI gateway counts the AI and voice spend itself"; [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md):49.
- Which side is right: the other three (and f-012 specification's heartbeat fields). Technical.
- Smallest correction: adr:55 "Subscription and billing status" → "Subscription and billing status, from Paddle"; adr:57 "Database size, and AI and voice spend for the month, from each heartbeat" → "Database size from each heartbeat; AI and voice spend for the month, counted by Mgmt's AI and voice gateway".

### [[[default:adr-global/adr-anvil-platform-constraints]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) — says the Vault holds every secret but one
- Kind: contradiction
- Severity: medium
- Evidence:
  - adr:42 "The Vault holds every secret except `encryption_key`".
  - mybizz-suite-decisions.md:273 "The Vault holds only the client's keys ... [platform credentials are] held in the instance's settings file"; [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md):18-20.
- Which side is right: decision 25. Technical.
- Smallest correction: "The Vault holds every secret except `encryption_key`" → "The Vault holds the client's keys; platform credentials are held in the instance's settings file"

## Low

### [[[default:adr-global/adr-anvil-platform-constraints]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) — wrong section for Vault second-factor recovery
- Kind: broken-reference
- Severity: low
- Evidence: adr:22 "set in ... Spec: Vault System ... section 4"; shared-f-002/specification.md:108 section 4 is "Integrations", recovery is :38 "1.4 Resetting a Vault code".
- Which side is right: the specification. Technical.
- Smallest correction: "section 4." → "section 1.4."

### [[[default:adr-global/adr-form-architecture-and-state]]](C:/dev/project-library-global/adr-global/adr-form-architecture-and-state.md) — wrong section numbers
- Kind: broken-reference
- Severity: low
- Evidence: adr:131 "Section 5: Three-Tier Module Pattern; Section 6: Navigation Architecture"; spec-anvil-platform-standards.md:30 Three-Tier is section 3, :47 section 5 is Background Tasks, :62 section 6 is Uplink; it has no navigation section.
- Which side is right: the specification. Technical.
- Smallest correction: "Section 5: Three-Tier Module Pattern; Section 6: Navigation Architecture" → "Section 3: Three-Tier Module Pattern"

### [[[default:adr-global/adr-form-architecture-and-state]]](C:/dev/project-library-global/adr-global/adr-form-architecture-and-state.md) — "provider" used for the practitioner
- Kind: wrong
- Severity: low
- Evidence: adr:20 "(service → provider → date/time ..."; :81 "Load provider availability"; :82 "get provider details"; mybizz-suite-decisions.md:145 "Provider means only an outside service; the person who delivers a service is a practitioner".
- Which side is right: decision 12. Technical.
- Smallest correction: "provider" → "practitioner" at :20, :81, :82.

### [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) — a column type Anvil does not have
- Kind: wrong
- Severity: low
- Evidence: adr:17 "exact whole minor-unit integers (`BIGINT`)"; spec-anvil-platform-standards.md:149 "whole number of the currency's minor units ... (Anvil's number column is floating-point ...)".
- Which side is right: the platform standards. Technical.
- Smallest correction: DELETE " (`BIGINT`)".

## Files read in full

Assigned (under adr-global/):
- adr-amazon-ses-email-and-crm: 1
- adr-anvil-extras-exclusion: clean
- adr-anvil-platform-constraints: 2
- adr-business-insurance: clean
- adr-client-data-management-rights-and-mybizz-retention-boundary: clean
- adr-client-instance-architecture: clean
- adr-client-instance-readme-five-app-system: clean
- adr-common-and-trade-modules: 1
- adr-common-architecture-across-mybizz-applications: clean
- adr-company-compliance: clean
- adr-data-access-patterns: 3
- adr-dependency-based-not-multi-tenant: 2
- adr-dependency-update-model: clean
- adr-document-frontmatter-and-identity: clean
- adr-fair-use-limits: clean
- adr-form-architecture-and-state: 3
- adr-htmltemplate-use: clean
- adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency: 2
- adr-navigation-lambda-link-open-form: 1
- adr-observability-architecture: 1

Other files read in full for checking (not audited; no finding counted against them): the brief; mybizz-suite-decisions.md; tables.txt; authoritative-schema.md; stripe-reference.md; mybizz-feature-register.md; shared-f-005/schema.md; shared-f-031/schema.md; shared-f-032/specification.md and scope.md; shared-f-012/specification.md and decisions/adr-mybizz-management-visibility.md; spec-anvil-platform-standards.md; spec-client-app-and-deploy.md; spec-client-instance-hosting.md; spec-ui-standards.md; adr-payment-security-boundary-vault.md; adr-tiers-model.md; [[[default:anvil-docs/client/events/_index]]](C:/dev/project-library-global/anvil-docs/client/events/_index.md); pol-common-aspects-for-mybizz-anvil-applications.md; mb-5-mgmt-f-072, f-073, f-081 specifications and f-081 scope.
