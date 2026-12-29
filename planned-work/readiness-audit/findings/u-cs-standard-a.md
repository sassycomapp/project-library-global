---
title: "u-cs-standard-a"
doc-id: "mb-aa6f406d"
updated: "2026-12-24"
type: record
aliases: ["mb-aa6f406d"]
---
# Audit — Mybizz-CS docs-standard-local (part a)

Path shorthand: `std/` = `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-standard-local/`; `loc/` = the library's `docs-local/`; `feat/` = its `features/`; `G/` = `/mnt/c/dev/project-library-global/`; `SF/` = `G/shared-features/`.

Counts: high 10, medium 20, low 15 (45).

---

## HIGH

### scaffold-spec, software-requirements-specification — forms described as YAML; the standard makes every form HTML
- Kind: contradiction
- Severity: high
- Evidence: std/scaffold-spec.md:33 "A form is a folder holding `form_template.yaml` and `__init__.py`." std/software-requirements-specification.md:144 "Code scan of every `form_template.yaml`". G/specifications-global/spec-ui-standards.md:41-43 "`form_template.html`, the form's layout;" / "Every form template is HTML. No form template is written in YAML."
- Which side is right: spec-ui-standards, the screen standard. Technical.
- Smallest correction: (scaffold-spec) `- A form is a folder holding `form_template.yaml` and `__init__.py`. `form_template.yaml` is changed only in the Anvil editor, never by an agent.` → `- A form is a folder holding `form_template.html` and `__init__.py`. Every form template is HTML; no form template is written in YAML (`spec-ui-standards` section 4).` (SRS) `Code scan of every `form_template.yaml`; test with a phrase removed` → `Code scan of every `form_template.html`; test with a phrase removed`

### scaffold-spec — packages for the selling and front desk features are missing
- Kind: missing
- Severity: high
- Evidence: loc/mb-3-cs-architecture-reference.md:165-184 lists client `products/ inventory/ storefront/ knowledge/ webchat/ queue/` and server `server_selling/ server_knowledge/ server_webchat/ server_channels/ server_pipeline/`; lines 462-493 assign them to f-038 to f-049. std/scaffold-spec.md:42-265 has none of the eleven, and `orders/` is marked only "f-055" (line 120) although arch ref 469-472 puts f-040 and f-041 there.
- Which side is right: arch ref (build authority; decision 17; register). Technical.
- Smallest correction:
  - `├── orders/                        f-055` → `├── orders/                        f-040, f-041, f-055`
  - `│   └── HelpForm/                  problem or feedback, replies from Mgmt` → the same line followed by:
    `├── products/                      f-038`
    `├── inventory/                     f-039`
    `├── storefront/                    f-038`
    `├── knowledge/                     f-043`
    `├── webchat/                       f-044, f-045`
    `├── queue/                         f-049: ActionQueueForm`
  - `├── server_support/       help_service` → the same line followed by:
    `├── server_selling/       f-038 to f-041`
    `├── server_knowledge/     f-043`
    `├── server_webchat/       f-044, f-045`
    `├── server_channels/      f-046, f-047`
    `├── server_pipeline/      f-048, f-049`

### scaffold-spec — AdminLayout menu lacks seven items of the navigation record
- Kind: missing
- Severity: high
- Evidence: std/scaffold-spec.md:334 "The menu items, their order and who sees them are defined in `mb-3-cs-architecture-reference.md` section 9"; its table (338-370) lacks New order, Work orders, Collections, Products, Capture forms, Knowledge, Disputes, all in arch ref:227-253. SF/shared-f-040/specification.md:32 "Sales → New order opens the counter screen"; feat/mb-3-cs-f-055/specification.md:21 "Sales → Work orders (team members) lists work orders".
- Which side is right: arch ref and the feature specifications. Technical.
- Smallest correction:
  - `| Sales & Operations → Orders | `orders.OrderListForm` | every team member |` → the same row followed by:
    `| Sales & Operations → New order | counter screen, `orders/` (f-040 specification 1.3) | every team member |`
    `| Sales & Operations → Work orders | work order list, `orders/` (f-055 specification 1.2) | every team member |`
    `| Sales & Operations → Collections | collections screen, `orders/` (f-041) | every team member |`
    `| Sales & Operations → Products | product screens, `products/` (f-038) | every team member |`
  - `| Customers & Marketing → Segments | `crm.SegmentManagerForm` | when `marketing_enabled` |` → the same row followed by:
    `| Customers & Marketing → Capture forms | `crm.LeadCaptureForm` | Owner, Manager |`
    `| Customers & Marketing → Knowledge | knowledge screens, `knowledge/` (f-043) | every team member |`
  - `| Finance & Reports → Payments | `invoices.PaymentListForm` | every team member |` → the same row followed by:
    `| Finance & Reports → Disputes | disputes screen (f-036) | Owner, Manager |`

