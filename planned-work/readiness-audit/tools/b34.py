from ed import *
L=PL('mb-3-cs'); S=L+'docs-standard-local/'
SC=S+'scaffold-spec.md'; BR=S+'business-requirements-document.md'; PR=S+'product-requirements-document.md'
SR=S+'software-requirements-specification.md'; CM=S+'custom-component-requirements-matrix.md'
CP=S+'capacity-and-plan-tiers.md'; RD=S+'README.md'; IA=S+'integration-architecture.md'; CS=S+'client-storage.md'
GC=S+'globals-contract.md'; OB=S+'observability-requirements.md'; DP=S+'deployment-procedures.md'; BK=S+'backup-and-recovery.md'
TS=L+'specifications-local/spec-test-specification.md'; CAL=L+'specifications-local/spec-calendar-feature.md'
POL=L+'policy-local/pol-development.md'; A1=L+'adr-local/adr-blank-client-template.md'; A2=L+'adr-local/adr-schema-scope-reduction.md'
E=[]
def e(p,o,n): E.append((p,o,n))
def after(p,line,*rows): E.append((p,line+'\n',line+'\n'+''.join(r+'\n' for r in rows)))

# --- scaffold-spec
e(SC,"- A form is a folder holding `form_template.yaml` and `__init__.py`. `form_template.yaml` is changed only in the Anvil editor, never by an agent.",
 "- A form is a folder holding `form_template.html` and `__init__.py`. Every form template is HTML; no form template is written in YAML (`spec-ui-standards`).")
e(SC,"the screen requirements in `ui\\`","the screen requirements in each feature's `screens.md`")
e(SC,"├── orders/                        f-055","├── orders/                        f-040, f-041, f-055")
after(SC,"│   └── HelpForm/                  problem or feedback, replies from Mgmt",
 "│","├── products/                      f-038","├── inventory/                     f-039","├── storefront/                    f-038",
 "├── knowledge/                     f-043","├── webchat/                       f-044, f-045",
 "├── queue/                         f-049: the action queue")
after(SC,"│   ├── VideoDisplayComponent/","│   ├── AudioDisplayComponent/")
after(SC,"├── server_support/       help_service",
 "├── server_selling/       f-038 to f-041","├── server_knowledge/     f-043","├── server_webchat/       f-044, f-045",
 "├── server_channels/      f-046, f-047","├── server_pipeline/      f-048, f-049")
e(SC,"are in `authoritative-schema.md`: 71 tables.","are in `authoritative-schema.md` and the schema of each feature Mybizz-CS applies.")
e(SC,"- Every function returns `{'success': True, 'data': result}` or `{'success': False, 'error': message}`.",
 "- A function returns its result; a refused call raises its error code, as each feature's specification names it.")
e(SC,"- Settings forms that read and write through their own server calls use no data bindings.",
 "- Settings forms read and write through their own server calls; their inputs are still bound with writeback bindings.")
after(SC,"| Sales & Operations → Orders | `orders.OrderListForm` | every team member |",
 "| Sales & Operations → New order | the counter screen, `orders/` (f-040 specification 1.3) | every team member |",
 "| Sales & Operations → Work orders | the work order list, `orders/` (f-055) | every team member |",
 "| Sales & Operations → Collections | the collections screen, `orders/` (f-041 specification 1.1) | every team member |",
 "| Sales & Operations → Products | the product screens, `products/` (f-038) | every team member |")
e(SC,"| Sales & Operations → Quotes | `sales.QuoteListForm` | Owner, Manager, Admin |","| Sales & Operations → Quotes | `sales.QuoteListForm` | every team member |")
after(SC,"| Customers & Marketing → Segments | `crm.SegmentManagerForm` | when `marketing_enabled` |",
 "| Customers & Marketing → Capture forms | `crm.LeadCaptureForm` | Owner, Manager |",
 "| Customers & Marketing → Knowledge | the knowledge screens, `knowledge/` (f-043) | every team member |")
after(SC,"| Finance & Reports → Payments | `invoices.PaymentListForm` | every team member |",
 "| Finance & Reports → Disputes | the disputes screen (f-036) | Owner, Manager |")
