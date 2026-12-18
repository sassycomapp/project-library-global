---
title: "scoping-operation"
updated: "2026-12-18"
doc-id: "mb-46d1a85b"
---
# Scoping operation

The one record of the Mybizz scoping operation: what it is for, its stages, the status of every stage and feature, open issues, deviations and the next action. A Claude Code session that resumes the operation reads this file first, then the documents it names. It is updated as work is done, never afterwards.

- **Why it waits:** it is in progress; each stage waits on the one before it.
- **Released by:** each stage's done test below.

## 1. Objective

Every product and every feature of the Mybizz suite is scoped to [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) and [[[default:docs-standard-global/docstd-feature-scoping]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-scoping.md), so each product can be built through PDLF from complete, consistent designs. This covers stages 1 to 3 of [[[default:project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/project-suite-scope/mybizz-suite-design.md) section 3. The fixed rules of the suite are in [[[default:project-suite-scope/mybizz-suite-redesign-brief]]](C:/dev/project-library-global/project-suite-scope/mybizz-suite-redesign-brief.md); feature numbers and which product uses which feature are in [[[default:project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/project-suite-scope/mybizz-feature-register.md).

## 2. How the operation runs

1. One product or one feature per change list; a session works through features in order and hands over to a fresh session when its conversation grows long.
2. Changes to this file (status, issues, handover) need no approval; they are reported to David at the end of each session.
3. Every content change is approved once per unit of work (one product or one feature), as one change list naming every file and change. From stage 3, the checking session `Feature scoping information organization` approves it by session message after checking it against the files (decision 23); David approves only questions of intent.
4. Before any conflict or question goes to David, it is researched: GBrain `query` and `search` across all sources, then the canonical files they point to, the suite decisions and the suite corrections. Every technical point, and every point the documents already settle, is decided by Claude and stated in the change list. A question that reaches David states what was searched, what was found, and why the documents do not settle it; a question without that evidence breaks this rule. Questions of intent go to David in batches, each with Claude's recommended answer. Answers are recorded in [[[default:project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/project-suite-scope/mybizz-suite-decisions.md), never here.
5. Section 7 is rewritten after every written feature. David runs `commit-all.sh` when the working session asks: after every three to five written features, or at a safe stopping point.

## 3. Stages

| Stage | Work | Done when | Status |
|---|---|---|---|
| 0 | Foundations: the feature organisation standard, the register, feature folders, schema split, names, screens and tickets in PDLF; this record; the scoping procedure and `plan-feature` | The scoping procedure and `plan-feature` are approved and in place | done 2026-12-16 |
| 1 | Each product rescoped, in this order: `mb-3-cs`, `mb-1-fda`, `mb-2-subs`, `mb-4-ecom` | For each product: its concept holds only facts about the product as a whole and matches the suite design; business content is in `data-mybizz-mgt` (learning L11); its register column is checked by Claude against the suite design and the product's concept, with any question of intent put to David; the material of any PDLF run made before the feature organisation standard is retired to Git history (schema scope files, per-form screens, tickets, step outputs), with the commit that holds it recorded; descriptions of shared features in its living documents carry the new numbers and stay until stage 3 replaces them (open issue 1) | done 2026-12-17 |
| 2 | `mb-5-mgmt` scoped, including how it works with each product | Its concept and features are scoped; its features are in the register with their own numbers and a Mgmt column; every global feature that serves Mgmt names what Mgmt needs from it | done 2026-12-17 |
| 3 | Every shared feature designed once (f-001 to f-049), in register order unless a dependency says otherwise | Every shared feature passes the done test of [[[default:docs-standard-global/docstd-feature-scoping]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-scoping.md); every project document's description of a shared feature is replaced by a pointer or an adaptation; the schema is complete | pending |
| 4 | Every project feature scoped (f-050 to f-081, `mb-5-mgmt` included), one product at a time | Every project feature passes the done test of [[[default:docs-standard-global/docstd-feature-scoping]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-scoping.md) | pending |
| 5 | Consistency check across the four products | Every shared feature is used the same way by every product that uses it, or the difference is an adaptation; every register cell matches the feature folders | pending |

## 4. Product status

| Product | Stage 1 | Stage 4 | Notes |
|---|---|---|---|
| `mb-3-cs` | done 2026-12-16 | pending | The first PDLF run's material is retired to Git history (last commit holding it: `45ac144` in its library), including the three unapplied changes of `schema-migration-log.md`; business content and the three client agreements are in `data-mybizz-mgt\business\mybizz-cs\`; living documents carry the register's numbers; `planned-work\new-pdlf-run.md` holds the new run (decision 15) |
| `mb-1-fda` | done 2026-12-16 | pending | It has no PDLF run; its one earlier material, the schema scope file, was retired in stage 0 (last commit holding it: `0e84ff2` in its library). Mybizz's own legal texts moved to `data-mybizz-mgt\business\mybizz-fda\fda-legal-policies.md`; its concept names every feature in its register column; its f-016 cell is A (adaptation `mb-1-fda-f-016-a`); `planned-work\enter-pdlf.md` waits on stages 3 and 4 |
| `mb-2-subs` | done 2026-12-17 | pending | It has no PDLF run; its one earlier material, the schema scope file, was retired in stage 0 (last commit holding it: `08d587f` in its library). Its concept is aligned with the settled `mb-4-ecom` concept section by section, its own features are a table pointing to their feature folders, and client churn is in `data-mybizz-mgt\business\mybizz-subs\mybizz-subs-business-plan.md`; its register column needed no correction; `planned-work\enter-pdlf.md` waits on stages 3 and 4 |
| `mb-4-ecom` | done 2026-12-17 | pending | It has no PDLF run; its one earlier material, the schema scope file, was retired in stage 0 (last commit holding it: `a81318d` in its library). Its concept points to the register for the shared features it uses, carries the register's names, holds the product's boundaries, and its business measures are in `data-mybizz-mgt\business\mybizz-ecom\mybizz-ecom-business-plan.md`; its f-005 and f-024 cells are A; the empty `ui\` and `adr\` folders are removed; `planned-work\enter-pdlf.md` waits on stages 3 and 4 |
| `mb-5-mgmt` | (stage 2) done 2026-12-17 | pending | It has no PDLF run. Its concept, `docs-local\mb-5-mgmt-concept.md`, sets out Mgmt and how it works with each product; its own features are f-070 to f-081, each with a `scope.md` purpose; its register column is in place, with f-002 and f-006 adapted (decision 22, `mb-5-mgmt-f-006-a`); the 13 global features that serve Mgmt state what Mgmt needs in their `scope.md`; Mybizz's AI and voice keys stay in Mgmt's gateway (f-079); `planned-work\enter-pdlf.md` waits on suite stage 6 |

## 5. Feature status

Status is one of: pending, in progress, scoped (passes the done test), blocked (with the reason in section 6). A folder named here that does not exist yet is created when it first gets content. f-043 to f-049 moved from `mb-1-fda` to the shared features (decision 17); when each is scoped, what is Mybizz-FDA's alone goes to `mb-1-fda-f-nnn-a` and its register cell becomes A.

### 5.1 Shared features (stage 3)

| No. | Feature | Folder | Status |
|---|---|---|---|
| f-001 | Accounts, roles and sign-in | `shared-f-001` | scoped 2026-12-17 |
| f-002 | The Vault | `shared-f-002` | scoped 2026-12-17 |
| f-003 | Registration, onboarding and setup wizard | `shared-f-003` | scoped 2026-12-17 |
| f-004 | Settings hub and business profile | `shared-f-004` | scoped 2026-12-17 |
| f-005 | Dashboard and analytics | `shared-f-005` | scoped 2026-12-17 |
| f-006 | Ease of use, tooltips, help videos and language | `shared-f-006` | scoped 2026-12-17 |
| f-007 | Help button, support tickets and feedback | `shared-f-007` | scoped 2026-12-17 |
| f-008 | Data, backups and history | `shared-f-008` | scoped 2026-12-17 |
| f-009 | Security and compliance | `shared-f-009` | scoped 2026-12-17 |
| f-010 | Design system | `shared-f-010` | scoped 2026-12-17 |
| f-011 | Hosting, with the Enterprise plan for platform applications | `shared-f-011` | scoped 2026-12-17 |
| f-012 | Mybizz management app (`mb-5-mgmt`) looks after the instance | `shared-f-012` | scoped 2026-12-17 |
| f-013 | Plan, billing and referrals | `shared-f-013` | scoped 2026-12-17 |
| f-014 | Demo and trial | `shared-f-014` | scoped 2026-12-18 |
| f-015 | Sample data | `shared-f-015` | scoped 2026-12-18; sample sets hold no campaign figures, or mark them sample, so they count in no figure (f-019 rule 12); sample contacts fire no business event outside demo mode (f-021 specification 1.5) |
| f-016 | CRM | `shared-f-016` | scoped 2026-12-18 |
| f-017 | Sales pipeline, companies and quotes | `shared-f-017` | scoped 2026-12-18 |
| f-018 | Email on Amazon SES | `shared-f-018` | scoped 2026-12-18 |
| f-019 | Marketing email | `shared-f-019` | scoped 2026-12-18 |
| f-020 | Lead capture forms | `shared-f-020` | scoped 2026-12-18 |
| f-021 | Tasks, follow-up and automation | `shared-f-021` | scoped 2026-12-18 |
| f-022 | AI layer and assists | `shared-f-022` | scoped 2026-12-18 |
| f-023 | WhatsUp voice | `shared-f-023` | scoped 2026-12-18 |
| f-024 | Reviews and testimonials | `shared-f-024` | scoped 2026-12-18 |
| f-025 | Customer portal | `shared-f-025` | scoped 2026-12-18 |
| f-026 | Clause Builder, legal acknowledgement and consent records | `shared-f-026` | scoped 2026-12-18 |
| f-027 | Public website | `shared-f-027` | scoped 2026-12-18 |
| f-028 | Landing pages | `shared-f-028` | scoped 2026-12-18 |
| f-029 | Visual and media presentation | `shared-f-029` | scoped 2026-12-18 |
| f-030 | Blog and content | `shared-f-030` | pending; register the `blog_draft` and `social_captions` assists with f-022 `register_assist` (f-022 specification 1.2 step 1); host f-027's EditModeComponent with `blog_posts.content` and register its routes with f-027 `register_public_page` (f-027 specification 1.1 step 3, 1.3 step 1); count post views in f-027's `page_views` by route instead of `blog_posts.view_count`, so views never write the post row (f-027 specification 1.6 step 3); register its image places with f-029 `register_image_place` and choose images from f-029's media library (f-029 specification 1.2 step 2); show post video and audio by address through f-029's VideoDisplayComponent and AudioDisplayComponent (f-029 specification 1.3); drop `blog_posts.video_type`: f-029's components work out the host from the address when shown (f-029 specification 1.3 step 1) |
| f-031 | Booking and scheduling | `shared-f-031` | pending; `service_performance` and `practitioner_performance` are in its schema under f-031.1, written through f-005's summary task; register the last booking date with f-012 `register_usage`; skip and leave out sample rows through `is_sample` (f-015 specification 1.3); call `register_contact_link` and `add_contact_event` (f-016 specification 1.3, 1.4); register `booking_completed` with f-021 `register_event` and fire it with `fire_event`, with the booking's id as the occurrence, in every product with bookings; it starts the post-meeting follow-up draft (f-021 rule 5, specification 1.3); a booking that follows a landing page carries the lead's `source_detail` into the booking's source (f-020 rule 2); register the `service_description` and `booking_insights` assists with f-022 `register_assist` (f-022 specification 1.2 step 1); register with f-023 the schedule voice questions, the booking voice form, the busiest-days and popular-slots insights, and today's bookings in the briefing (f-023 specification 1.4–1.7); fire `booking_completed` with the service name and the team member in `fields`, for f-024's `subject` and `team_member_id` (f-024 specification 1.1); register My Bookings with f-025 `register_portal_section`, with upcoming bookings as its dashboard summary; the booking confirmation email carries "Create your account" while the contact has no Customer account (f-025 specification 1.1 step 1, 1.2); each agreement point calls f-026 `acceptance_box` and `record_acceptance` in the agreement's transaction (f-026 specification 1.4); register the group session booking route with f-027 `register_public_page`, carry the `utm_*` query values onto the booking's lead or contact source, and offer the open group sessions to f-028's Event Registration template (f-028 specification 1.1, 1.3 step 1); drop `services.video_type`: f-029's components work out the host from the address when shown (f-029 specification 1.3 step 1) |
| f-032 | Invoicing and payments | `shared-f-032` | pending; its payment gateway step check (f-003) covers the Stripe connection, settlement currency equal to the system currency, and Stripe Tax on (adr-onboarding-vs-settings-boundary); register its personal data with mode `keep` for 7 years (f-009); in an Enterprise test copy, use only the provider's test-mode keys (f-011); in demo mode use the test keys Mybizz entered once in the demo's Vault (f-014 specification 1.3); skip and leave out sample rows through `is_sample` (f-015 specification 1.3); call `register_contact_link` and `add_contact_event` (f-016 specification 1.3, 1.4); call `record_contact_payment` with each payment and refund; `create_invoice_from_quote`: one invoice from a quote's lines, tax and currency, inside the caller's transaction (f-017 specification 1.3); fire `invoice_overdue` with the invoice's id as the occurrence; `record_contact_payment` fires `payment_received` (f-021 specification 1.3); register the `invoice_message` assist with f-022 `register_assist` (f-022 specification 1.2 step 1); register with f-023 the payments, revenue and outstanding-invoice voice questions, the invoice voice form, the revenue insights, and outstanding invoices in the briefing (f-023 specification 1.4–1.7); register My Invoices with f-025 `register_portal_section` (view, PDF, pay online), with invoices due as its dashboard summary; the payment confirmation email carries "Create your account" while the contact has no Customer account (f-025 specification 1.1 step 1, 1.2); each agreement point calls f-026 `acceptance_box` and `record_acceptance` in the agreement's transaction (f-026 specification 1.4); give f-028's summary the payments recorded on a day for a set of contacts, each with its lead's creation date, so a landing page is credited only within 90 days of the lead (f-028 specification 1.4 step 2) |
| f-033 | Tax by Stripe Tax Basic | `shared-f-033` | pending; register order volume with f-012 `register_usage`; tax calculated for a quote on sending; the calculation must still be valid on acceptance, at most 90 days (f-017 rule 6) |
| f-034 | System and display currencies | `shared-f-034` | pending; the fixed currency factor table for sample amounts (f-015 specification 1.1); the customer currency of a contact or company, used for quotes (f-017 specification 1.3) |
| f-035 | Built-in accounts and accounting exports | `shared-f-035` | pending; skip and leave out sample rows through `is_sample` (f-015 specification 1.3) |
| f-036 | Stripe disputes | `shared-f-036` | pending |
| f-037 | Consumer protection rule sets | `shared-f-037` | pending |
| f-038 | Catalogue of physical and digital products | `shared-f-038` | pending |
| f-039 | Stock | `shared-f-039` | pending |
| f-040 | Orders and counter sales | `shared-f-040` | pending; call `register_contact_link` and `add_contact_event` (f-016 specification 1.3, 1.4); mb-4-ecom registers `order_delivered` with f-021 `register_event` and fires it with `fire_event`, with the order's id as the occurrence (f-021 specification 1.3); register My Orders with f-025 `register_portal_section`; the order confirmation email carries "Create your account" while the contact has no Customer account (f-025 specification 1.1 step 1, 1.2); each agreement point calls f-026 `acceptance_box` and `record_acceptance` in the agreement's transaction (f-026 specification 1.4) |
| f-041 | Collection and digital downloads | `shared-f-041` | pending |
| f-042 | Shipping by Easyship | `shared-f-042` | pending; skip and leave out sample rows through `is_sample` (f-015 specification 1.3) |
| f-043 | Knowledge, FAQs and saved replies | `shared-f-043` | pending; skip and leave out sample rows through `is_sample` (f-015 specification 1.3); register the `faq` assist with f-022 `register_assist` (f-022 specification 1.2 step 1) |
| f-044 | Webchat channel | `shared-f-044` | pending; skip and leave out sample rows through `is_sample` (f-015 specification 1.3); adds its chat bubble through f-020's `/_/api/embed.js`; registers its own webchat embed path for the `frame-ancestors` exception of spec-client-instance-hosting section 3 (f-020 specification 1.1) |
| f-045 | Voice in webchat | `shared-f-045` | pending; webchat voice answers a visitor in the business language, in the client's chosen voice (decision 26); `natural_voice_name` is the voice of the business language; f-048 may refine with the visitor's language; skip and leave out sample rows through `is_sample` (f-015 specification 1.3); uses f-023's voices (f-023 specification 1.8); webchat speaks the business language in the client's chosen voice |
| f-046 | WhatsApp channel | `shared-f-046` | pending; skip and leave out sample rows through `is_sample` (f-015 specification 1.3) |
| f-047 | SMS channel | `shared-f-047` | pending; skip and leave out sample rows through `is_sample` (f-015 specification 1.3) |
| f-048 | Enquiry handling | `shared-f-048` | pending; the AI reply-language rule (the customer's language when one of the five, else English) is held only in mb-1-fda's concept and reference; take it in; register its personal data (f-009); call `is_restricted` before drafting or sending; the embed paths are f-020's (enquiry form) and f-044's (webchat); skip and leave out sample rows through `is_sample` (f-015 specification 1.3); `messages` shown on the contact timeline; `do_not_contact` is absolute, only the single opt-out confirmation on SMS and WhatsApp (f-016 rule 4); a Spam list for forwarded spam, from which a team member releases an email to the front desk; receives forwarded and `feeds_front_desk` email from `process_inbound` and writes `messages.email_message_id`; the Mybizz-FDA bounce action-queue item (f-018 specification 1.2, 1.4); receives each f-020.1 enquiry as a `messages` row with channel `webform`, and classifies it with the AI as every message (f-020 specification 1.2); call f-021 `reset_followup` on each inbound message; draft the follow-ups f-021.1 asks for; fire `enquiry_received` with the message's id as the occurrence (f-021 specification 1.1, 1.3); `front_desk_draft` through f-022 `ai_request`; under f-022.2's fallback no AI call is made (f-022 specification 1.3 step 3); register the `email_reply` assist (f-022 specification 1.2 step 1) |
| f-049 | Approval modes and action queue | `shared-f-049` | pending; skip and leave out sample rows through `is_sample` (f-015 specification 1.3); the post-meeting follow-up draft and each follow-up of f-021.1 enter the approval queue (f-021 specification 1.1); the AI fallback of f-022 specification 1.3 step 3: no AI call is made, and each enquiry waits in the action queue for a team member to write and send the reply; high-priority items `ai_ceiling_reached` and `ai_error` |

### 5.2 Project features (stage 4)

| No. | Feature | Folder | Status |
|---|---|---|---|
| f-050 | Membership plans | `mb-2-subs-f-050` | pending; register the active member count with f-012 `register_usage`; register `membership_joined` and `membership_ended` with f-021 `register_event` and fire them with `fire_event`, with the membership's id and date as the occurrence (f-021 specification 1.3); register My Membership and Membership Card with f-025 `register_portal_section` (f-025 specification 1.1 step 1, 1.2); each agreement point calls f-026 `acceptance_box` and `record_acceptance` in the agreement's transaction (f-026 specification 1.4) |
| f-051 | Recurring billing by Stripe Billing, with Direct Debit for memberships | `mb-2-subs-f-051` | pending; create the failed-payment task with f-021 `create_task`, `source` `system`; register and fire `membership_payment_failed`, `membership_recovered`, `membership_paused` and `membership_cancel_requested`, with the membership's id and date as the occurrence (f-021 specification 1.2, 1.3); register its portal part (card and Direct Debit changes, cancellation) within My Membership through f-025 (f-025 specification 1.1 step 1, 1.2); register the plan Join route with f-027 `register_public_page` and keep the `utm_*` query values onto the member's source (f-028 specification 1.3 step 1) |
| f-052 | Member access | `mb-2-subs-f-052` | pending |
| f-053 | Website layouts for membership businesses | `mb-2-subs-f-053` | pending; set the `homepage_template` values and each layout's section order and visibility from f-027's common sections (f-027 specification 1.2 step 2) |
| f-054 | Service catalogue | `mb-3-cs-f-054` | pending; register its image places with f-029 `register_image_place` and choose images from f-029's media library (f-029 specification 1.2 step 2) |
| f-055 | Orders for delivered work | `mb-3-cs-f-055` | pending |
| f-056 | Session packages | `mb-3-cs-f-056` | pending; register My Packages with f-025 `register_portal_section`, with balances as its dashboard summary (f-025 specification 1.1 step 1, 1.2) |
| f-057 | Time tracking | `mb-3-cs-f-057` | pending |
| f-058 | Website layouts for consulting and service businesses | `mb-3-cs-f-058` | pending; set the `homepage_template` values and each layout's section order and visibility from f-027's common sections (f-027 specification 1.2 step 2) |
| f-059 | Pricing and price lists | `mb-4-ecom-f-059` | pending |
| f-060 | Cart | `mb-4-ecom-f-060` | pending; register `cart_abandoned` with f-021 `register_event` and fire it with `fire_event`, with the cart's id as the occurrence (f-021 specification 1.3) |
| f-061 | Checkout | `mb-4-ecom-f-061` | pending |
| f-062 | Storefront | `mb-4-ecom-f-062` | pending; register the f-024 review trigger `order_delivered` (3 days) and write one `product_reviews` row per order line; the adaptation `mb-4-ecom-f-024-a` states the per-product request (f-024 specification 1.1 step 1); register its image places with f-029 `register_image_place` and choose images from f-029's media library (f-029 specification 1.2 step 2) |
| f-063 | Returns and refunds of shipped goods | `mb-4-ecom-f-063` | pending |
| f-064 | Discounts | `mb-4-ecom-f-064` | pending |
| f-065 | Delivery zones | `mb-4-ecom-f-065` | pending |
| f-066 | Product feeds to Google Shopping, Facebook, Instagram and TikTok | `mb-4-ecom-f-066` | pending |
| f-067 | Gift cards | `mb-4-ecom-f-067` | pending |
| f-068 | Returns Policy and Delivery Policy clauses | `mb-4-ecom-f-068` | pending; its suggested Returns and Delivery clauses (`clause_library`, `policy_key` `returns` and `delivery`) go in its specification; checkout links the published Returns Policy (f-026 specification 1.1 step 3) |
| f-069 | Website layouts for shops | `mb-4-ecom-f-069` | pending; set the `homepage_template` values and each layout's section order and visibility from f-027's common sections (f-027 specification 1.2 step 2) |
| f-070 | Client registry and Mybizz's records | `mb-5-mgmt-f-070` | pending; the registry record holds the emails of every active Owner, used by Mgmt's plan and instance emails (decision 24); keep the SHA-256 hash of each client's event push token in the registry (f-012 rule 6); take in the client registry section of adr-mybizz-management-visibility |
| f-071 | Client lifecycle: new client, suspension, removal and exit | `mb-5-mgmt-f-071` | pending; mb-3-cs `client-exit-handover.md` holds the exit steps: take them in as f-071's, calling f-008's `exit_export`; answer the instance request `domain_records` at `/_/api/instance/{action}` (f-012 specification 1.3) |
| f-072 | Releases | `mb-5-mgmt-f-072` | pending |
| f-073 | Health monitoring and the status endpoint | `mb-5-mgmt-f-073` | pending; receive events and heartbeats at `/_/api/events/receive` (f-012 specification 1.2, 1.5); take in the scheduled checks and actions of adr-mybizz-management-visibility, and the at-risk thresholds held now only in mb-3-cs observability-requirements line 118 and PRD FR-34 |
| f-074 | Servers, capacity and platform access keys | `mb-5-mgmt-f-074` | pending |
| f-075 | Fair-use limits | `mb-5-mgmt-f-075` | pending; the abuse and fair-use Suspend calls f-012 `suspend` with reason `abuse` or `fair_use` and `public` closed |
| f-076 | Subscription billing and referrals by Paddle | `mb-5-mgmt-f-076` | pending; answer the instance requests `change_plan` and `portal_link`; hold `requested_change` and change the Paddle price when the paid period ends; act on `subscription.updated`; call `suspend` with reason `payment`, `public` open on day 7 and closed on day 31 (f-013 specification 1.4, 1.6) |
| f-077 | Platform notifications and settings pushed to instances | `mb-5-mgmt-f-077` | pending |
| f-078 | Support tickets and feedback | `mb-5-mgmt-f-078` | pending; from f-007: on each reply Mgmt emails the user and sends an f-077 notification; it returns only the calling instance's tickets; `T-` references; demo-marked messages; answer the instance requests `help_message`, `list_tickets`, `get_ticket`, `ticket_reply` only for the calling instance (f-012 specification 1.3) |
| f-079 | AI and voice gateway | `mb-5-mgmt-f-079` | pending; a daily AI cap per demo app, with the demo AI-limit message (f-014 specification 1.2); passes f-023 `transcribe` and `speech` requests; before launch Mybizz's AWS organisation applies the AI services opt-out policy for all services, and Groq's zero data retention is confirmed for Mybizz's account (f-023 rule 12) |
| f-080 | Audit record, incident record and messages to the developer | `mb-5-mgmt-f-080` | pending |
| f-081 | Company operations | `mb-5-mgmt-f-081` | pending |

## 6. Open issues

| # | Issue | Released by | Stage |
|---|---|---|---|
| 1 | Project documents still describe shared features (for example sections of the `mb-1-fda` architecture reference) | Stage 3, feature by feature | 3 |
| 3 | `adr-business-insurance.md` and `adr-company-compliance.md` in `adr-global` are business documents (learning L11) and belong in `data-mybizz-mgt\business\` | David's approval of the move | outside the stages |
| 4 | The live DNS records `mb-3-cs-app5` and `mb-4-ecom-app5` in Cloudflare still carry the old App 5 name; the documents name them as they are | David's decision to rename them in Cloudflare | outside the stages |
| 5 | PDLF has no procedure to retire an earlier run of a project when the project starts again as a new run (its ledger rows; `a01-explainer` says a run resumes and never restarts) | A PDLF change before `mb-3-cs`'s new run starts | build stage |
| 7 | Each product's client-facing feature list in `data-mybizz-mgt\business\` (for example `mb-3-cs-feature-list.md`) repeats feature numbers held by the register, a second copy that can drift | Stage 5 consistency check | 5 |
| 8 | `mb-3-cs-app1` still holds the first run's schema; the new run replaces it | `mb-3-cs`'s new PDLF run (decision 15) | outside the stages |
| 9 | Mybizz-Subs has no market position document in `data-mybizz-mgt\business\mybizz-subs\`, as Mybizz-Ecom has (learning L11: business work, not a concept section) | David's decision to have it written | outside the stages |
| 10 | Global documents still describe Mgmt's own side: the client registry, checks and actions in `shared-f-012\decisions\adr-mybizz-management-visibility.md`, sections 4 and 5 of `shared-f-013\specification.md`, `shared-f-011\decisions\adr-automatic-resizing.md`, section 2 of `shared-f-003\specification.md` and section 4 of `spec-observability.md`; in the `mb-5-mgmt` library, `specifications-local\spec-mybizz-management-app-notification-system.md` (f-077) and `adr-local\adr-freeagent-integration.md` (f-081) belong in feature folders | Stage 4, as each of f-070 to f-081 is scoped (scoping standard step 7) | 4 |

## 7. Current position and next action

**Position:** stages 0 (2026-12-16), 1 (2026-12-17) and 2 (2026-12-17) are done. Stage 3 is running under decision 23: f-001 is scoped (2026-12-17), with decision 24 (several Owners) and the adaptation `mb-5-mgmt-f-001-a`; f-002 is scoped (2026-12-17), with decision 25 (the Vault holds only the client's keys); f-003, f-004 and f-005 are scoped (2026-12-17); f-006 is scoped (2026-12-17), with decision 26 (each user's own language); f-007 to f-013 are scoped (2026-12-17), f-014 to f-029 (2026-12-18); `mb-doc-check` reports no broken links. The order of the operation is decision 14 of [[[default:project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/project-suite-scope/mybizz-suite-decisions.md).

**Next action:** stage 3, f-030 Blog and content, scoped with `plan-feature` to the done test of `docstd-feature-scoping`; send one change list to the checking session (decision 23).

## 8. Deviations

| Date | Deviation | Why |
|---|---|---|
| 2026-12-16 | Project features are scoped after the shared features (stage 4), not with their product in stage 1 | A project feature builds on the shared features, so designing them first avoids rework; agreed with David |