### scaffold-spec — customer portal menu lacks My Orders and Withdraw
- Kind: missing
- Severity: high
- Evidence: std/scaffold-spec.md:376-385 (no My Orders, no Withdraw). loc/mb-3-cs-architecture-reference.md:270 "My Orders (always)", 274 "Withdraw (clients with EU consumers)". SF/shared-f-040/specification.md:55 registers `register_portal_section("orders", …)`; concept section 7 f-025 lists My Orders.
- Which side is right: arch ref. Technical.
- Smallest correction:
  - `| My Packages | `portal.MyPackagesForm` |` → the same row followed by `| My Orders | the f-040 portal section `orders` (f-040 specification 1.5) |`
  - `| My Reviews | `portal.MyReviewsForm` |` → the same row followed by `| Withdraw (clients with EU consumers) | the f-037 portal section `withdraw` (f-037 specification 1.6) |`

### scaffold-spec — public routes and HTTP endpoints are incomplete
- Kind: missing
- Severity: high
- Evidence: std/scaffold-spec.md:389-406. SRS SR-12 (line 105) takes the public addresses from this table. Absent routes: `/reviews`, `/p/:slug` (SF/shared-f-027/specification.md:14); `/shop` and its product, category and collection pages (SF/shared-f-038/specification.md 1.3; arch ref:323); `/booking/{token}`, `/services/:slug/sessions` (SF/shared-f-031/specification.md 1.6, 1.9); `/portal/access` (SF/shared-f-025/specification.md 1.1); `/pay/{token}` (SF/shared-f-032/specification.md:40); `/withdraw` (SF/shared-f-037/specification.md 1.6); `/download/{token}` (SF/shared-f-041/specification.md 1.3); `/blog/category/:slug`, `/blog/tag/:tag`, `/blog/feed.xml` (SF/shared-f-030/specification.md:19). Absent endpoints: `/_/api/webhooks/stripe` (f-032 specification:85), `/_/api/embed.js`, `/_/embed/form` (f-020), `/_/embed/chat` (f-044).
- Which side is right: feature specifications. Technical.
- Smallest correction:
  - `| `/whatsup` | `ai.WhatsUpForm` (signed-in team members only) |` → the same row followed by:
    `| `/reviews`, `/p/:slug` | f-027 pages (f-027 specification 1.1) |`
    `| `/shop`, `/shop/:handle`, `/shop/c/:handle`, `/shop/collection/:handle` | f-038 catalogue pages (f-038 specification 1.3) |`
    `| `/booking/:token`, `/services/:slug/sessions` | f-031 pages (f-031 specification 1.6, 1.9) |`
    `| `/portal/access` | f-025 page (f-025 specification 1.1) |`
    `| `/pay/:token` | f-032 pay page (f-032 specification 1.3) |`
    `| `/withdraw` | f-037 page (f-037 specification 1.6) |`
    `| `/download/:token` | f-041 download page (f-041 specification 1.3) |`
    `| `/blog/category/:slug`, `/blog/tag/:tag` | `blog.BlogListForm` |`
  - `The HTTP endpoints `/_/api/email/inbound`, `/_/api/email/events`, `/_/api/email/unsubscribe` and `/_/api/blog-image/{slug}` are served by the server modules above.` → `The HTTP endpoints `/_/api/email/inbound`, `/_/api/email/events`, `/_/api/email/unsubscribe`, `/_/api/blog-image/{slug}`, `/blog/feed.xml`, `/_/api/webhooks/stripe`, `/_/api/embed.js`, `/_/embed/form`, `/_/embed/chat` and the inbound endpoints of f-044, f-046 and f-047 are served by the server modules above.`

### scaffold-spec, custom-component-requirements-matrix — four homepage layouts built as four forms
- Kind: contradiction
- Severity: high
- Evidence: std/scaffold-spec.md:91-94 (four `HomePage…Template/` folders), 232 "Each is a form in its parent's folder"; std/custom-component-requirements-matrix.md:21 "Page layouts (homepage, blog and landing page templates) are forms". feat/mb-3-cs-f-058/specification.md 1.1 (a layout is a section order, rebuilt by `set_homepage_layout`); arch ref:328 "a layout is a section order and visibility set"; loc/DESIGN.md:529 "One HomePage form with four template variants… inside a single form".
- Which side is right: f-058, arch ref, DESIGN line 529. Technical. (DESIGN.md:637-640, "Page Templates (12)", carries the same four names and needs the same correction outside this group.)
- Smallest correction:
  - delete the four lines `│   │   ├── HomePageClassicTemplate/     (local)`, `│   │   ├── HomePageServicesTemplate/    (local)`, `│   │   ├── HomePageBookingTemplate/     (local)`, `│   │   └── HomePageMinimalistTemplate/  (local)`
  - `The four homepage templates, two blog list templates, three blog post templates and three landing page templates are the 12 page templates of `DESIGN.md` (Template and Layout Architecture). Each is a form in its parent's folder, loaded into the parent's content panel by the parent's template field (`business_profile.homepage_template`, `business_profile.blog_list_view`, `blog_posts.template`, `landing_pages.template_type`).` → `The two blog list templates, three blog post templates and three landing page templates of `DESIGN.md` (Template and Layout Architecture) are each a form in its parent's folder, loaded into the parent's content panel by the parent's template field (`business_profile.blog_list_view`, `blog_posts.template`, `landing_pages.template_type`). The four homepage layouts are not forms: `HomePage` orders and shows its sections from `business_profile.homepage_template` (f-058).`
  - (matrix) `Page layouts (homepage, blog and landing page templates) are forms, not custom components;` → `Page layouts (the blog and landing page templates, which are forms, and the homepage layouts, which are section orders of the one HomePage form) are not custom components;`