e(SC,"| Finance & Reports → Expenses | `accounts.ExpenseListForm` | Owner, Manager |","| Finance & Reports → Expenses | `accounts.ExpenseListForm` | Owner, Manager, Admin |")
after(SC,"| My Packages | `portal.MyPackagesForm` |","| My Orders | the f-040 portal section `orders` (f-040 specification 1.5) |")
after(SC,"| My Reviews | `portal.MyReviewsForm` |","| Withdraw (clients with EU consumers) | the f-037 portal section `withdraw` (f-037 specification 1.6) |")
after(SC,"| `/whatsup` | `ai.WhatsUpForm` (signed-in team members only) |",
 "| `/reviews`, `/p/:slug` | the f-027 pages (f-027 specification 1.1) |",
 "| `/shop`, `/shop/:handle`, `/shop/c/:handle`, `/shop/collection/:handle` | the f-038 catalogue pages (f-038 specification 1.3) |",
 "| `/booking/:token`, `/services/:slug/sessions` | the f-031 pages (f-031 specification) |",
 "| `/portal/access` | the f-025 page (f-025 specification 1.1) |",
 "| `/pay/:token` | the f-032 pay page |",
 "| `/withdraw` | the f-037 page (f-037 specification 1.6) |",
 "| `/download/:token` | the f-041 download page (f-041 specification 1.3) |",
 "| `/blog/category/:slug`, `/blog/tag/:tag` | `blog.BlogListForm` |")
e(SC,"The HTTP endpoints `/_/api/email/inbound`, `/_/api/email/events`, `/_/api/email/unsubscribe` and `/_/api/blog-image/{slug}` are served by the server modules above.",
 "The HTTP endpoints `/_/api/email/inbound`, `/_/api/email/events`, `/_/api/email/unsubscribe`, `/_/api/blog-image/{slug}`, `/blog/feed.xml`, `/_/api/webhooks/stripe`, `/_/api/embed.js`, `/_/embed/form`, `/_/embed/chat` and the inbound endpoints of f-044, f-046 and f-047 are served by the server modules above.")
e(SC,"- **Native libraries:** `anvil.yaml` loads `@floating-ui/dom@1` from `cdn.jsdelivr.net` in `head_html`. Its purpose is not recorded. It is checked against the M3 theme's own requirements, then kept with its reason recorded here, or removed. No other external script is loaded.",
 "- **Native libraries:** `m3-custom-theme` loads its own copy of Floating UI, so the application's `anvil.yaml` loads no external script.")
e(SC,"packages in each app's `requirements.txt` (`boto3`)","packages in each app's `requirements.txt` (`pyotp`, `reportlab`, `boto3`)")

# --- software requirements
e(SR,"Code scan of every `form_template.yaml`; test with a phrase removed","Code scan of every `form_template.html`; test with a phrase removed")
e(SR,"Seeded clauses can be edited and switched off but not deleted; publishing regenerates the public page immediately",
 "Every clause, suggested or the client's own, can be edited, switched off, reordered or deleted; publishing regenerates the public page immediately")
e(SR,"`get_available_slots` returns only","`get_free_times` returns only")
e(SR,"`confirm_booking` re-checks","`create_booking` re-checks")
e(SR,"(`get_booking_context`, `get_available_slots`, `confirm_booking`)","(load the service, its practitioners and intake form; `get_free_times`; `create_booking`)")
e(SR,"Onboarding saves after each step in `business_profile.onboarding_status`; reopening goes to the next unfinished step; steps 5 and 6 cannot be passed until confirmed",
 "Onboarding saves each step's state in `onboarding_steps`; reopening goes to the first step not done or skipped; only a step marked skippable can be skipped")
e(SR,"An order's status moves only ordered → in progress → delivered; each change emails the customer",
 "A work order's status moves ordered → in progress → delivered; it may be cancelled before delivery, and a delivered work order may be reopened to in progress; each change emails the customer")
e(SR,"A Stripe webhook (the eight canonical events)","A Stripe webhook (the events of `stripe-config` section 4.1)")
e(SR,"The heartbeat carries the client database's size and the month's AI and voice spend;",
 "The heartbeat carries the client database's size, and Mgmt's AI and voice gateway counts the month's AI and voice spend;")
