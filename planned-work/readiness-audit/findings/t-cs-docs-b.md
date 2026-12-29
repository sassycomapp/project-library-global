---
title: "t-cs-docs-b"
updated: "2026-12-24"
doc-id: "mb-7ef93de8"
type: record
aliases: ["mb-7ef93de8"]
---

# Audit: mb-3-cs DESIGN.md, user-flows.md, schema-migration-log.md

Paths used below:
- DESIGN.md, user-flows.md, schema-migration-log.md = /mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/
- shared-f-nnn = /mnt/c/dev/project-library-global/shared-features/shared-f-nnn/
- mb-3-cs-f-nnn = /mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/features/mb-3-cs-f-nnn/
- tables.txt = the scratchpad table list

Count: 37 findings (7 high, 18 medium, 12 low).

---

## HIGH

### DESIGN.md — invoice tax is a per-client percentage; the product uses Stripe Tax
- Kind: wrong
- Severity: high
- Evidence: DESIGN.md:827 "`business_profile.tax_rate` — a percentage, default 0 (no tax)."; :832 "`invoice_items.amount` = `quantity` × `unit_price`"; :834 "Tax = subtotal × the tax rate at the moment the invoice is issued, stored on the invoice as `tax_rate` and `tax_amount`"; :795 lists `tax_rate`. Against: shared-f-032/scope.md:20 "Tax is calculated by Stripe Tax and recorded in Stripe Tax exactly once per sale; the instance holds no tax rates (f-033)."; shared-f-032/specification.md:23 "calculates tax with Stripe Tax"; tables.txt:14 (business_profile has no tax_rate), :89 (invoice: no tax_rate), :90 (invoice_items: line_total and per-line tax_rate, no amount). user-flows.md:252 also says Stripe Tax.
- Which side is right: f-032 and the schema. Technical.
- Smallest correction:
  - Lines 825-837, from "Tax is set per client in Settings → Invoicing:" to "A client registered for VAT in the United Kingdom sets 20% and label VAT." → "Tax is calculated by Stripe Tax and recorded in Stripe Tax once per sale; the instance holds no tax rates (f-032, f-033). Each `invoice_items` row carries `tax_code`, `tax_rate`, `tax_amount` and `line_total`; the invoice carries `subtotal_amount`, `tax_amount` and `total_amount`. `business_profile.tax_label` and `tax_registration_number` show on invoices when set."
  - Line 795: "`tax_rate`, `tax_label`" → "`tax_label`"
  - Line 874: "Tax (shown only when the tax rate is above 0, with the client's tax label and registration number)" → "Tax (shown only when `tax_amount` is above 0, with the client's tax label and registration number)"

### DESIGN.md — onboarding legal step has the wrong number and wrong controls
- Kind: wrong
- Severity: high
- Evidence: DESIGN.md:333 "**Step 6 — Legal Acknowledgement (two checkboxes):**"; :336 "\"Confirm Acknowledgement\" button (`btn_confirm_legal`) is enabled only when both checkboxes are ticked." Against: shared-f-026/specification.md:30 "shows the acknowledgement text, the data governance statement (...) and one switch. `acknowledge_legal()` (Owner) sets `business_profile.legal_ack_accepted`, `legal_ack_accepted_at`, `data_governance_ack_accepted` and `data_governance_ack_accepted_at`"; shared-f-026/scope.md:35 "the Owner switches on the acknowledgement"; shared-f-003/specification.md section 1.4 puts `legal` fifth for mb-3-cs (language, business_profile, palette, tax_country, legal).
- Which side is right: the feature folders. Technical.
- Smallest correction: lines 333-336 (heading and the three bullets about `cb_legal_ack`, `cb_data_governance_ack`, `btn_confirm_legal`) → "**Step 5 — Legal Acknowledgement (one switch):**" and "- The step shows the acknowledgement text and the data governance statement (f-026 specification 1.3), and one switch. Switching it on calls `acknowledge_legal()`, which sets `legal_ack_accepted` and `data_governance_ack_accepted`, each with its time." Line 337 stays.