### software-requirements-specification — SR-38 forbids deleting suggested clauses
- Kind: wrong
- Severity: high
- Evidence: std/software-requirements-specification.md:138 "Seeded clauses can be edited and switched off but not deleted". SF/shared-f-026/scope.md rule 3 "Every clause can be edited, switched off, reordered or deleted"; loc/DESIGN.md:475 and PRD FR-22 agree with f-026.
- Which side is right: f-026. Technical.
- Smallest correction: `Seeded clauses can be edited and switched off but not deleted; publishing regenerates the public page immediately` → `Every clause, suggested or own, can be edited, switched off, reordered or deleted; publishing regenerates the public page immediately`

### software-requirements-specification — booking function names that do not exist
- Kind: wrong
- Severity: high
- Evidence: std/software-requirements-specification.md:109 `get_available_slots`, 110 "`confirm_booking` re-checks", 188 "(`get_booking_context`, `get_available_slots`, `confirm_booking`)". SF/shared-f-031/specification.md: the customer functions are `get_free_times` and `create_booking`; `confirm_booking` is the team's confirmation (lines 108-111); loc/DESIGN.md:918, 931 use the same names.
- Which side is right: f-031. Technical.
- Smallest correction: `` `get_available_slots` returns only slots `` → `` `get_free_times` returns only slots ``; `` `confirm_booking` re-checks the slot `` → `` `create_booking` re-checks the slot ``; `at most 3 (`get_booking_context`, `get_available_slots`, `confirm_booking`)` → `at most 3 (load of the service, its practitioners and intake form; `get_free_times`; `create_booking`)`

### business-requirements-document, product-requirements-document — products and stock declared out of scope
- Kind: contradiction
- Severity: high
- Evidence: std/business-requirements-document.md:83 "Product catalogue, shopping cart, inventory, shipping."; std/product-requirements-document.md:39 "Retail commerce: catalogue, cart, inventory, shipping." Register: f-038 to f-041 ✔ for mb-3-cs; loc/mb-3-cs-concept.md:254-260 and section 14 line 541 (only shipping and courier delivery is out).
- Which side is right: register and concept. Technical.
- Smallest correction: (BRD) `- Product catalogue, shopping cart, inventory, shipping.` → `- A shopping cart, and shipping or courier delivery of goods (Mybizz-Ecom).` (PRD) `- Retail commerce: catalogue, cart, inventory, shipping. `[CLEAR]`` → `- A shopping cart, and shipping or courier delivery of goods (Mybizz-Ecom). `[CLEAR]``