e(SR,"The 37 features of","The 53 features of")
e(SR,"Assists 9 and 10 and voice tier 5 run","The customer sentiment summary, booking insights, availability insights and voice tier 5 run")
e(SR,"high contrast (WCAG 2.1 AA)","high contrast (WCAG 2.2 AA)")
e(SR,"- Agents never read or write `.env`, never write `anvil.yaml`, and never commit.","- Agents never read or write `.env` and never commit.")
e(SR,"in one call and enrols the contact in the welcome sequence","in one call and, where the form names a sequence and the visitor ticked marketing consent, enrols the contact in it")
e(SR,"rows older than 30 days move nightly to `consents/{document}/{year}/{month}/`, kept 2 years for cookies and 7 years for acceptances",
 "rows older than 30 days move nightly to `consents/{policy_key}/{year}/{month}/`, kept 2 years for cookies, 10 years for the f-037 acceptances and 7 years for other acceptances")
e(SR,"a failed spam or DMARC verdict files it in Spam","a failed spam verdict, or a failed DMARC verdict under a quarantine or reject policy, files it in Spam")
e(SR,"Usage (memory, storage, email volume) is reported to Mgmt daily;",
 "The instance reports usage (storage, email volume) to Mgmt daily and the provisioning runner reports each container's memory use;")
e(SR,"| f-014's acceptance tests | | [CLEAR] |","| f-014's acceptance tests | [CLEAR] |")
e(SR,"Stripe, Amazon SES, SNS and S3, Cloudflare R2, and Mgmt (for Groq, management,",
 "Stripe, Amazon SES, SNS and S3, Cloudflare R2, Google Calendar, the client's WhatsApp and SMS connections, and Mgmt (for Groq, Amazon Polly, management,")
e(SR,"response envelope `{'success', 'data' | 'error'}`","a refused call raises its error code")
e(SR,"Every functional requirement FR-01 to FR-40 of the PRD","Every functional requirement FR-01 to FR-44 of the PRD")
e(SR,"\nEvery functional requirement FR-01 to FR-44","| SR-67 | As f-019, f-033, f-036 and f-037 set out | FR-41, FR-42 | Each feature's acceptance tests | [CLEAR] |\n| SR-68 | As f-038 to f-041 and f-043 to f-049 set out | FR-43, FR-44 | Each feature's acceptance tests | [CLEAR] |\n\nEvery functional requirement FR-01 to FR-44")

# --- business requirements
e(BR,"- Product catalogue, shopping cart, inventory, shipping.","- A shopping cart, and shipping or courier delivery of goods (Mybizz-Ecom).")
e(BR,"- A knowledge base, events management.","- A knowledge base built from documents or websites (f-043 holds approved FAQs and saved replies only), events management.")
e(BR,"All 37 features of concept section 7, including AI assistance with all ten assists,","All 53 features of concept section 7, including AI assistance with all twelve assists,")
e(BR,"Businesses trying the demo apps","Businesses trying the demo app")
e(BR,"- Two demo apps for prospects (f-014).","- One demo app for prospects, `demo-cs.mybizz.live` (f-014).")
e(BR,"in two demo apps that reset every night","in a demo app that resets every night")
e(BR,"the demo apps before purchase","the demo app before purchase")
e(BR,"from launch: Stripe, five app languages, and a fixed price in each market's own currency",
 "from launch: Stripe and a fixed price in each market's own currency, with English at launch and French, German, Spanish and Italian added one at a time")
e(BR,"Amazon Web Services (SES), Cloudflare, Groq","Amazon Web Services (SES, Polly), Cloudflare, Groq")
e(BR,"Groq AI text and speech cost about","Groq AI text and speech-to-text and Amazon Polly spoken answers cost about")
e(BR,"Amazon SES and Groq costs","Amazon SES, Amazon Polly and Groq costs")
e(BR,"\nEvery objective BO-1 to BO-8 is satisfied","| BR-31 | A client sells physical and digital products online for collection or download and at the counter, with stock counted per location | BO-1 | Must | [CLEAR] |\n| BR-32 | A client answers enquiries from webchat, WhatsApp, SMS and email in one place, with AI-drafted replies approved as the client's approval mode sets | BO-1 | Must | [CLEAR] |\n\nEvery objective BO-1 to BO-8 is satisfied")

