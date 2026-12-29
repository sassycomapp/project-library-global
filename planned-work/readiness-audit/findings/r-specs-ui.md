---
title: "r-specs-ui"
updated: "2026-12-24"
doc-id: "mb-8d83500e"
type: record
aliases: ["mb-8d83500e"]
---

# Findings: global UI and platform specifications

Paths are under `C:\dev\project-library-global\` unless given in full. "spec-table" = `specifications-global/spec-anvil-spec-table.md`; "platform" = `spec-anvil-platform-standards.md`; "notification" = `spec-mastertemplate-notification-system.md`; "ui-standards" = `spec-ui-standards.md`.

## High

### spec-anvil-spec-table: data-access example returns every contact to any signed-in user
- Kind: wrong
- Severity: high
- Evidence: spec-table:302-307 `def get_all_contacts():` checks only `if not user`, then `return app_tables.contacts.search()`. platform:109-110 "Every server function operating on application data carries an RBAC decorator". f-001 rule 3 limits Staff and Customer to their own records.
- Which side is right: the standard and f-001 (technical). A Customer could call this function.
- Smallest correction: spec-table:302 `@anvil.server.callable` → `@anvil.server.callable` followed by the line `@require_role('owner', 'manager', 'admin')`.

### spec-mastertemplate-notification-system: callables trust a user id sent by the browser
- Kind: wrong
- Severity: high
- Evidence: notification:146-147 `@anvil.server.callable def send_notification(user_id, ...)`, described at :148 as "Called by a client's own server-side logic"; :170 `get_unread_count(user_id)`, :179 `mark_all_read(user_id)`, :182 `update_preferences(user_id, ...)`, none with a role check. platform:109-112 requires a decorator and server-side enforcement. Anyone, signed out included, can send notifications and read or change another user's data.
- Which side is right: platform (technical).
- Smallest correction: delete `@anvil.server.callable` at :146; :170 → `def get_unread_count():`; :179 → `def mark_all_read(): ...`; :182 → `def update_preferences(channel, type, enabled, quiet_from=None, quiet_to=None, freq_cap=None):`; add under section 6: "Every callable carries `@require_role` for the five roles and acts only on the signed-in user's own rows."

### spec-mastertemplate-notification-system: email bypasses the only sending function
- Kind: contradiction
- Severity: high
- Evidence: notification:68 "email: calls anvil.email or external provider". `shared-features/shared-f-018/specification.md`:35 "`send_email(...)` is the only way an email leaves" (its checks: suppression, do-not-contact, test copy, demo).
- Which side is right: f-018 (feature folder).
- Smallest correction: :68 "calls anvil.email or external provider" → "calls send_email (f-018)".

### spec-mastertemplate-notification-system: the platform push would raise TypeError
- Kind: wrong
- Severity: high
- Evidence: notification:152 `def receive_platform_notification(data):`. `shared-features/shared-f-012/specification.md`:15 "The body is JSON; the action's function receives it as keyword arguments". The sender (`mb-5-mgmt-f-077/specification.md`:17) sends id, texts, audience, link and expiry.
- Which side is right: f-012 (feature folder).
- Smallest correction: :152 → `def receive_platform_notification(id, texts, audience, link, expires_at):`; in the docstring, "data holds id, texts" → "The arguments are id, texts" and "event_id is the message id" → "event_id is `id`".

### spec-mastertemplate-notification-system: idempotency key drops later notifications
- Kind: wrong
- Severity: high
- Evidence: notification:139 `sha256(user_id + type + data.get('event_id', ''))`; :147 `data=None`. Without an `event_id`, every later notification of the same type to the same user matches the first and is never written.
- Which side is right: technical.
- Smallest correction: :139 "compute `idempotency_key = sha256(user_id + type + data.get('event_id', ''))`." → "compute `idempotency_key = sha256(user_id + type + data['event_id'])` when `data` holds an `event_id`; a notification without one has an empty key and is never treated as a duplicate."

### spec-mastertemplate-notification-system: names columns that do not exist
- Kind: wrong
- Severity: high
- Evidence: notification:120 `| notification | Link to notifications row |`; `docs-platform/authoritative-schema.md`:170 `notification_id`. notification:199-202 `process_scheduled_notifications` "polls for notifications whose send_at has arrived"; `notifications` (authoritative-schema:135-148) has no `send_at`, and no function takes one. Mgmt holds its own send time (f-077 1.1 step 3).
- Which side is right: authoritative-schema (technical).
- Smallest correction: :120 `notification` → `notification_id`; delete :198-202 (the `process_scheduled_notifications` block).

### spec-anvil-spec-table: forms opened by name string, and a row `id` that does not exist
- Kind: contradiction
- Severity: high
- Evidence: spec-table:41 "`open_form(string)` via lambda click handler"; :53 passes `form_name`; :91 and :97 `open_form('ContactDetailForm', contact_id=self.item['id'])`; :250, :430-431, :441, :444 open forms by string. ui-standards:48 "Code opens a form through its imported class or its route, never through a bare name string"; `adr-global/adr-navigation-lambda-link-open-form.md`:33-37. Data Table rows have no `id` column (spec-table:286 itself says `row.get_id()`).
- Which side is right: ui-standards and the ADR (technical).
- Smallest correction: :41 "`open_form(string)`" → "`open_form(FormClass())`, the class imported,"; :91 and :97 → `open_form(ContactViewerForm(contact_id=self.item.get_id()))`; :250, :430-431, :441, :444 → the same pattern with the imported class; :49-54 pass the form class instead of `form_name`, and :50 `NavigationLink(` → `m3.NavigationLink(`.

### spec-anvil-spec-table: scope says services only
- Kind: wrong
- Severity: high
- Evidence: spec-table:756-757 "Platform focus | Consulting & Services only", "Removed | E-commerce, Hospitality, Membership". Decisions 5, 7 and 11 and the register define Mybizz-Subs (memberships) and Mybizz-Ecom.
- Which side is right: the decisions and register.
- Smallest correction: delete section 13.1 (:752-757).

### spec-anvil-spec-table: denies startup modules, which every client app uses
- Kind: wrong
- Severity: high
- Evidence: spec-table:421 "Anvil starts with a Startup Form, not a Startup Module". `specifications-global/spec-client-app-and-deploy.md`:39 "Startup module | One module that imports the project's startup form from App 2 and opens it"; `anvil-docs/client/client-code/modules.md`:18-20 "You can also launch your app with a Module".
- Which side is right: spec-client-app-and-deploy and Anvil (technical).
- Smallest correction: :421 → "| Startup mechanism | A client instance starts with App 3's startup module, which opens App 2's startup form (spec-client-app-and-deploy section 2.3) |".

### spec-anvil-spec-table: writeback "Designer only" and YAML as the source of truth
- Kind: contradiction
- Severity: high
- Evidence: spec-table:235-236 "Writeback cannot be enabled in code" / "Must be enabled in Designer using W toggle" (also :253, :528-534); :549 "`form_template.yaml` is source of truth". ui-standards:43 "No form template is written in YAML"; :148 writeback is set as `writeback:<property>="..."`; `spec-component-properties.md`:37 "There are no designer-only properties".
- Which side is right: ui-standards and spec-component-properties.
- Smallest correction: :235-236 → one row "| Writeback | Set in the form template as `writeback:<property>` (spec-component-properties section 2) |"; delete :253; :534 → "| Write Back | `writeback:<property>` in `form_template.html` |" under a heading that does not say Designer; :549 `form_template.yaml` → `form_template.html`.

### spec-anvil-platform-standards: media rule contradicts where images are kept
- Kind: contradiction
- Severity: high
- Evidence: platform:304-305 "store file references (URLs) in Data Tables, not file contents. Use external storage for large media." `docs-platform/authoritative-schema.md`:53-58 `files.file` media holds the website's images; decision 33 (`mybizz-suite-decisions.md`:355) "Client media never go to the client's Cloudflare storage."
- Which side is right: decision 33 and the schema.
- Smallest correction: :304-305 → "**Rule:** website images, briefs and deliveries are held in `files.file`; digital products sold are held in the client's storage and referenced by `files.path` (authoritative-schema, `files`)."

### spec-ui-standards: status colour roles the theme does not define
- Kind: missing
- Severity: high
- Evidence: ui-standards:99-104 fixes `status-success` `#2DB52D` and `status-pending` `#FF6600`, "used by role name only"; :107 "using a role the theme defines". `m3-custom-theme` (parameters.yaml roles, theme.css, tokens.css, components.css) defines neither role. `shared-f-010/scope.md`:26 forbids the application's own CSS, so a form using these roles shows no status colour.
- Which side is right: the documents' intent (f-010 rule 7); the theme lacks the roles.
- Smallest correction: add the two roles to `m3-custom-theme` (a theme change, so David's decision). No wording change once they exist.

## Medium

### spec-anvil-platform-standards: refusal behaviour differs from f-001
- Kind: contradiction
- Severity: medium
- Evidence: platform:23 "Return the data itself ... and raise an exception on failure". `shared-f-001/specification.md`:55 a refused call "returns `{'success': False, 'error': 'not_allowed'}`".
- Which side is right: the feature folder, under this audit's rule. Note that f-001 may itself be the outlier: two call patterns result, and one should be chosen.
- Smallest correction: append to platform:23 "A refusal for a missing sign-in, role or permission returns `{'success': False, 'error': 'not_allowed'}` (f-001 specification 1.5)."

### spec-anvil-platform-standards: error handler shows fixed English and hides the error
- Kind: contradiction
- Severity: medium
- Evidence: platform:169 `alert("An unexpected error occurred. Please try again.", title="System Error")`. `spec-translation.md`:31 errors and alerts are translated; platform:23 says the handler "shows a raised error plainly".
- Which side is right: spec-translation (technical).
- Smallest correction: :169 → `alert(t("error.unexpected"), title=t("error.title"))`; :23 "shows a raised error plainly" → "logs a raised error and shows a plain translated message".

### spec-anvil-platform-standards: PascalCase folders
- Kind: contradiction
- Severity: medium
- Evidence: platform:178 "Folders | PascalCase | `ServerAuth`, `ContactListForm`". `spec-nomenclature.md`:98 "Packages: lowercase ... server packages carry `server_`"; ui-standards:51 packages "named exactly so".
- Which side is right: nomenclature and ui-standards.
- Smallest correction: :178 → "| Form folders | PascalCase | `ContactListForm` |" and a new row "| Package folders | lowercase; server packages `server_` | `bookings`, `server_bookings` |".

### spec-anvil-platform-standards: money and date formatting on the server only
- Kind: contradiction
- Severity: medium
- Evidence: platform:284 "All money display goes through server functions"; :216-217 "Client code receives pre-formatted strings". `spec-translation.md`:64 "Dates, numbers and amounts are formatted only through `formats.py`, on the browser and on the server alike".
- Which side is right: spec-translation for formatting; platform for time-zone conversion, which stays on the server (technical).
- Smallest correction: :284 "All money display goes through server functions" → "All money is formatted through `formats.py` (spec-translation section 4)"; :217 "never raw datetimes to convert" → "never UTC datetimes to convert".

### spec-anvil-spec-table: component prefixes differ from nomenclature
- Kind: contradiction
- Severity: medium
- Evidence: spec-table:134-156 and :809-828: IconButton `btn_`; ToggleIconButton `btn_`/`toggle_`; CardContentContainer `col_`; SidesheetContent `col_`; menus `menu_`; progress "semantic name"; InteractiveCard `card_`; Link `link_`. `spec-nomenclature.md`:113-161: `ibtn_`, `tib_`, `cc_`, `side_`, `avm_`/`bmenu_`/`ibm_`, `cpi_`/`lpi_`, `icard_`, `lnk_`.
- Which side is right: nomenclature (ui-standards:85 cites it).
- Smallest correction: delete the Prefix column of section 2.1 and section 14.2, each replaced by "Prefixes: spec-nomenclature section 1.6."

### spec-anvil-spec-table: sign-in and error pages without a layout
- Kind: contradiction
- Severity: medium
- Evidence: spec-table:106-107 "Auth pages | Custom Form | No layout shell required", "Error pages | Custom Form". ui-standards:108 "Every page form sits on a layout form"; :56 includes blank and error layouts; :163 the three controls live in the layouts.
- Which side is right: ui-standards.
- Smallest correction: :106 → "| Auth pages | Blank layout from `layouts` | |"; :107 → "| Error pages | Error layout from `layouts` | |".

### spec-anvil-spec-table: sidebar component given as plain Link
- Kind: contradiction
- Severity: medium
- Evidence: spec-table:835 "Sidebar component? | Plain `Link`" (:825 "Sidebar Link components"). spec-table:39 and ui-standards:138 "The sidebar of a layout uses the layout's own `NavigationLink` components."
- Which side is right: ui-standards.
- Smallest correction: :835 "Plain `Link`" → "`NavigationLink`"; :825 "Sidebar Link components" → "NavigationLink".

### spec-anvil-spec-table: `FlowPanel.orientation` does not exist
- Kind: wrong
- Severity: medium
- Evidence: spec-table:526 "`FlowPanel.orientation` ... must be set in code" (also :203, :799). `anvil-docs/api/anvil.md`:1728 FlowPanel's constructor and properties have no `orientation`.
- Which side is right: Anvil.
- Smallest correction: delete :522-526 and :203; in :799 delete "`FlowPanel.orientation` in code; ".

### spec-anvil-spec-table: TextBox facts wrong against the theme
- Kind: wrong
- Severity: medium
- Evidence: spec-table:533 "There is no `type` property"; `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\component-inventory.yaml`:4905-4913 TextBox `type` (text/number/email/tel/url). spec-table:196 "Use `role='outlined-error'` with error in placeholder"; the theme has no such role, and ui-standards section 8 rule 6 uses the component's error state and supporting text.
- Which side is right: the theme inventory and ui-standards.
- Smallest correction: :533 delete "There is no `type` property."; :196 → "| Validation failure | Set `error = True`, with the message in `supporting_text` |".

### spec-anvil-spec-table: code examples that fail against the schema
- Kind: wrong
- Severity: medium
- Evidence: spec-table:294 `app_tables.bookings.add_row(contact=contact)`; the column is `contact_id` (`shared-f-031` schema). :599-601 `app_tables.orders.add_row(total=..., status=...)`; there is no `orders` table (`sales_orders`), and the example's float money contradicts platform:149 (whole minor units).
- Which side is right: the schema and platform.
- Smallest correction: :294 `contact=contact` → `contact_id=contact`; :599 `app_tables.orders` → `app_tables.sales_orders`; :579 `price: float, tax_rate: float, max_total: float` → `price: int, tax_rate: float, max_total: int` and :583 `tax = subtotal * tax_rate` → `tax = round(subtotal * tax_rate)`.

### spec-anvil-spec-table: always the Server Uplink
- Kind: contradiction
- Severity: medium
- Evidence: spec-table:677 "Always use Server Uplink (not Client Uplink) for server-side work". platform:75 the Client Uplink signed in as a `TEST_` user "is the only way access rules are proven".
- Which side is right: platform.
- Smallest correction: :677 → "| Uplink type | Server Uplink to set up and inspect data; Client Uplink signed in as a `TEST_` user to test access rules (platform standards section 6) |".

### spec-anvil-spec-table: widgets built on the HTML panel
- Kind: contradiction
- Severity: medium
- Evidence: spec-table:163 "Wrapper around HTML/CSS/JavaScript using the HTML panel". ui-standards section 3 rule 4 bans `HtmlPanel`.
- Which side is right: ui-standards.
- Smallest correction: :163 "using the HTML panel" → "as a custom component (ui-standards section 3 rule 7)".

### spec-ui-standards: package list has no home for many features
- Kind: missing
- Severity: medium
- Evidence: ui-standards:51 "Every form sits in one of the client packages below, named exactly so"; table :53-79 has no package for memberships and member access (f-050 to f-052), WhatsUp (f-023), help (f-007), enquiries, FAQs and action queue (f-043, f-048, f-049), work orders, packages and time (f-055 to f-057), reviews (f-024) or accounts and disputes (f-035, f-036). The labels "E-commerce businesses" also miss that Mybizz-CS and Mybizz-Subs use f-038 to f-041 (register:198-201).
- Which side is right: the register (which features have screens).
- Smallest correction: :51 "named exactly so." → "named exactly so; a feature no row covers has a package of its own, named for the feature in lowercase."; delete the "Used by" column.

### spec-ui-standards: screen widths that cannot be set
- Kind: missing
- Severity: medium
- Evidence: ui-standards:111-124 fixes widths 320px to 1200px. The theme provides width values only for dialogs, snackbars and bottom sheets (tokens.css), and `shared-f-010/scope.md`:18 lets no form hold its own size.
- Which side is right: technical; the theme must supply the page widths.
- Smallest correction: add page-width layout roles to `m3-custom-theme` (David's decision as a theme change) and append to :111 "The theme's layout roles give these widths."

### spec-translation: scanner reads YAML that does not exist
- Kind: contradiction
- Severity: medium
- Evidence: `spec-translation.md`:104 "Scanner over every form's YAML". ui-standards:43 "No form template is written in YAML". Such a scanner checks nothing.
- Which side is right: ui-standards.
- Smallest correction: "every form's YAML" → "every `form_template.html`".

### spec-mastertemplate-notification-system: UI uses a banned component and a wrong call
- Kind: wrong
- Severity: medium
- Evidence: notification:218 "a `Label` overlay" (`Label` banned, ui-standards section 3 rule 4); :227 `anvil.Notification(title, message, style=...)`, but the signature is `Notification(message, title=..., style=...)` (`anvil-docs/client/adding-ui-elements/alerts-and-notifications.md`:144-146), and the theme's Snackbar comes first (ui-standards section 3 rule 2); :231 `CheckBox` (the theme has `Checkbox`).
- Which side is right: ui-standards and Anvil.
- Smallest correction: :218 → "An `IconButton` with a `Badge` showing `get_unread_count()`."; :227 → "`m3.Snackbar(message).show()`."; :231 `CheckBox` → `Checkbox`.

### GLOSSARY: Plan omits Enterprise and FDA's monthly-only rule
- Kind: wrong
- Severity: medium
- Evidence: `GLOSSARY.md`:263 "the monthly plan or the annual plan". `mb-5-mgmt-f-070/schema.md`:31 `monthly` / `annual` / `enterprise_monthly` / `enterprise_annual`; `shared-f-013/scope.md`:30 and :34 (annual on platform applications only).
- Which side is right: f-013 and f-070.
- Smallest correction: :263 "the monthly plan or the annual plan;" → "the monthly or annual plan (Mybizz-FDA: monthly only), or on a platform application the monthly or annual Enterprise plan;".

### GLOSSARY: Enquiry definition contradicts f-020 and itself
- Kind: contradiction
- Severity: medium
- Evidence: `GLOSSARY.md`:111 "new, responded or archived ... An enquiry is not a lead ... a lead is captured from a capture form"; :172 "each enquiry becomes a contact, a lead and a front-desk message (f-020.1)". `shared-f-020/specification.md`:22 both forms call `create_lead`; `shared-f-048/schema.md`:34 inbound statuses `received` / `processed` / `spam`.
- Which side is right: the feature folders.
- Smallest correction: :111 → "A message a visitor sends through the client's enquiry form — name, email, phone and a message of at most 1,000 characters. Each enquiry becomes a contact, a lead and a front-desk message (f-020.1)."

### GLOSSARY: two demo apps instead of three
- Kind: contradiction
- Severity: medium
- Evidence: `GLOSSARY.md`:353 "One of the two public applications". Decision 28 and `shared-f-014/scope.md`:25 "Each platform application has one demo app ... (`demo-cs`, `demo-subs`, `demo-ecom`)".
- Which side is right: decision 28.
- Smallest correction: "One of the two public applications" → "One of the three public applications, one per platform application,".

### GLOSSARY: Tax described as a rate the client sets
- Kind: wrong
- Severity: medium
- Evidence: `GLOSSARY.md`:97 "The client's business tax settings — a rate, a label ...". `business_profile` has no tax rate column (`tax_country`, `home_tax_registered`, `tax_label`, `tax_registration_number`); `shared-f-033/specification.md`:20 Stripe Tax returns the rate.
- Which side is right: f-033.
- Smallest correction: "a rate, a label such as VAT, GST or Sales Tax, and an optional registration number — fixed onto each invoice and quote at issue." → "the business's tax country, whether it is registered, a label such as VAT, GST or Sales Tax, and an optional registration number. Stripe Tax gives each rate, fixed onto the invoice or quote at issue."

### GLOSSARY: Heartbeat content and behaviour wrong
- Kind: wrong
- Severity: medium
- Evidence: `GLOSSARY.md`:373 "status, release, ... queued retries — ... degrading to every 30 minutes rather than skipping". `shared-f-012/specification.md`:52-64 sends no status field, runs every 15 minutes, and when Mgmt cannot be reached "the heartbeat is not queued".
- Which side is right: f-012.
- Smallest correction: :373 → "The report every client instance sends the management app every 15 minutes — release, schema fingerprint, error and task-failure counts, running tasks, database size, last team sign-in, waiting and dropped events, account state — carrying no personal data; one that cannot be sent is not queued."

### GLOSSARY: enrolment status "paused" does not exist
- Kind: wrong
- Severity: medium
- Evidence: `GLOSSARY.md`:135 "enrolled, completed or paused". `shared-f-019/schema.md`:56 `enrolled` / `completed` / `exited`.
- Which side is right: the schema.
- Smallest correction: "completed or paused" → "completed or exited".

### GLOSSARY: homepage templates fixed at four
- Kind: wrong
- Severity: medium
- Evidence: `GLOSSARY.md`:201 "One of the four ready-made shapes ... classic, services, booking or minimalist". `shared-f-027/specification.md`:22 values are "set by the product's layouts feature"; `mb-4-ecom-f-069/specification.md`:14 `storefront`, `catalogue`, `single_product`, `brand`.
- Which side is right: the feature folders.
- Smallest correction: :201 → "One of the ready-made shapes of the public home page, set by the product's layouts feature."

## Low

### spec-anvil-platform-standards: ADR `design-rules` does not exist
- Kind: broken-reference
- Severity: low
- Evidence: platform:197 and :203 cite ADR "design-rules"; `adr-global/adr-design-rules.md` does not exist.
- Which side is right: technical.
- Smallest correction: :197 "design-rules" → "anvil-platform-constraints"; :203 "design-rules" → "ui-customization-approach".

### spec-anvil-spec-table: field labels as Text components
- Kind: contradiction
- Severity: low
- Evidence: spec-table:183 "Field label | Text | label/medium"; ui-standards:129 "Field labels are the input components' own labels."
- Which side is right: ui-standards.
- Smallest correction: :183 → "| Field label | The input's own `label` | |".

### GLOSSARY: consent cookie omits the 12-month limit
- Kind: wrong
- Severity: low
- Evidence: `GLOSSARY.md`:257 "until a new version is published"; `shared-f-026/scope.md`:48 "asked again after 12 months or when a new Cookie Policy version is published".
- Which side is right: f-026.
- Smallest correction: "until a new version is published" → "until 12 months pass or a new Cookie Policy version is published".

### GLOSSARY: campaign status `sending` missing
- Kind: wrong
- Severity: low
- Evidence: `GLOSSARY.md`:131 "draft, scheduled, active, paused or completed"; `shared-f-019/schema.md`:18 includes `sending`.
- Which side is right: the schema.
- Smallest correction: "draft, scheduled, active" → "draft, scheduled, sending, active".

### spec-mastertemplate-notification-system: names only CS instances; columns omitted
- Kind: wrong
- Severity: low
- Evidence: notification:9 "inherited by every `[client-name]-cs` instance", though every product's instances have the engine. Sections 5.1 to 5.3 omit `updated_at` (all three tables) and `created_at` (`user_preferences`), present at authoritative-schema:148, :163-164, :176.
- Which side is right: authoritative-schema.
- Smallest correction: :9 "every `[client-name]-cs` instance" → "every client instance"; add the four column rows.

### spec-nomenclature: bans the word "product" that the suite uses throughout
- Kind: contradiction
- Severity: low
- Evidence: `spec-nomenclature.md`:79 "\"product\" is not used for them". The register, GLOSSARY, f-001 (`scope.md`:24 "in every product") and other feature folders call the four applications products.
- Which side is right: INTENT.
- Smallest correction: :79 delete "; \"product\" is not used for them".

## Documents read in full

| Document | Result |
|---|---|
| spec-anvil-platform-standards.md | 6 findings |
| spec-anvil-spec-table.md | 14 findings |
| spec-component-properties.md | clean |
| spec-mastertemplate-notification-system.md | 7 findings |
| spec-nomenclature.md | 1 finding |
| spec-translation.md | 1 finding |
| spec-ui-standards.md | 3 findings |
| GLOSSARY.md | 9 findings |

Totals: 12 high, 23 medium, 6 low.