### product-requirements-document, business-requirements-document, software-requirements-specification — no requirement for products, counter sales or the front desk
- Kind: missing
- Severity: high
- Evidence: PRD:215 "Every feature of concept section 7"; its table (120-159) has no requirement for f-019, f-033, f-036, f-037, f-038 to f-041 or f-043 to f-049; no user story covers selling or channel enquiries. BRD section 6 (99-128) has none for selling or the front desk. SRS traces only the PRD's list. Register and decision 17: all are in Mybizz-CS.
- Which side is right: register. Technical.
- Smallest correction:
  - PRD, after the row starting `| US-45 | As an annual client` add:
    `| US-46 | As an Owner, I want to sell physical and digital products online and at the counter, with stock, collection and downloads, so that every sale of the business is in one place | f-038 to f-041 | Must | [CLEAR] |`
    `| US-47 | As an Owner, I want webchat, WhatsApp, SMS and email enquiries in one place with replies drafted for approval, so that no enquiry goes unanswered | f-043 to f-049 | Must | [CLEAR] |`
  - PRD, `| US-41 | f-014's acceptance tests pass | [CLEAR] |` → the same text followed by these rows:
    `| FR-41 | f-019 Marketing email, f-033 Tax by Stripe Tax Basic and f-036 Stripe disputes, as each feature's scope sets out | US-13, US-19 | Each feature's acceptance tests pass | [CLEAR] |`
    `| FR-42 | f-037 Consumer protection rule sets, as its scope sets out | US-23 | f-037's acceptance tests pass | [CLEAR] |`
    `| FR-43 | f-038 Catalogue of products, f-039 Stock, f-040 Orders and counter sales, f-041 Collection and digital downloads, as each feature's scope sets out | US-46 | Each feature's acceptance tests pass | [CLEAR] |`
    `| FR-44 | f-043 to f-049 front desk: knowledge, webchat and its voice, WhatsApp, SMS, enquiry handling, approval and action queue, as each feature's scope sets out | US-47 | Each feature's acceptance tests pass | [CLEAR] |`
  - PRD: `Every user story US-1 to US-45 is satisfied` → `Every user story US-1 to US-47 is satisfied`
  - BRD, after the row starting `| BR-30 |` add:
    `| BR-31 | A client sells physical and digital products online for collection or download and at the counter, with stock counted per location | BO-1 | Must | [CLEAR] |`
    `| BR-32 | A client answers enquiries from webchat, WhatsApp, SMS and email in one place, with AI-drafted replies approved as the client's approval mode sets | BO-1 | Must | [CLEAR] |`
  - SRS, after the row starting `| SR-66 |` add:
    `| SR-67 | As f-019, f-033, f-036 and f-037 set out | FR-41, FR-42 | Each feature's acceptance tests | [CLEAR] |`
    `| SR-68 | As f-038 to f-041 and f-043 to f-049 set out | FR-43, FR-44 | Each feature's acceptance tests | [CLEAR] |`
  - SRS: `Every functional requirement FR-01 to FR-40 of the PRD` → `Every functional requirement FR-01 to FR-44 of the PRD`

---

## MEDIUM

### scaffold-spec — Quotes and Expenses hidden from roles that may use them
- Kind: wrong
- Severity: medium
- Evidence: std/scaffold-spec.md:347 Quotes "Owner, Manager, Admin"; 362 Expenses "Owner, Manager". arch ref:233 "Quotes (always)", 254 "Expenses (always)"; SF/shared-f-017/specification.md:47 (Staff for own leads); SF/shared-f-035/specification.md:93 `save_expense`, `void_expense` "Owner, Manager, Admin".
- Which side is right: arch ref and the feature specifications. Technical.
- Smallest correction: `| Sales & Operations → Quotes | `sales.QuoteListForm` | Owner, Manager, Admin |` → `| Sales & Operations → Quotes | `sales.QuoteListForm` | every team member |`; `| Finance & Reports → Expenses | `accounts.ExpenseListForm` | Owner, Manager |` → `| Finance & Reports → Expenses | `accounts.ExpenseListForm` | Owner, Manager, Admin |`

### software-requirements-specification — SR-08 stores wizard progress in the wrong place
- Kind: wrong
- Severity: medium
- Evidence: std/software-requirements-specification.md:99 "Onboarding saves after each step in `business_profile.onboarding_status`". SF/shared-f-003/specification.md:24-25 (one `onboarding_steps` row per step; `onboarding_status` is only `in_progress` or `completed`); scope rule 9.
- Which side is right: f-003. Technical.
- Smallest correction: `Onboarding saves after each step in `business_profile.onboarding_status`; reopening goes to the next unfinished step; steps 5 and 6 cannot be passed until confirmed` → `Onboarding saves each step's state in `onboarding_steps`; reopening goes to the first step not done or skipped; a required step cannot be skipped`