# --- product requirements
e(PR,"- Retail commerce: catalogue, cart, inventory, shipping. `[CLEAR]`","- A shopping cart, and shipping or courier delivery of goods (Mybizz-Ecom). `[CLEAR]`")
e(PR,"and offers prospects two demo apps.","and offers prospects a demo app.")
e(PR,"Try the product in the demo apps before paying","Try the product in the demo app before paying")
e(PR,"completing a booking issues its invoice and review request","completing a booking issues a Balance Invoice only when a balance is due and queues its review request")
e(PR,"f-055 Orders for delivered work: ordered → in progress → delivered, files and message, email at each change",
 "f-055 Orders for delivered work: ordered → in progress → delivered, cancellation before delivery and reopening, files and message, email at each change")
e(PR,"in one call, and enrols the contact in the welcome sequence","in one call, and, where the form names a sequence and the visitor ticked marketing consent, enrols the contact in it")
e(PR,"My Dashboard, My Bookings, My Packages, My Quotes, My Invoices, My Reviews, Account |",
 "My Dashboard, My Bookings, My Packages, My Orders, My Quotes, My Invoices, My Reviews, Withdraw (clients with EU consumers), Account |")
e(PR,"ten assists, context preselection","twelve assists, context preselection")
if 'assists 9 and 10 give results' in open(PR,encoding='utf-8').read():
    e(PR,"assists 9 and 10 give results","the customer sentiment summary, booking insights and availability insights give results")
e(PR,"AI request rate and data transfer, with warnings","AI request rate, website images and data transfer, with warnings")
e(PR,"shared-f-013/scope.md) | | [CLEAR] |\n","shared-f-013/scope.md) | US-44, US-45 | f-013's acceptance tests pass | [CLEAR] |\n"
 "| FR-41 | f-019 Marketing email, f-033 Tax by Stripe Tax Basic and f-036 Stripe disputes, as each feature's scope sets out | US-13, US-19 | Each feature's acceptance tests pass | [CLEAR] |\n"
 "| FR-42 | f-037 Consumer protection rule sets, as its scope sets out | US-23 | f-037's acceptance tests pass | [CLEAR] |\n"
 "| FR-43 | f-038 Catalogue of products, f-039 Stock, f-040 Orders and counter sales, f-041 Collection and digital downloads, as each feature's scope sets out | US-46 | Each feature's acceptance tests pass | [CLEAR] |\n"
 "| FR-44 | f-043 to f-049 front desk: knowledge, webchat and its voice, WhatsApp, SMS, enquiry handling, approval and action queue, as each feature's scope sets out | US-47 | Each feature's acceptance tests pass | [CLEAR] |\n")
after(PR,"| US-45 | As an annual client, I want ready-made material to share my referral link, so that I earn months off my renewal with little effort | UF-46 | Must | [CLEAR] |",
 "| US-46 | As an Owner, I want to sell physical and digital products online and at the counter, with stock, collection and downloads, so that every sale of the business is in one place | — | Must | [CLEAR] |",
 "| US-47 | As an Owner, I want webchat, WhatsApp, SMS and email enquiries in one place with replies drafted for approval, so that no enquiry goes unanswered | UF-19 | Must | [CLEAR] |")
e(PR,"Every user story US-1 to US-45 is satisfied","Every user story US-1 to US-47 is satisfied")
e(PR,"WCAG 2.1 AA in every palette","WCAG 2.2 AA in every palette")
e(PR,"Stripe, Amazon SES, Cloudflare R2 and DNS, Groq (","Stripe, Amazon SES, Cloudflare R2 and DNS, Groq, Amazon Polly, Google Calendar and the client's WhatsApp and SMS connections (")

# --- component matrix
e(CM,"### Shared custom components (12)","### Shared custom components (11)")
e(CM,"| VideoDisplayComponent | f-029, f-006 | HomePage, services page, ServiceViewerForm, blog posts, HelpTooltipComponent | 5 |",
 "| VideoDisplayComponent | f-029 | HomePage, services page, ServiceViewerForm, blog posts | 4 |")
e(CM,"| Process-flow help video | `media.mybizz.live`, one file per language | Mybizz |",
 "| Help videos | Not this component: f-006's own player (f-006 rule 9) | Mybizz |")