### DESIGN.md — PaymentGatewayForm has no field for the Stripe restricted key
- Kind: contradiction
- Severity: high
- Evidence: DESIGN.md:424 "No secret key input on this form. Secret keys are stored exclusively in the Vault". Against: shared-f-032/specification.md:14 "Settings → Payment Gateway follows stripe-reference 3.1, 3.2, 3.8 and 3.9: the restricted key with a fresh second factor into the Vault (f-002)"; [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md):67 "`Owner` opens Settings → Payment Gateway, enters a restricted key with a fresh second factor." A builder following DESIGN cannot connect Stripe.
- Which side is right: f-032 and stripe-reference. The key is still stored only in the Vault. Technical. Note: [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md):25 ("its secret key is entered in the Vault") and shared-f-003/specification.md ("f-032's key entry in the Vault") carry the older wording and need the same clarification (outside these three documents).
- Smallest correction: "No secret key input on this form. Secret keys are stored exclusively in the Vault" → "The Owner enters the restricted key on this form with a fresh second factor (`connect_stripe`, f-032 specification 1.1). It is saved to the Vault, never to `payment_config`, and never shown again. Secret keys are stored exclusively in the Vault" (the ADR link that follows stays).

### DESIGN.md — booking flow names functions that do not exist and drops three steps
- Kind: wrong
- Severity: high
- Evidence: DESIGN.md:924 "**Round-trip 1: `get_booking_context(service_id)`**"; :931 "`get_available_slots(practitioner_id, date_range)`"; :944 "`confirm_booking(booking_data)`"; steps at :928-949 have no customer details, notes or terms box. Against: shared-f-031/specification.md:20 `get_free_times(service, practitioner_or_any, date_from, date_to, places)`; :27 "… → details (name, email, phone; pre-filled for a signed-in customer) → intake form when the service has one → notes → the payment option … → the f-026 acceptance box → confirm"; :28 `create_booking(...)`; `confirm_booking` in f-031 is the team's confirmation of a pending booking, not the public submit.
- Which side is right: f-031. Technical.
- Smallest correction:
  - "**Round-trip 1: `get_booking_context(service_id)`**" → "**Round-trip 1: load the service, its practitioners and its intake form**"
  - "**Round-trip 2: `get_available_slots(practitioner_id, date_range)`**" → "**Round-trip 2: `get_free_times(service, practitioner_or_any, date_from, date_to, places)`**"
  - "**Round-trip 3: `confirm_booking(booking_data)`**" → "**Round-trip 3: `create_booking(...)`**"
  - Add before the payment step: customer details (name, email, phone; pre-filled when signed in) and notes; add to the payment step: "the f-026 acceptance box; the confirm button stays disabled until it is ticked".

### DESIGN.md — user management limited to the Owner
- Kind: wrong
- Severity: high
- Evidence: DESIGN.md:453 "- RBAC: Owner only." (UserManagementForm). Against: shared-f-001/scope.md:59 "A Manager does the same for Admin and Staff only."; shared-f-001/specification.md:61 "Invite: Owner, or Manager for Admin and Staff"; user-flows.md:103 "Owner or Manager opens Settings → Users and Permissions".
- Which side is right: f-001. Technical.
- Smallest correction (line 453 only): "- RBAC: Owner only." → "- RBAC: Owner, Manager (a Manager manages Admin and Staff only)."

### user-flows.md — delivered work offered with deposit or invoice terms, and a balance invoiced later
- Kind: contradiction
- Severity: high
- Evidence: user-flows.md:181 "3. Pays by the service's payment option (in full, deposit, or invoice with payment terms)."; :224 "4. Any balance due is invoiced (UF-14)." Against: mb-3-cs-f-055/scope.md:20 "paid in full at ordering"; mb-3-cs-f-054/specification.md:17 "`unit`: `payment_option` `full`".
- Which side is right: the feature folders. Technical.
- Smallest correction: "3. Pays by the service's payment option (in full, deposit, or invoice with payment terms)." → "3. Pays in full."; delete "4. Any balance due is invoiced (UF-14)."