### software-requirements-specification, product-requirements-document — work order statuses omit cancellation and reopening
- Kind: contradiction
- Severity: medium
- Evidence: SRS:119 "An order's status moves only ordered → in progress → delivered"; PRD:131 FR-12. feat/mb-3-cs-f-055/specification.md:24 (`reopen_work` moves `delivered` back to `in_progress`), 31 (cancel before delivery). Arch ref:351 and concept:243 name only the three forward statuses.
- Which side is right: f-055 (the feature's design; "only" is false). Technical.
- Smallest correction: (SRS) `An order's status moves only ordered → in progress → delivered; each change emails the customer` → `A work order's status moves ordered → in progress → delivered; it may be cancelled before delivery, and a delivered work order may be reopened to in progress; each change emails the customer` (PRD) `f-055 Orders for delivered work: ordered → in progress → delivered, files and message, email at each change` → `f-055 Orders for delivered work: ordered → in progress → delivered, cancellation before delivery and reopening, files and message, email at each change`

### software-requirements-specification — "eight canonical events" of Stripe
- Kind: wrong
- Severity: medium
- Evidence: SRS:126 "A Stripe webhook (the eight canonical events)". G/docs-platform/stripe-config.md:88-103 lists well over eight events that apply to Mybizz-CS.
- Which side is right: stripe-config, the single home of Stripe values. Technical.
- Smallest correction: `A Stripe webhook (the eight canonical events)` → `A Stripe webhook (the events of `stripe-config` section 4.1)`

### software-requirements-specification — SR-60 puts AI spend in the heartbeat
- Kind: wrong
- Severity: medium
- Evidence: SRS:167 "The heartbeat carries the client database's size and the month's AI and voice spend". G/specifications-global/spec-client-instance-hosting.md:89 "carrying the client's database size (Mybizz's AI gateway counts the AI and voice spend itself)"; adr-fair-use-limits point 4; SF/shared-f-012/specification.md 1.5 has no spend field.
- Which side is right: hosting specification and ADR. Technical.
- Smallest correction: `The heartbeat carries the client database's size and the month's AI and voice spend;` → `The heartbeat carries the client database's size, and Mgmt's gateway counts the month's AI and voice spend;`

### business-requirements-document — knowledge base ruled out entirely
- Kind: contradiction
- Severity: medium
- Evidence: BRD:89 "A knowledge base, events management." loc/mb-3-cs-concept.md:547 "A knowledge base built from documents or websites (f-043 holds approved FAQs and saved replies only), events management"; f-043 is in Mybizz-CS.
- Which side is right: concept. Technical.
- Smallest correction: `- A knowledge base, events management.` → `- A knowledge base built from documents or websites (f-043 holds approved FAQs and saved replies only), events management.`

### business-requirements-document, software-requirements-specification — 37 features and ten assists
- Kind: wrong
- Severity: medium
- Evidence: BRD:74 "All 37 features of concept section 7, including AI assistance with all ten assists, WhatsUp voice tiers 1 to 5"; SRS:62 "The 37 features". Register Mybizz-CS column: f-001 to f-041, f-043 to f-049, f-054 to f-058 = 53; concept:387 "Twelve assists"; f-023 defines parts, not tiers.
- Which side is right: register and concept. Technical.
- Smallest correction: (BRD) `All 37 features of concept section 7, including AI assistance with all ten assists, WhatsUp voice tiers 1 to 5, and` → `All 53 features of concept section 7, including AI assistance with all twelve assists, WhatsUp voice, and` (SRS) `The 37 features of` → `The 53 features of`

### product-requirements-document, software-requirements-specification — ten assists; wrong assist numbers
- Kind: wrong
- Severity: medium
- Evidence: PRD:145 "ten assists … assists 9 and 10 give results on the sample data"; SRS:147 "Assists 9 and 10 and voice tier 5". concept:387, 390 (twelve assists; three work on sample data: sentiment summary, booking insights, availability insights); SF/shared-f-022/scope.md rule 9.
- Which side is right: concept and f-022. Technical.
- Smallest correction: (PRD) `ten assists, context preselection` → `twelve assists, context preselection`; `assists 9 and 10 give results on the sample data` → `the customer sentiment summary, booking insights and availability insights give results on the sample data` (SRS) `Assists 9 and 10 and voice tier 5 run` → `The customer sentiment summary, booking insights, availability insights and voice tier 5 run`

### business-requirements-document, product-requirements-document — two demo apps
- Kind: contradiction
- Severity: medium
- Evidence: BRD:61, 77, 124, 180; PRD:23, 58 ("demo apps"). Decision 28 (answered 2026-12-18): each platform application has one demo app; SF/shared-f-014/scope.md rule 2; concept:460; arch ref:444.
- Which side is right: decision 28. Technical.
- Smallest correction: (BRD) `Businesses trying the demo apps` → `Businesses trying the demo app`; `- Two demo apps for prospects (f-014).` → `- One demo app for prospects, `demo-cs.mybizz.live` (f-014).`; `in two demo apps that reset every night` → `in a demo app that resets every night`; `the demo apps before purchase` → `the demo app before purchase` (PRD) `and offers prospects two demo apps.` → `and offers prospects a demo app.`; `Try the product in the demo apps before paying` → `Try the product in the demo app before paying`

### software-requirements-specification, product-requirements-document — WCAG 2.1 instead of 2.2
- Kind: contradiction
- Severity: medium
- Evidence: SRS:68 "(WCAG 2.1 AA)" against its own line 218 "WCAG 2.2 AA"; PRD:171 "WCAG 2.1 AA". spec-ui-standards.md:172 "Every form meets WCAG 2.2 AA".
- Which side is right: spec-ui-standards. Technical.
- Smallest correction: (SRS) `high contrast (WCAG 2.1 AA)` → `high contrast (WCAG 2.2 AA)` (PRD) `WCAG 2.1 AA in every palette` → `WCAG 2.2 AA in every palette`

### software-requirements-specification — agents "never write anvil.yaml"
- Kind: contradiction
- Severity: medium
- Evidence: SRS:75 "never write `anvil.yaml`". SF/shared-f-001/specification.md:14 (settings "written by Claude with the `anvil-yaml` skill"); schema changes in `anvil.yaml` are the agent's work.
- Which side is right: f-001. Technical.
- Smallest correction: `- Agents never read or write `.env`, never write `anvil.yaml`, and never commit.` → `- Agents never read or write `.env` and never commit.`

### product-requirements-document, software-requirements-specification — every capture enrolled in "the welcome sequence"
- Kind: wrong
- Severity: medium
- Evidence: PRD:138 "enrols the contact in the welcome sequence"; SRS:129 same. SF/shared-f-020/specification.md:24 (enrols only "when the form names a sequence"); loc/user-flows.md:330 (only when the visitor ticked marketing consent).
- Which side is right: f-020 and user flows. Technical.
- Smallest correction: (PRD) `in one call, and enrols the contact in the welcome sequence` → `in one call, and, where the form names a sequence and the visitor ticked marketing consent, enrols the contact in it` (SRS) `in one call and enrols the contact in the welcome sequence` → `in one call and, where the form names a sequence and the visitor ticked marketing consent, enrols the contact in it`

### product-requirements-document — customer portal sections incomplete
- Kind: missing
- Severity: medium
- Evidence: PRD:143 FR-24 lists no My Orders, no Withdraw. arch ref:270, 274, 404; concept section 7 f-025.
- Which side is right: arch ref. Technical.
- Smallest correction: `My Dashboard, My Bookings, My Packages, My Quotes, My Invoices, My Reviews, Account |` → `My Dashboard, My Bookings, My Packages, My Orders, My Quotes, My Invoices, My Reviews, Withdraw (clients with EU consumers), Account |`

### product-requirements-document — FR-40 row has no story and no acceptance criterion
- Kind: missing
- Severity: medium
- Evidence: PRD:156 `| FR-40 | … | | [CLEAR] |` (four cells in a five-column table); line 161 says every requirement cites stories.
- Which side is right: line 161. Technical.
- Smallest correction: `shared-f-013/scope.md) | | [CLEAR] |` → `shared-f-013/scope.md) | US-44, US-45 | f-013's acceptance tests pass | [CLEAR] |`

### custom-component-requirements-matrix — help videos shown through VideoDisplayComponent
- Kind: contradiction
- Severity: medium
- Evidence: matrix:37 lists f-006 and HelpTooltipComponent as users; matrix:83 "Process-flow help video" row. Same document line 117 "in f-006's own player (f-006 rule 9)"; SF/shared-f-006/scope.md rule 9 (own plain HTML5 player).
- Which side is right: f-006. Technical.
- Smallest correction: `| VideoDisplayComponent | f-029, f-006 | HomePage, services page, ServiceViewerForm, blog posts, HelpTooltipComponent | 5 |` → `| VideoDisplayComponent | f-029 | HomePage, services page, ServiceViewerForm, blog posts | 4 |`; delete the row `| Process-flow help video | `media.mybizz.live`, one file per language | Mybizz |`

### README — lists a document that is not in the folder
- Kind: broken-reference
- Severity: medium
- Evidence: std/README.md:16 lists `authoritative-schema.md` among this folder's documents; std/authoritative-schema.md does not exist; the file is G/docs-platform/authoritative-schema.md (scaffold-spec:16).
- Which side is right: scaffold-spec. Technical.
- Smallest correction: `| `authoritative-schema.md` | Every data table and column |` → `| `project-library-global/docs-platform/authoritative-schema.md` | Every data table and column (held in `project-library-global`) |`

### scaffold-spec — "71 tables"
- Kind: wrong
- Severity: medium
- Evidence: std/scaffold-spec.md:299 "71 tables". The same document line 16 says every table of the features in the register's Mybizz-CS column is applied whole; those features own well over 100 tables.
- Which side is right: line 16 and the register. Technical.
- Smallest correction: `are in `authoritative-schema.md`: 71 tables.` → `are in `authoritative-schema.md`.`

### scaffold-spec — AudioDisplayComponent missing
- Kind: missing
- Severity: medium
- Evidence: std/scaffold-spec.md:290 "The eleven shared custom components"; its tree (212-222) lists ten. matrix:38 has `AudioDisplayComponent`.
- Which side is right: matrix (single home of the component list). Technical.
- Smallest correction: `│   ├── VideoDisplayComponent/` → `│   ├── VideoDisplayComponent/` followed by a line `│   ├── AudioDisplayComponent/`

### capacity-and-plan-tiers — two empty sections
- Kind: missing
- Severity: medium
- Evidence: std/capacity-and-plan-tiers.md:26 "## Typical Client" and 45 "## Planned High-Traffic Events" have no text; line 8 promises "A typical client's use against the limits".
- Which side is right: BRD AC-7 holds the typical figure; nothing records planned events. Technical.
- Smallest correction: `## Typical Client` → `## Typical Client` followed by `A typical client stores about 100 MB of data a year within 1 GiB of container memory and 3 database connections.`; delete the heading `## Planned High-Traffic Events`

### software-requirements-specification, product-requirements-document, business-requirements-document — outside services and interfaces incomplete
- Kind: missing
- Severity: medium
- Evidence: PRD:196 "Stripe, Amazon SES, Cloudflare R2 and DNS, Groq"; SRS:181-182 (no Polly, Google Calendar, WhatsApp, SMS or webchat interface); BRD:63, 146, 148 (no Amazon Polly). Decision 21 and concept:485 (Polly, paid by Mybizz); f-031.2, f-044, f-046, f-047 in the register.
- Which side is right: decisions, concept, register. Technical.
- Smallest correction:
  - (PRD) `Stripe, Amazon SES, Cloudflare R2 and DNS, Groq (` → `Stripe, Amazon SES, Cloudflare R2 and DNS, Groq, Amazon Polly, Google Calendar and the client's WhatsApp and SMS connections (`
  - (SRS) `Stripe, Amazon SES, SNS and S3, Cloudflare R2, and Mgmt (for Groq, management,` → `Stripe, Amazon SES, SNS and S3, Cloudflare R2, Google Calendar, the client's WhatsApp and SMS connections, and Mgmt (for Groq, Amazon Polly, management,`; `the management endpoints for Mgmt, with the instance's Bearer token.` → `the webchat, WhatsApp and SMS endpoints of f-044, f-046 and f-047; the management endpoints for Mgmt, with the instance's Bearer token.`
  - (BRD) `Amazon Web Services (SES), Cloudflare, Groq` → `Amazon Web Services (SES, Polly), Cloudflare, Groq`; `Groq AI text and speech cost about` → `Groq AI text and speech-to-text and Amazon Polly spoken answers cost about`; `Amazon SES and Groq costs` → `Amazon SES, Amazon Polly and Groq costs`

---

## LOW

### business-requirements-document — BO-8 promises five languages from launch
- Kind: contradiction
- Severity: low
- Evidence: BRD:48 "from launch: Stripe, five app languages"; BRD:76 and concept:130 "English at launch, the other languages added one at a time".
- Which side is right: concept. Technical.
- Smallest correction: `from launch: Stripe, five app languages, and a fixed price in each market's own currency` → `from launch: Stripe and a fixed price in each market's own currency, with English at launch and French, German, Spanish and Italian added one at a time`

### product-requirements-document — completing a booking always "issues its invoice"
- Kind: wrong
- Severity: low
- Evidence: PRD:130 "completing a booking issues its invoice and review request". SRS:116 and SF/shared-f-032/specification.md:25 (a balance invoice only when a balance is due).
- Which side is right: f-032. Technical.
- Smallest correction: `completing a booking issues its invoice and review request` → `completing a booking issues a Balance Invoice only when a balance is due and queues its review request`

### product-requirements-document — fair-use list omits website images
- Kind: missing
- Severity: low
- Evidence: PRD:154 FR-37 list. G/adr-global/adr-fair-use-limits.md point 2 and f-029 limit website images to 500.
- Which side is right: ADR. Technical.
- Smallest correction: `AI request rate and data transfer, with warnings` → `AI request rate, website images and data transfer, with warnings`

### software-requirements-specification — SR-38b retention omits the 10-year acceptances
- Kind: wrong
- Severity: low
- Evidence: SRS:140 "2 years for cookies and 7 years for acceptances". SF/shared-f-026/specification.md:61 (10 years for `renewal_terms`, `early_start`, `early_access`).
- Which side is right: f-026 specification. Technical.
- Smallest correction: `kept 2 years for cookies and 7 years for acceptances` → `kept 2 years for cookies, 10 years for the f-037 acceptances and 7 years for other acceptances`

### software-requirements-specification — SR-35a files every DMARC failure in Spam
- Kind: wrong
- Severity: low
- Evidence: SRS:132 "a failed spam or DMARC verdict files it in Spam". SF/shared-f-018/specification.md:28 (DMARC only under a quarantine or reject policy).
- Which side is right: f-018. Technical.
- Smallest correction: `a failed spam or DMARC verdict files it in Spam` → `a failed spam verdict, or a failed DMARC verdict under a quarantine or reject policy, files it in Spam`

### software-requirements-specification — SR-52 memory reported as part of the daily usage report
- Kind: wrong
- Severity: low
- Evidence: SRS:158 "Usage (memory, storage, email volume) is reported to Mgmt daily". arch ref:135 (the instance sends storage and email volume; the provisioning runner reports memory).
- Which side is right: arch ref. Technical.
- Smallest correction: `Usage (memory, storage, email volume) is reported to Mgmt daily;` → `The instance reports usage (storage, email volume) to Mgmt daily and the provisioning runner reports each container's memory use;`

### software-requirements-specification — SR-58 row has an extra empty cell
- Kind: wrong
- Severity: low
- Evidence: SRS:165 `| f-014's acceptance tests | | [CLEAR] |`.
- Which side is right: the five-column header. Technical.
- Smallest correction: `| f-014's acceptance tests | | [CLEAR] |` → `| f-014's acceptance tests | [CLEAR] |`

### custom-component-requirements-matrix — "(12)" over eleven rows
- Kind: wrong
- Severity: low
- Evidence: matrix:33 "(12)"; rows 37-47 are eleven; scaffold-spec:290 "eleven".
- Which side is right: the rows. Technical.
- Smallest correction: `### Shared custom components (12)` → `### Shared custom components (11)`

### custom-component-requirements-matrix — f-029 specification 1.3 linked to scope.md
- Kind: broken-reference
- Severity: low
- Evidence: matrix:72 link is `shared-f-029/scope` followed by "specification 1.3".
- Which side is right: the cited section. Technical.
- Smallest correction: `([[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md) specification 1.3)` → `([[[default:shared-features/shared-f-029/specification]]](C:/dev/project-library-global/shared-features/shared-f-029/specification.md) 1.3)`

### custom-component-requirements-matrix — AI helper on a "proposal editor" that does not exist
- Kind: broken-reference
- Severity: low
- Evidence: matrix:42 "FAQ editor, proposal editor, QuoteEditorForm"; no proposal editor exists in any feature, scaffold-spec or DESIGN. SF/shared-f-038/specification.md 1.3 puts the product description assist on the product editor, which is absent.
- Which side is right: feature folders. Technical.
- Smallest correction: `FAQ editor, proposal editor, QuoteEditorForm` → `FAQ editor, product editor, QuoteEditorForm`

### custom-component-requirements-matrix — Share panel on the public blog list
- Kind: wrong
- Severity: low
- Evidence: matrix:46 "BlogEditorForm, BlogListForm". scaffold-spec:165 `BlogListForm` is the public listing, 172 `BlogAdminListForm` carries Share; SF/shared-f-030/specification.md:14, 17.
- Which side is right: scaffold-spec and f-030. Technical.
- Smallest correction: `BlogEditorForm, BlogListForm |` → `BlogEditorForm, BlogAdminListForm |`

### scaffold-spec — Python packages incomplete
- Kind: missing
- Severity: low
- Evidence: scaffold:443 "`requirements.txt` (`boto3`)". arch ref:91 `pyotp`, `reportlab`.
- Which side is right: arch ref. Technical.
- Smallest correction: `packages in each app's `requirements.txt` (`boto3`)` → `packages in each app's `requirements.txt` (`pyotp`, `reportlab`, `boto3`)`

### scaffold-spec — screen requirements said to be in `ui\`
- Kind: broken-reference
- Severity: low
- Evidence: scaffold:24 "the screen requirements in `ui\`". spec-ui-standards.md:188 (in the `screens.md` of the feature that owns the form).
- Which side is right: spec-ui-standards. Technical.
- Smallest correction: `and the screen requirements in `ui\`` → `and the screen requirements in each feature's `screens.md``

### scaffold-spec — unfinished entry for `@floating-ui/dom`
- Kind: missing
- Severity: low
- Evidence: scaffold:442 "Its purpose is not recorded. It is checked against the M3 theme's own requirements, then kept with its reason recorded here, or removed."
- Which side is right: a document states only what is. Technical: check the theme's requirement and record it, or remove the script.
- Smallest correction (after that check): `Its purpose is not recorded. It is checked against the M3 theme's own requirements, then kept with its reason recorded here, or removed.` → the recorded reason

### scaffold-spec — Settings forms without data bindings
- Kind: contradiction
- Severity: low
- Evidence: scaffold:318 "Settings forms that read and write through their own server calls use no data bindings." spec-ui-standards.md:148 "An input that edits data is bound with a writeback binding".
- Which side is right: spec-ui-standards. Technical.
- Smallest correction: delete the line `- Settings forms that read and write through their own server calls use no data bindings.`

---

## Documents read in full (findings that touch each)

- business-requirements-document.md: 7
- product-requirements-document.md: 12
- software-requirements-specification.md: 18
- custom-component-requirements-matrix.md: 6
- capacity-and-plan-tiers.md: 1
- scaffold-spec.md: 13
- README.md: 1

(A finding covering several documents is counted under each.)