e(CM,"(C:/dev/project-library-global/shared-features/shared-f-029/scope.md) specification 1.3)",
 "(C:/dev/project-library-global/shared-features/shared-f-029/scope.md), and its specification 1.3)")
e(CM,"FAQ editor, proposal editor, QuoteEditorForm","FAQ editor, product editor, QuoteEditorForm")
e(CM,"| BlogEditorForm, BlogListForm |","| BlogEditorForm, BlogAdminListForm |")

# --- capacity, README
e(CP,"## Typical Client\n","## Typical Client\n\nA typical client stores about 100 MB of data a year within 1 GiB of container memory and 3 database connections.\n")
e(RD,"| `authoritative-schema.md` | Every data table and column |",
 "| `project-library-global/docs-platform/authoritative-schema.md` | Every data table and column (held in `project-library-global`) |")

# --- integration architecture, client storage
e(IA,"| Mybizz; one SES tenant per client | Client's Vault (scoped keys); Mgmt (account access) |","| Mybizz; one SES tenant per client | Client's settings file, as platform credentials (scoped keys); Mgmt (account access) |")
e(IA,"Mybizz is a member with R2 access | Client's Vault |","Mybizz is a member with R2 access | Client's settings file, as platform credentials |")
after(IA,"| Google Maps embed | Optional map (f-027) | Client | none (embed address in `business_profile`) |",
 "| Google Calendar | Busy-time sync per team member (f-031.2) | Mybizz (one OAuth client); each team member's own calendar | OAuth client: settings file; each member's refresh token: client's Vault |",
 "| WhatsApp Business Platform | The WhatsApp channel (f-046) | Client, who pays Meta | Client's Vault |",
 "| SMSGate | Texts through the client's own Android phone (f-047) | Client | Client's Vault |")
e(IA,"Mgmt writes them into the instance's Vault through the management endpoints at provisioning, and keeps no copy.",
 "Mgmt writes them into the client's settings file as platform credentials (f-002).")
e(IA,"the release and migration backups are kept for 30 days","a pre-release copy is deleted once its 7-day lock ends")
e(IA,"| History records | `history/{table}/` | When the history is created | current state only |",
 "| History rows | `history/{table}/{year}/{month}/` | Nightly, by the storage run | the rows still within the table's period |")
e(IA,"`consents/{document}/{year}/{month}/`","`consents/{policy_key}/{year}/{month}/`")
e(IA,"cookie files deleted after 2 years, acceptance files after 7 years |","cookie files deleted after 2 years, acceptance files after 7 years, and after 10 years for the acceptances of f-037's keys |")
e(IA,"and sets `processed`. A duplicate delivery","and sets the row's `status` to `processed`. A duplicate delivery")
e(IA,"| Apply an SES event (bounce, complaint, open, click) |","| Apply an SES event (delivery, bounce, complaint, click) |")
e(IA,"### Payment options (f-031, f-055, f-032)\n","### Payment options (f-031, f-055, f-032)\n\nA delivered-work order (f-055) is paid in full at ordering; the options other than paying in full are for bookings.\n")
e(IA,"- A customer booking from another time zone sees the times in the business's time zone, labelled with it.",
 "- The public booking page shows times in the visitor's own time zone, named, with a switch to the business's; in-person meetings show the business's time zone (f-031 specification 1.2).")
e(CS,"Each client's own Cloudflare R2 buckets, in a Cloudflare account","Each client's own Cloudflare R2 bucket, in a Cloudflare account")
e(CS,"The bucket credentials are in the client's Vault.","The bucket credentials are platform credentials in the client's settings file (f-002).")

# --- globals contract
e(GC,"`app_tables.orders` row or `None`","`app_tables.sales_orders` row or `None`")
e(GC,"the response of `get_booking_context`","the service, its practitioners and its intake form, loaded once (`DESIGN.md` Booking Design)")
e(GC,"reserves it at `confirm_booking`.","reserves it at `create_booking`.")
e(GC,"`confirm_booking` re-checks","`create_booking` re-checks")
e(GC,"`attachments` (list of media), `payment_option` (`full`, `deposit`, `invoice`) |","`attachments` (list of media) |")
e(GC,"`comments_enabled` (all `bool`)","`enable_comments` (all `bool`)")