### user-flows.md — UF-37 releases reach clients through the dependency, schema applied per client
- Kind: wrong
- Severity: high
- Evidence: user-flows.md:553 "3. Every client instance runs the new release immediately through its dependency."; :554 "4. If the release changes the schema, Mybizz applies the schema change to each client instance and records it in `schema-migration-log.md`." Against: [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md):140 "Mgmt's **Release** action … moves every client container to the release image. Each container restarts on it; its App Server adds the release's new tables and columns to the client's database as it starts."; :141 "**Staged rollout:** every release goes to the test client instance, then to 10% of clients, then to all clients."
- Which side is right: the hosting specification. Technical.
- Smallest correction:
  - Line 553 → "3. Mgmt's Release action moves every client container to the new release image, in stages: the test client instance, then 10% of clients, then all (spec-client-instance-hosting section 6)."
  - Line 554 → "4. The release's new tables and columns are added to each client's database as its container starts; the change is recorded in `schema-migration-log.md`."

---

## MEDIUM

### DESIGN.md — default sender column does not exist
- Kind: broken-reference
- Severity: medium
- Evidence: DESIGN.md:394 "the default sender in `email_config.default_from_address_id`." Against: shared-f-018/schema.md:18 `default_from` (string); tables.txt:67.
- Which side is right: the schema. Technical.
- Smallest correction: "`email_config.default_from_address_id`" → "`email_config.default_from`"

### DESIGN.md — homepage section orders differ from f-058
- Kind: contradiction
- Severity: medium
- Evidence: DESIGN.md:562 "Hero → Intro → Services → Video → Testimonials → Trust strip → CTA band → Footer."; :566, :570, :574 similar, each with "Trust strip"; :575 "Hides: carousel, full services grid, full testimonials, video." Against: mb-3-cs-f-058/specification.md:18-21 "`classic` | hero*, text, features, showcase, testimonials, video, gallery, cta, map, contact*", "`services` | hero*, showcase, features, testimonials, cta, video, contact*", "`booking` | hero*, showcase, cta, testimonials, features, map, contact*", "`minimalist` | hero*, text, testimonials, contact*". f-027 has no trust-strip section type.
- Which side is right: f-058 (the server builds the order from it). Technical.
- Smallest correction:
  - :562 → "Section order: Hero → Intro → Features → Services showcase → Testimonials → Video → Gallery → CTA band → Map → Contact → Footer."
  - :566 → "Section order: Hero (shorter) → Services showcase → Features → Testimonials → CTA band → Video (optional) → Contact → Footer."
  - :567 "About and video support but do not lead." → "Video supports but does not lead."
  - :570 → "Section order: Hero (strong booking CTA) → Services showcase → CTA band → Testimonials → Features → Map → Contact → Footer."
  - :571 → "CTA appears twice near top."
  - :574 → "Section order: Hero (concise) → Intro (very brief) → Testimonials → Contact → Footer."
  - :575 "Hides: carousel, full services grid, full testimonials, video." → "Hides: carousel, services grid, video."
  - :555 delete item "6. **Trust / proof strip** …" and renumber.

### DESIGN.md — AdminLayout omits the three controls every page must show
- Kind: missing
- Severity: medium
- Evidence: DESIGN.md:619 "app_bar (Container) — \"Mybizz-CS\" title, notifications icon, user menu icon"; :634 "App bar shows notifications icon and user menu icon (both icon-only buttons)." Against: [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md):159-163 "Every page shows three controls at all times:" Tooltips on/off, Help videos, Dashboard; "The three controls live in the layout forms".
- Which side is right: UI Standards. Technical.
- Smallest correction: "App bar shows notifications icon and user menu icon (both icon-only buttons)." → "App bar shows the three always-available controls of UI Standards section 12 (Tooltips on/off, Help videos, Dashboard) and the notifications and user menu icons."