# --- observability, backup
e(OB,"- Contents: instance status, release version, schema fingerprint, background task status, error count since the last heartbeat, last error, queued retries.",
 "- Contents: release version, schema fingerprint, errors and task failures in the last 15 minutes, the background tasks running, database size, last team sign-in, events waiting and dropped, account state (f-012 specification 1.5).")
e(OB,"- Every heartbeat also carries the client database's size and the client's AI and voice spend for the month.",
 "- AI and voice spend is counted by Mgmt's AI and voice gateway, not sent by the instance.")
e(OB,"| `webhook_log` rows | 90 days | Deleted; the payloads stay in R2 |","| `webhook_log` rows | 30 days | Moved to the client's R2 bucket nightly (f-008), kept 10 years |")
e(OB,"| Webhook payloads | — (never in the tables) | R2, for the life of the client |","| Webhook payloads | — (never in the tables) | R2, for 10 years |")
e(OB,"Retention clean-up runs with the nightly audit archive task.","Retention clean-up runs with the nightly storage run (f-008).")
e(BK,"The client's files, archived rows and email bodies already live in its R2 bucket and are not copied again.",
 "Archived rows, email bodies and files already held in the bucket are not copied again. Each nightly copy includes the media files of the tables' media columns, except the media library's images.")

# --- test specification
e(TS,"(`get_booking_context`)","(the service, its practitioners and intake form)")
e(TS,"(from Call 2 `get_available_slots`)","(from Call 2 `get_free_times`)")
e(TS,"Call 3 (`confirm_booking`) processes payment and creates booking","Call 3 (`create_booking`) creates the booking as `pending` and opens Stripe Checkout in the page; the payment webhook confirms it")
e(TS,"`get_available_slots()` takes longer","`get_free_times()` takes longer")
e(TS,"- `webhook_log` row has `processed=True` and no `error_message`","- `webhook_log` row has `status` `processed` and no `error_message`")
e(TS,"- `webhook_log` row created with `processed=False`","- `webhook_log` row created with `status` `received`")
e(TS,"- Failed contact retried on next hourly run","- Failed contact retried on a later run of the 15-minute send task")
e(TS,"- Error logged in `health_log` with status `\"unhealthy\"`","- An error code is logged in `error_log`")
e(TS,"- Existing contact updated (not rejected)","- Existing contact kept (not rejected); only its empty fields are filled")
e(TS,"- Name discrepancy logged for manual review","- The different name is recorded on the timeline as `update_suggested`")
e(TS,"holds the address with scope `all`","holds the address with its reason")
e(TS,"| ContactViewerForm | ✅ | ✅ | ✅ | ❌ | ❌ |","| ContactViewerForm | ✅ | ✅ | ✅ | ✅ (own only) | ❌ |")
e(TS,"| InvoiceListForm | ✅ | ✅ | ❌ | ❌ | ❌ |","| InvoiceListForm | ✅ | ✅ | ✅ | ❌ | ❌ |")
e(TS,"| QuoteEditorForm | ✅ | ✅ | ✅ | ❌ | ❌ |","| QuoteEditorForm | ✅ | ✅ | ✅ | ✅ (own leads) | ❌ |")
e(TS,"| ExpenseEditorForm | ✅ | ✅ | ❌ | ❌ | ❌ |","| ExpenseEditorForm | ✅ | ✅ | ✅ | ❌ | ❌ |")
e(TS,"Every server function must have an RBAC decorator.","Every server function carries f-001's access decorator, or is on the public list (test ST-02).")
e(TS,"@authenticated_endpoint(roles=['Owner', 'Manager', 'Admin'])","@require_role('owner', 'manager', 'admin')")
e(TS,"**Test:** Grep all server functions in `server_*/` for `@authenticated_endpoint` or equivalent\ndecorator. Any function without one is a bug.",
 "**Test:** Grep all server functions in `server_*/` for `@require_role` or `@require_permission`.\nA function without one is a bug unless its feature specification gives it to Anyone.")
e(TS,"Send heartbeats with a database size of 1.1 GiB, then 2.1 GiB, and AI spend of £5.70, then £16.90",
 "Send heartbeats with a database size of 1.1 GiB, then 2.1 GiB; count AI spend of £5.70, then £16.90, at Mgmt's AI and voice gateway")
e(TS,"a Manager does not see the tab | BR-10 |","a Manager does not see the tab (BR-10) |")
e(TS,"*Test Specification (Canonical) v2.0 — consolidated from test-specifications.md into\nspec-testing.md. testing-standards.md's content is superseded by testing-methodology-standards.md\n(Standards Library) and is not duplicated here.*",
 "*End of file — Test Specification*")
G_TM=G+'specifications-global/spec-testing-methodology-standards.md'
e(G_TM,"@authenticated_endpoint(roles=['Owner', 'Manager', 'Admin'])","@require_role('owner', 'manager', 'admin')")

# --- calendar specification
e(CAL,"All times are stored in UTC and shown in the signed-in user's time zone.","All times are stored in UTC and shown in the business's time zone (`business_profile.timezone`).")
e(CAL,"- Times display in the user's time zone.","- Times display in the business's time zone.")
e(CAL,"    │   └── dd_resource (DropdownMenu)               \"All resources\" + each room/equipment; hidden when the client has no resources\n",
 "    │   ├── dd_resource (DropdownMenu)               \"All resources\" + each room/equipment; hidden when the client has no resources\n    │   └── cb_show_cancelled (Checkbox)             \"Show cancelled\"\n")
e(CAL,"show_cancelled=self.show_cancelled,","show_cancelled=self.cb_show_cancelled.checked,")
e(CAL,"- `DropdownMenu` (`dd_`) for filters, `DatePicker` (`dp_`) for go-to-date","- `DropdownMenu` (`dd_`) for filters, `DatePicker` (`dp_`) for go-to-date\n- `Checkbox` (`cb_`) for the show-cancelled filter")
e(CAL,"# bookings.payment_status (authoritative-schema.md)","# bookings.payment_status (shared-f-031 schema.md)")

# --- policy, local records
e(POL,"used for two jobs: wiring","used for one job: wiring")
e(POL,", and preparing schema changes from `schema-migration-log.md` (Step 17). The agent cannot apply a schema change; the developer applies every schema change in the Data Tables view through **Resolve**.",
 ". Claude Code writes every schema change into `anvil.yaml` with the `anvil-yaml` skill (Step 17), and the developer applies it in the Data Tables view through **Resolve**.")
e(A1,"defines the full schema of `authoritative-schema.md`, from which","defines every table Mybizz-CS applies (`mb-3-cs-architecture-reference.md` section 2), from which")
e(A1,"| The table definitions of `authoritative-schema.md` | Yes |","| The table definitions of every Mybizz-CS table (reference section 2) | Yes |")
e(A2,"Providers are not resources: a provider is a user with `is_provider` set, linked as `provider_id`","Practitioners are not resources: a practitioner is a user with `is_practitioner` set, linked as `practitioner_id`")

# --- Anvil agent note and demo email (seen outside the group)
AG=G+'anvil-docs/ai-agent/anvil-ai-agent.md'
e(AG,"| Building each form from its approved wireframe, screen HTML and screen PNG | Step 29 | One form per conversation; the agent is told not to touch other forms, server modules or the schema |\n| Preparing schema changes from a project's `schema-migration-log.md` | Step 17 | One group of tables per conversation; the developer applies every change through **Resolve**; renames are done by hand |\n",
 "| Wiring each form to its server functions, as its spec sheet states | `mo-ui-production` section 4 | The agent fills the empty event handlers only; it is told not to touch the UI, server modules or the schema |\n\nThe agent builds no form and prepares no schema change: `mb-form-builder` builds forms, and Claude writes schema changes into `anvil.yaml`.\n")
F18=G+'shared-features/shared-f-018/specification.md'
e(F18,"| 6 | Demo mode and the email has no demo user behind it, or goes to another address, except the sign-in code of `request_demo_code` (f-014) | `demo` |",
 "| 6 | Demo mode and the email has no demo user behind it, except the sign-in code of `request_demo_code` (f-014). An email with a demo user behind it goes to that user's proved address in place of the recipient's | `demo` |")

apply(E)