### DESIGN.md — swapped content panel presented as the public screen architecture
- Kind: contradiction
- Severity: medium
- Evidence: DESIGN.md:506 "Layouts are shells; content panels are swappable templates."; :515-521 one "ContentPanel" swapping HomePage, BlogList, BlogPost, AboutPage, ContactPage and ServicePage templates. Against: the settled rule (no swapped content panel as a second screen design); spec-ui-standards.md:108 "Every page form sits on a layout form"; public pages are routes; [[[mb-3-cs-project-library:docs-standard-local/scaffold-spec]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-standard-local/scaffold-spec.md):391-399 lists routed forms AboutPage, ContactPage, ServicesPage.
- Which side is right: UI Standards and the scaffold. Technical.
- Smallest correction: replace line 506 and the diagram at lines 511-522 with "Each public page is a routed form on the public layout. Only the variant templates of one page (homepage, blog list, blog post, landing page) are loaded inside that page form."

### DESIGN.md — invoice action tables and filter lack Partially paid
- Kind: missing
- Severity: medium
- Evidence: DESIGN.md:841 lists `partially_paid`; tables at :849-855 and :859-865 have no such row; :890 "Filter by status (All, Draft, Sent, Paid, Overdue, Cancelled)". Against: shared-f-032/specification.md:33-35 (`sent` → `partially_paid` → `paid` or `overdue`).
- Which side is right: f-032. Technical.
- Smallest correction: after "| Sent | No | No | Yes | No | Yes |" add "| Partially paid | No | No | Yes | No | Yes |"; after "| Sent | Yes | No |" add "| Partially paid | Yes | No |"; "(All, Draft, Sent, Paid, Overdue, Cancelled)" → "(All, Draft, Sent, Partially paid, Paid, Overdue, Cancelled)".

### DESIGN.md — no way to confirm a pending booking
- Kind: missing
- Severity: medium
- Evidence: DESIGN.md:908 columns "Edit | Reschedule | Mark Completed | Mark No-Show | Cancel | View Invoice"; no Confirm. Against: shared-f-031/specification.md:46 "`pending` | `confirmed` | Payment succeeds, or the team confirms" (function `confirm_booking`); user-flows.md:209 "confirm, reschedule or cancel".
- Which side is right: f-031. Technical.
- Smallest correction: add a "Confirm" column to the table at lines 908-914: Yes for Pending, No for every other status.

### DESIGN.md — user statuses and role filter do not match f-001
- Kind: wrong
- Severity: medium
- Evidence: DESIGN.md:447 "(All, Owner, Manager, Admin, Staff, Customer)"; :451 "Status indicators (Active, Inactive, Pending)."; :452 "Reactivate (inactive users)". Against: shared-f-001/specification.md:32 statuses `invited`, `active`, `deactivated`; :90 `list_users` returns team members only.
- Which side is right: f-001. Technical.
- Smallest correction: "(All, Owner, Manager, Admin, Staff, Customer)" → "(All, Owner, Manager, Admin, Staff)"; "Status indicators (Active, Inactive, Pending)." → "Status indicators (Invited, Active, Deactivated)."; "Reactivate (inactive users)" → "Reactivate (deactivated users)".

### DESIGN.md — VaultForm has no code enrolment or reset, and an empty state that cannot occur
- Kind: missing
- Severity: medium
- Evidence: DESIGN.md:372-377 describe only code entry; :380 "Displayed when the `vault` table has zero rows"; :381 "\"Add Your First Secret\" primary button." Against: shared-f-002/specification.md:28 "With no `vault_codes` row for the Owner, the instance starts enrolment (1.3)"; section 1.3-1.4 (QR code; reset by emailed link); :46 `vault_list` returns every registered name, set or empty, so the list is never empty.
- Which side is right: f-002. Technical.
- Smallest correction: add under "TOTP entry screen": "On first opening, the form enrols the Owner's Vault code (`vault_start_enrolment` shows the QR code, `vault_confirm_enrolment`). A lost code is reset by an emailed link (`vault_request_code_reset`), f-002 specification 1.3 and 1.4." Replace lines 379-381 with "The list always shows the registered names; an empty one carries its Add action." and delete the Vault row at :1039.

### DESIGN.md — EmailSettingsForm lacks the email mode choice
- Kind: missing
- Severity: medium
- Evidence: DESIGN.md:396-400 lists addresses, Add Address, default sender, "RBAC: Owner, Manager." Against: shared-f-018/specification.md:17 "`set_email_mode(mode)` in Settings → Email repeats the domain step's records for the new mode"; `set_email_mode` is Owner only.
- Which side is right: f-018. Technical.
- Smallest correction: add the bullet "- Email mode (forwarding or domain mailboxes), changed by the Owner only (`set_email_mode`); in forwarding mode the inbound address is shown."

### DESIGN.md — Accounts tabs omit Awaiting conversion and Audit trail
- Kind: missing
- Severity: medium
- Evidence: DESIGN.md:1011 "tabs Profit and Loss, Outstanding, Tax, Statements, Export" and "Download CSV". Against: shared-f-035/specification.md:30 "Accounts → Awaiting conversion lists `payments` with status `awaiting_conversion`. `enter_conversion`…"; "Accounts → Audit trail" (Owner); :35 "Download ledger CSV".
- Which side is right: f-035. Technical.
- Smallest correction: "tabs Profit and Loss, Outstanding, Tax, Statements, Export;" → "tabs Profit and Loss, Outstanding, Tax, Statements, Awaiting conversion, Export, and Audit trail (Owner only);"; "Download CSV." → "Download ledger CSV."

### DESIGN.md — empty states contradict themselves and the UI standard
- Kind: contradiction
- Severity: medium
- Evidence: DESIGN.md:1017 "The empty state pattern has three elements" and "Every empty state is exactly four components"; rows :1037, :1038, :1040, :1041, :1043 "(no action — …)". Against: spec-ui-standards.md:149 "exactly four components: an icon, a heading, a body text and a primary action button". :1037 also says segments are auto-created, while user-flows.md:355 has "New Segment".
- Which side is right: UI Standards. Technical.
- Smallest correction: delete "The empty state pattern has three elements: a warm message, a primary action button, and a brief explanation of what will appear here. "; :1037 "They are created automatically or manually. | (no action — explain that segments are auto-created)" → "Create a segment from tags, status or bookings. | \"+ New Segment\""; :1038, :1040, :1043 "(no action — …)" → "\"Open Bookings\""; :1041 "(no action — explain how orders arrive)" → "\"View Services\"".

### DESIGN.md — navigation by bare form-name string
- Kind: wrong
- Severity: medium
- Evidence: DESIGN.md:633 "Navigation is `open_form('package.FormName')`". Against: spec-ui-standards.md:48 "Code opens a form through its imported class or its route, never through a bare name string."; adr-navigation-lambda-link-open-form.md:33.
- Which side is right: UI Standards. Technical. (scaffold-spec.md carries the same string form; outside these documents.)
- Smallest correction: "Navigation is `open_form('package.FormName')`:" → "Navigation is `open_form(FormClass())` with the imported class:"

### user-flows.md — completing an appointment "generates the invoice" for every booking
- Kind: wrong
- Severity: medium
- Evidence: user-flows.md:211 "mark the booking completed → the invoice is generated (or the deposit balance invoiced) → the review request is sent (UF-27)." Against: shared-f-031/specification.md:48 "f-032 invoices `on_the_day` or the deposit balance"; shared-f-032/specification.md:25 (advance payments already have a Paid Invoice; `invoice` terms are invoiced at booking). A builder would invoice paid bookings twice.
- Which side is right: f-031/f-032. Technical.
- Smallest correction: "the invoice is generated (or the deposit balance invoiced)" → "a pay-on-the-day booking or a deposit balance is invoiced"

### user-flows.md — package session returned on cancellation only "where the window allows"
- Kind: contradiction
- Severity: medium
- Evidence: user-flows.md:209 "Cancelling frees the slot and any resource and returns a package session where the window allows." (team processing a booking). Against: shared-f-031/specification.md:59 "a session paid through a price rule (1.10) returns to its package or allowance, which counts only bookings that are not cancelled"; :60 "The business cancels or reschedules from the booking at any time."; mb-3-cs-f-056/specification.md:26 "a cancellation by the customer or the business returns the session". The window limits only when a customer can cancel.
- Which side is right: the feature folders. Technical.
- Smallest correction: "returns a package session where the window allows." → "returns a package session."

### user-flows.md — UF-20 omits double opt-in before the sequence is sent
- Kind: missing
- Severity: medium
- Evidence: user-flows.md:330 "enrols the contact in the form's sequence when the visitor ticked marketing consent". Against: shared-f-020/scope.md:25 (consent pending until confirmed) and :39 "sent the sequence once the consent is confirmed".
- Which side is right: f-020. Technical.
- Smallest correction: "when the visitor ticked marketing consent" → "when the visitor ticked marketing consent; its emails are sent only once the visitor confirms from the confirmation email"

### user-flows.md — UF-27 review request only after appointments
- Kind: missing
- Severity: medium
- Evidence: user-flows.md:421 "After an appointment is completed, the customer receives a review request email". Against: shared-f-024/scope.md:23 "a completed booking, and delivered work 3 days after delivery"; mb-3-cs-f-055/specification.md:27 `register_review_trigger` `work_delivered`, 3 days.
- Which side is right: f-024/f-055. Technical.
- Smallest correction: "After an appointment is completed, the customer" → "After an appointment is completed, or 3 days after work is delivered, the customer"

### user-flows.md — "Integration unavailable" promises queue and retry that no feature has
- Kind: contradiction
- Severity: medium
- Evidence: user-flows.md:571 "the action is queued and retried in the background; the Owner is notified if it keeps failing." (SES, R2, gateway). Against: shared-f-018/specification.md (an SES failure marks the email `failed` and the caller shows its fallback); mb-3-cs-f-055/specification.md:68 "Upload refused with \"Please try again\""; shared-f-032/specification.md (`issue_invoice` refused `tax_failed`, `storage_failed`).
- Which side is right: the feature folders. Technical.
- Smallest correction: "the action is queued and retried in the background; the Owner is notified if it keeps failing." → "the action is refused or recorded as failed with a clear message, as the feature's specification sets out (an email shows \"Email not sent\"; an upload asks the user to try again)."

### schema-migration-log.md — superseded migration prompts still read as pending instructions
- Kind: contradiction
- Severity: medium
- Evidence: schema-migration-log.md:34 "## Applying this migration"; :36 "The migration is applied to App 1 only."; :53 "For each prompt, in order P1 to P13, then P13a, then P14:". The prompts create obsolete items (`provider_id`, `business_profile.tax_rate`, `default_from_address_id`, `deals`, `cookie_policy`). Against: :29 "The prompts P1–P14 and P13a above are superseded as the application method by this row"; mybizz-suite-decisions.md point 15 (mb-3-cs starts PDLF again).
- Which side is right: line 29 and the authoritative schema. Technical.
- Smallest correction: "The migration is applied to App 1 only." → "This section is history and is not run: the 2026-11-17 row supersedes it, and the schema is applied from `authoritative-schema.md`. The migration was applied to App 1 only."

---

## LOW

### user-flows.md — UF-21 cites onboarding step 9
- Kind: broken-reference
- Severity: low
- Evidence: user-flows.md:345 "as in onboarding step 9". Against: shared-f-003/specification.md section 1.4: for mb-3-cs, `contact_import` is the eighth step.
- Which side is right: f-003. Technical.
- Smallest correction: "as in onboarding step 9" → "as in onboarding's `contact_import` step"

### user-flows.md — marketing email flows indexed as f-018; broadcast entry path wrong
- Kind: broken-reference
- Severity: low
- Evidence: user-flows.md:64-65 "| UF-23 | … | f-018 |", "| UF-24 | … | f-018 |" against headings :364 and :378 "(f-019)" and the register (f-019 is marketing email). :380 "**Entry:** Customers & Marketing → Campaigns → New Broadcast" against index :65 "Customers & Marketing → Broadcasts" and mb-3-cs-architecture-reference.md:230 (Broadcasts menu item).
- Which side is right: register and menu. Technical.
- Smallest correction: "f-018" → "f-019" in rows UF-23 and UF-24; "→ Campaigns → New Broadcast" → "→ Broadcasts → New Broadcast".

### user-flows.md — UF-12 leaves out the Manager
- Kind: wrong
- Severity: low
- Evidence: user-flows.md:53 "| UF-12 | Managing an order | f-055 | Owner, Admin, Staff |". Against: mb-3-cs-f-055/specification.md:50 "Owner, Manager, Admin; the assigned practitioner".
- Which side is right: f-055. Technical. (f-055 :21 also names the screen "Sales → Work orders", while the menu in the architecture reference has only "Orders"; settle the name there.)
- Smallest correction: "| f-055 | Owner, Admin, Staff |" → "| f-055 | Owner, Manager, Admin, Staff |"

### user-flows.md — roles omitted in UF-03 and UF-28
- Kind: wrong
- Severity: low
- Evidence: user-flows.md:104 "role (Manager, Admin or Staff)" against shared-f-001/scope.md:59 "An Owner invites … any team member, another Owner included." user-flows.md:69 "| UF-28 | Clause Builder | f-026 | Owner |" against shared-f-026/specification.md:73 (publish: Owner, Manager).
- Which side is right: the feature folders. Technical.
- Smallest correction: "(Manager, Admin or Staff)" → "(Owner, Manager, Admin or Staff; a Manager invites Admin and Staff only)"; UF-28 actor "Owner" → "Owner, Manager".

### user-flows.md — UF-30 "Assists 9" and "10" do not exist
- Kind: broken-reference
- Severity: low
- Evidence: user-flows.md:472 "Assists 9 (client sentiment summary) and 10 (booking and availability insights)". Against: shared-f-022/specification.md: `customer_sentiment`, `booking_insights`, `availability_insights` (parts f-022.16 to .18); no 9/10 numbering.
- Which side is right: f-022. Technical.
- Smallest correction: "Assists 9 (client sentiment summary) and 10 (booking and availability insights) give results" → "The customer sentiment summary and the booking and availability insights give results"

### user-flows.md — UF-32 omits the ledger CSV export
- Kind: missing
- Severity: low
- Evidence: user-flows.md:501 "Download for Wave, Download for Xero or Download for QuickBooks". Against: shared-f-035/specification.md:35 "four buttons: Download for Xero, Download for QuickBooks, Download for Wave and Download ledger CSV".
- Which side is right: f-035. Technical.
- Smallest correction: "Download for Wave, Download for Xero or Download for QuickBooks" → "Download for Wave, Download for Xero, Download for QuickBooks or Download ledger CSV"

### user-flows.md — UF-25 figures calculated only nightly
- Kind: wrong
- Severity: low
- Evidence: user-flows.md:395 "a nightly background task at 02:00 calculates the metrics and generates alerts." Against: shared-f-005/specification.md:14-15 (summaries refreshed hourly; alerts at local 02:00).
- Which side is right: f-005. Technical.
- Smallest correction: "a nightly background task at 02:00 calculates the metrics and generates alerts." → "the figures are refreshed hourly; alerts are generated at 02:00 in the business's time zone."

### user-flows.md — UF-39 personal address "created on invitation"
- Kind: wrong
- Severity: low
- Evidence: user-flows.md:582 "A personal address is created for each team member on invitation (UF-03)" (also :104 in UF-03). Against: shared-f-001/specification.md:91 (`invite_user` takes email, full name, role only); shared-f-018/scope.md:47 "The Owner and Managers create any number of personal and desk addresses"; f-003 creates only the Owner's.
- Which side is right: the feature folders. Technical.
- Smallest correction: "A personal address is created for each team member on invitation (UF-03); its member is that team member." → "The Owner or a Manager adds a personal address for a team member here; its member is that team member."; in :104 "chooses the invitee's personal email address on the client's domain and the desks the invitee belongs to (UF-39)" → "then adds the invitee's personal address and desks in Settings → Email (UF-39)".

### DESIGN.md — unfinished text
- Kind: missing
- Severity: low
- Evidence: DESIGN.md:157 "(Flagged for David's approval with this document.)"; :487 "**Wireframe:** To be created."
- Which side is right: final documents hold no open items. Technical.
- Smallest correction: delete " (Flagged for David's approval with this document.)" and delete the line "**Wireframe:** To be created."

### DESIGN.md — quote badges omit `superseded`
- Kind: missing
- Severity: low
- Evidence: DESIGN.md:1006 "draft …, sent …, accepted …, declined …, expired On Surface Variant." Against: shared-f-017/specification.md:27 (quote status `superseded`).
- Which side is right: f-017. Technical.
- Smallest correction: "expired On Surface Variant." → "expired On Surface Variant, superseded On Surface Variant."

### DESIGN.md — onboarding state and Continue button described wrongly
- Kind: wrong
- Severity: low
- Evidence: DESIGN.md:331 "Onboarding state is tracked in `business_profile.onboarding_status`"; :339 "a required step's Continue is enabled when its feature's check passes". Against: shared-f-003/specification.md:24-27 (step states in `onboarding_steps`; Done calls `complete_step`, which runs the check).
- Which side is right: f-003. Technical.
- Smallest correction: "Onboarding state is tracked in `business_profile.onboarding_status`;" → "Each step's state is in `onboarding_steps` (`business_profile.onboarding_status` says whether setup is in progress);"; "a required step's Continue is enabled when its feature's check passes" → "a required step's Done calls `complete_step`, which runs its feature's check and shows the message on failure".

### DESIGN.md — footer abuse line is in no feature specification
- Kind: contradiction
- Severity: low
- Evidence: DESIGN.md:557 "it always shows the line \"Report abuse: abuse@mybizz.live\" … cannot be removed or edited by the client." Against: shared-f-027/specification.md:37, which lists the footer's contents without that line.
- Which side is right: INTENT — whether every client website carries Mybizz's abuse address is a public promise. I found it in none of the sources I read (I could not text-search the whole library). Recommended: keep the line and add it to f-027 specification 1.4 step 2.
- Smallest correction (if kept): in shared-f-027/specification.md:37, "the referral badge when `referral_badge_on` is true (f-013)." → "the referral badge when `referral_badge_on` is true (f-013), and the line \"Report abuse: abuse@mybizz.live\", which the client cannot remove."

---

## Documents read

Audited documents (all read in full):
| Document | Findings |
|---|---|
| [[[mb-3-cs-project-library:docs-local/design]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/DESIGN.md) | 21 |
| [[[mb-3-cs-project-library:docs-local/user-flows]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/user-flows.md) | 15 |
| [[[mb-3-cs-project-library:docs-local/schema-migration-log]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/schema-migration-log.md) | 1 |

Sources read to check them (not audited, so no count; issues noticed in passing are named inside the findings above): mybizz-feature-register.md, mybizz-suite-design.md, mybizz-suite-decisions.md, authoritative-schema.md, tables.txt, stripe-reference.md (part), docstd-feature-organisation.md, docstd-globals-contract.md, spec-ui-standards.md, spec-anvil-spec-table.md, spec-client-instance-hosting.md, spec-regulatory-compliance-baseline.md, adr-navigation-lambda-link-open-form.md, adr-form-architecture-and-state.md, adr-htmltemplate-use.md, adr-payment-security-boundary-vault.md, adr-onboarding-resumability.md, mb-3-cs-architecture-reference.md, scaffold-spec.md, custom-component-requirements-matrix.md, spec-calendar-feature.md (existence), feature documents (relevant files or parts) of shared f-001 to f-005, f-007 to f-028, f-030 to f-032, f-034, f-035, local f-054 to f-058, and mb-5-mgmt f-072 and f-073 scope.

Not checked: the wireframe HTML files DESIGN.md names (`wireframe-onboarding-OnboardingForm.html`, `wireframe-settings-PolicyEditorForm.html`, `wireframe-custom-component-ClauseBuilder.html`). I had no file listing or search tool, so whether they exist is unverified and is not reported as a finding. Feature numbers f-006, f-029, f-033, f-036 to f-049 were not all opened.
