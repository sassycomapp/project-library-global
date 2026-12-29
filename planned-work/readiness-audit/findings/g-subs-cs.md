---
title: "readiness-audit-findings-g-subs-cs"
updated: "2026-12-23"
doc-id: "mb-4f4f0052"
type: record
aliases: ["mb-4f4f0052"]
---

# G — Mybizz-Subs (f-050 to f-053, project library, business files) and Mybizz-CS (f-054 to f-058)

Short paths: SF = /mnt/c/dev/project-library-global/shared-features; SUBS = /mnt/c/dev/dev-mb-2-subs/mb-2-subs-project-library; SUBF = SUBS/features; CSF = /mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/features; PSS = /mnt/c/dev/project-library-global/docs-platform/project-suite-scope; BIZ = /mnt/c/data-mybizz-mgt/business/mybizz-subs.
Line numbers are of 2026-12-23. AR = SUBS/docs-local/mb-2-subs-architecture-reference.md.

## High

### mb-3-cs-f-056 — the package price rule is never given the booking's time, and tests the wrong end
- Kind: contradiction
- Severity: high
- Evidence: SF/shared-f-031/specification.md:84 "`fn(contact, service, places)` runs inside `create_booking`'s transaction". CSF/mb-3-cs-f-056/specification.md:25 "`fn(contact, service, places)` finds the contact's `active` packages of that service whose `expires_at` is after the booking's end": the function has no booking time to compare. CSF/mb-3-cs-f-056/scope.md:24 "A session can be used only for a booking that starts before the package expires" (start, not end). Test f-056-AT-09 (tests.md:20) needs the booking's date.
- Which side is right, and why: technical. The scope rule and AT-09 state the behaviour; the function signature cannot deliver it. SUBF/mb-2-subs-f-050/specification.md:24 registers the same function, so its signature changes too.
- Smallest correction: in SF/shared-f-031/specification.md:84, CSF/mb-3-cs-f-056/specification.md:25 and SUBF/mb-2-subs-f-050/specification.md:24, `fn(contact, service, places)` → `fn(contact, service, places, start_datetime)`; in f-056 specification.md:25 "whose `expires_at` is after the booking's end" → "whose `expires_at` is after `start_datetime`".

### mb-3-cs-f-055 — the brief and its files are saved against a work order that does not exist yet
- Kind: contradiction
- Severity: high
- Evidence: CSF/mb-3-cs-f-055/specification.md:14 "`on_placed(line)` creates the `work_orders` row" (after payment). :15 `start_work_checkout(service, brief, files, details, acceptances)` runs before payment and creates only the draft f-040 order. :16 "Brief files go straight from the browser to `work/{work_order_id}/brief/`" needs the work order's id before payment. :17 "`on_placed` sets the work order `ordered`" reads as if the row already exists. schema.md:22 `status` is "`ordered` / `in_progress` / `delivered` / `cancelled`": no value for a row before payment. No document says where the brief waits until payment.
- Which side is right, and why: technical. Lines 16 and 17 need the row to exist before placing, so line 14 and the schema are the ones to change.
- Smallest correction: specification.md:14 "`on_placed(line)` creates the `work_orders` row" → "`on_placed(line)` sets the line's `work_orders` row `ordered`, creating it when a team member added the line by hand"; :15 "creates the `draft` f-040 order with one `delivered_work` line" → "creates the `draft` f-040 order with one `delivered_work` line and its `work_orders` row, `draft`, holding the brief"; schema.md:22 "`ordered` / `in_progress`" → "`draft` / `ordered` / `in_progress`".

### Mybizz-Subs project library — paid bookings are described, but the register gives Mybizz-Subs no payment at booking
- Kind: contradiction
- Severity: high
- Evidence: AR:322 "Beyond it, or for a non-member, the service's price is paid by Stripe Checkout (f-032)"; SUBS/docs-local/mb-2-subs-architecture-explainer.md:103 "a booking beyond the allowance, or by a non-member, is paid like any other sale"; BIZ/mb-2-subs-feature-list.md:131 "one-off sessions" among sales invoiced by Mybizz. Against: PSS/mybizz-feature-register.md:180 f-031.5 "Payment at booking: in full, by deposit or on the day" is ticked for Mybizz-CS only; SF/shared-f-031/scope.md:20 "f-031.5 … | mb-3-cs |"; AR:320 itself lists "parts f-031.1 to f-031.4". Paying for a booking through Checkout is designed only in f-031.5 (specification 1.4), so it would not be built for Mybizz-Subs.
- Which side is right, and why: INTENT. The 50 decisions do not say whether Mybizz-Subs takes payment for a class or session outside a plan. Recommended: yes, because three Mybizz-Subs documents say so.
- Smallest correction (if yes): register:180 tick Mybizz-Subs; SF/shared-f-031/scope.md:20 "| mb-3-cs |" → "| mb-2-subs (in full only), mb-3-cs |"; AR:320 "parts f-031.1 to f-031.4" → "parts f-031.1 to f-031.5 (payment in full only)". (If no): remove the quoted words from AR:322, explainer:103 and feature list:131.

### mb-2-subs-f-050, f-052, f-053, mb-3-cs-f-054, f-058 — public website texts in the visitor's language contradict decision 26
- Kind: contradiction
- Severity: high
- Evidence: PSS/mybizz-suite-decisions.md:283 "The business's language sets the public website, documents, sample data and emails to people without an account"; SF/shared-f-006/specification.md:19 "Public website … | `business_profile.app_language`"; SF/shared-f-027/specification.md:87 "The website shows in the business language (f-006)". Against:
  - SUBF/mb-2-subs-f-050/specification.md:76 "the Join page's fixed texts, the renewal consent and the pre-contract information in the visitor's language"; tests.md:26 (AT-15) "in French" because the visitor is in France.
  - SUBF/mb-2-subs-f-052/specification.md:83 "Teasers … in the viewer's language" (teasers are on public pages).
  - SUBF/mb-2-subs-f-053/specification.md:67 "Default section texts and the timetable's fixed words in the visitor's language"; tests.md:24 (AT-13) "Visitor language French".
  - CSF/mb-3-cs-f-054/specification.md:60 "the catalogue's fixed words and actions in the visitor's language".
  - CSF/mb-3-cs-f-058/specification.md:54 "Default section texts in the visitor's language"; tests.md:19 (AT-08) "Visitor language German".
- Which side is right, and why: decision 26 wins.
- Smallest correction: in each specification line "in the visitor's language" → "in the business language"; f-052:83 → "Teasers in the business language; the check-in results and the card in the viewer's language (f-006); content in the business language."; f-053-AT-13 and f-058-AT-08 "Visitor language French / German" → "Business language French / German"; f-050-AT-15 "in French" → "in the business language".
- Note: the same wording was seen in Mybizz-Ecom (f-059 to f-062, f-064, f-069), outside this assignment.

## Medium

### mb-3-cs-f-055, f-056, f-057, mb-2-subs-f-051, f-052 — contact links are not registered, so merging contacts leaves records behind
- Kind: missing
- Severity: medium
- Evidence: SF/shared-f-016/specification.md:33 "`register_contact_link(table, column)` is called at import by each feature with a link to `contacts`". `memberships` (f-051), `lesson_progress` (f-052), `work_orders` (f-055), `customer_packages` (f-056) and `time_entries` (f-057) link to `contacts`; a search of all nine folders finds no `register_contact_link`.
- Which side is right, and why: f-016; it owns contact merging.
- Smallest correction: add to each specification "The feature registers `{table}`.`contact_id` with f-016 `register_contact_link`."

### mb-2-subs-f-051, mb-3-cs-f-056 — personal data is not registered for data requests
- Kind: missing
- Severity: medium
- Evidence: SF/shared-f-009/specification.md:24 "Each feature that holds personal data registers it with `register_personal_data(…)`". SUBF/mb-2-subs-f-051 has no such call, though `memberships` holds the contact and `delivery_address` (schema.md:34). CSF/mb-3-cs-f-056/specification.md:41 says only "Personal data is found through the contact (f-009)", with no registration or erase mode. f-052, f-055 and f-057 do register.
- Which side is right, and why: f-009; an access export or erasure would miss these tables.
- Smallest correction: f-051 add "f-051 registers `memberships` with f-009 `register_personal_data`, found through the contact; erase mode `anonymise` (`delivery_address` cleared; the row kept with its charges for the accounts, decision 34)."; f-056:41 "Personal data is found through the contact (f-009)" → "f-056 registers `customer_packages` with f-009 `register_personal_data`, found through the contact; erase mode `keep`".

### mb-2-subs-f-051 — membership events are never written to the contact's timeline
- Kind: missing
- Severity: medium
- Evidence: SF/shared-f-016/specification.md:27 "Features call it for: … membership events (product features)" and :21 type `membership` "sets `status` from `lead` to `customer`"; AR:282 "the timeline also shows membership events, charges and check-ins. Members are contacts with status Customer". In SUBF only f-052/specification.md:39 calls `add_contact_event`.
- Which side is right, and why: f-016 and the architecture reference; without the call a member in a free period stays a lead.
- Smallest correction: f-051/specification.md:26, after "`membership_joined` is fired (…)" add "and every `membership_events` row also calls f-016 `add_contact_event(contact, \"membership\", membership, {event}, actor)`".

### mb-2-subs-f-052, mb-3-cs-f-055, f-056 — contact event types not in the owner's schema
- Kind: contradiction
- Severity: medium
- Evidence: SF/shared-f-016/schema.md:60 `event_type` lists no `checkin`, `work_order` or `package`. Used at SUBF/mb-2-subs-f-052/specification.md:39 `"checkin"`; CSF/mb-3-cs-f-055/specification.md:40 `"work_order"`; CSF/mb-3-cs-f-056/specification.md:19 `"package"`.
- Which side is right, and why: the three features need the values; the schema list is incomplete.
- Smallest correction: SF/shared-f-016/schema.md:60 "`contacts_merged`" → "`contacts_merged` / `checkin` / `work_order` / `package`".

### mb-2-subs-f-051 — contact source `membership` not in the owner's schema
- Kind: contradiction
- Severity: medium
- Evidence: SUBF/mb-2-subs-f-051/specification.md:16 "`source` `membership`"; SF/shared-f-016/schema.md:24 lists `booking` / `order` / `enquiry` / `landing_page` / `social` / `email` / `whatsapp` / `sms` / `webchat` / `import` / `manual`.
- Which side is right, and why: f-051; joining is a source of its own, as booking and order are.
- Smallest correction: SF/shared-f-016/schema.md:24 "`booking` / `order` /" → "`booking` / `order` / `membership` /".

### mb-2-subs-f-051 — review trigger expected by f-024 is never registered
- Kind: missing
- Severity: medium
- Evidence: SF/shared-f-024/specification.md:14 "each product feature calls `register_review_trigger` … mb-2-subs `booking_completed` (a class), 0 days, `booking`, and `membership_joined`, 30 days, `membership`"; AR:290 agrees. No file in SUBF contains `register_review_trigger`.
- Which side is right, and why: f-024 and the architecture reference.
- Smallest correction: f-051/specification.md:26 add "f-051 registers the review triggers `membership_joined`, 30 days, `membership`, and `booking_completed` for group services, 0 days, `booking` (f-024 `register_review_trigger`)."

### mb-3-cs-f-055 — its review trigger is absent from f-024's list
- Kind: contradiction
- Severity: medium
- Evidence: CSF/mb-3-cs-f-055/specification.md:27 "registers the review trigger `work_delivered`, 3 days, `work_order`". SF/shared-f-024/specification.md:14 gives mb-3-cs only "`booking_completed`, 0 days, `booking`"; SF/shared-f-024/scope.md:23 "Mybizz-CS a completed booking".
- Which side is right, and why: f-055, the owning feature; f-024's lists are incomplete.
- Smallest correction: f-024 specification.md:14 after "mb-3-cs `booking_completed`, 0 days, `booking`" add ", and `work_delivered`, 3 days, `work_order`"; scope.md:23 "Mybizz-CS a completed booking" → "Mybizz-CS a completed booking, and delivered work 3 days after delivery".

### mb-2-subs-f-051 — dashboard cards, alert, voice questions and briefing lines are never registered
- Kind: missing
- Severity: medium
- Evidence: SF/shared-f-005/specification.md:37-39 lists the cards `members` (f-050), `recurring_revenue` and `member_payments` (f-051), and :56 the alert `failed_member_payments` (f-051), each registered by its feature. SF/shared-f-023/specification.md:32 "membership renewals and overdue members (mb-2-subs)", :51 "renewals and today's classes in mb-2-subs"; AR:289 the same. No file in SUBF contains `register_card`, `register_alert`, `register_voice_question` or `register_briefing_line`.
- Which side is right, and why: f-005 and f-023; the registrations have no home in the feature that must make them. The `members` figures come from `membership_summary`, which f-051 owns, so f-005's attribution of that card and of "membership figures" (SF/shared-f-005/scope.md:45) to f-050 is wrong.
- Smallest correction: f-051/specification.md add "f-051 registers the cards `members`, `recurring_revenue` and `member_payments` and the alert `failed_member_payments` (f-005), and the voice questions and briefing lines for renewals, overdue members and today's classes (f-023 1.4, 1.7)."; f-005 specification.md:37 "f-050" → "f-051"; f-005 scope.md:45 "`mb-2-subs-f-050`" → "`mb-2-subs-f-051`".

### mb-2-subs-f-051 — settings tab role differs from f-004
- Kind: contradiction
- Severity: medium
- Evidence: SUBF/mb-2-subs-f-051/specification.md:63 "Settings › Memberships (Owner, Manager)" and :75 `save_membership_settings` "Owner, Manager"; SF/shared-f-004/specification.md:31 "`memberships` | Memberships | f-050, f-051 | Owner".
- Which side is right, and why: INTENT; no decision names this role. Recommended: Owner and Manager, as the owning feature states twice.
- Smallest correction: SF/shared-f-004/specification.md:31 "| Owner |" → "| Owner, Manager |".

### mb-2-subs-f-052 — Staff at the door are refused by f-031 when completing another practitioner's class
- Kind: contradiction
- Severity: medium
- Evidence: SUBF/mb-2-subs-f-052/specification.md:56 check-in is open to "Team members" and :38 completes the booking "through f-031 `complete_booking`"; SF/shared-f-031/specification.md:109 `complete_booking` is "Owner, Manager, Admin; Staff for their own".
- Which side is right, and why: f-052; check-in by any team member is its purpose. f-031's limit is right for its own screen.
- Smallest correction: f-031 specification.md:109 "Staff for their own" → "Staff for their own (`complete_booking`: also from a member check-in, f-052)".

### mb-3-cs-f-055 — cancellation of one order line, by any team member, does not exist in f-040
- Kind: broken-reference
- Severity: medium
- Evidence: CSF/mb-3-cs-f-055/specification.md:31 "A team member cancels a work order before delivery through f-040's cancellation of the order or line". SF/shared-f-040/specification.md:46 and :69 have only `cancel_order(order, reason)`, whole order, "Owner, Manager".
- Which side is right, and why: f-040 owns order cancellation.
- Smallest correction: f-055:31 "A team member cancels a work order before delivery through f-040's cancellation of the order or line" → "The Owner or a Manager cancels a work order before delivery by cancelling its order (f-040 `cancel_order`)".

### mb-3-cs-f-055 — "`files` rows marked removed" has no column
- Kind: broken-reference
- Severity: medium
- Evidence: CSF/mb-3-cs-f-055/specification.md:26 "keeping the `files` rows marked removed" and tests.md:21 "rows marked removed"; the `files` table in [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) has no removed or status column.
- Which side is right, and why: the feature's rule is sound; the schema lacks the column. Mybizz-Ecom f-063 (specification.md:32) needs the same one.
- Smallest correction: authoritative-schema.md, `files`, add "| `removed_at` | datetime | When the content was deleted from storage; empty while it exists |"; f-055:26 "marked removed" → "with `removed_at` set".

### mb-3-cs-f-057 — the entry's amount and its invoice line differ
- Kind: contradiction
- Severity: medium
- Evidence: CSF/mb-3-cs-f-057/specification.md:17 "amount = `billed_minutes` ÷ 60 × `hourly_rate`"; :24 "quantity `billed_minutes` ÷ 60 to two decimals, unit price `hourly_rate`". Example: 50 minutes at £80 shows £66.67 on the entry and 0.83 × £80 = £66.40 on the invoice.
- Which side is right, and why: technical; one amount must hold. The invoice must equal its own quantity × price, so the entry follows it.
- Smallest correction: :17 "amount = `billed_minutes` ÷ 60 × `hourly_rate`" → "amount = `billed_minutes` ÷ 60, rounded to two decimals, × `hourly_rate`".

### mb-2-subs-f-051 — a withdrawn order line's refund is left to a function that only cancels
- Kind: contradiction
- Severity: medium
- Evidence: SF/shared-f-040/specification.md:15 "`on_cancelled` removes it, and on a consumer's withdrawal settles the line's refund itself", and :48 the same. SUBF/mb-2-subs-f-051/specification.md:54 "`on_cancelled` cancels the subscription", with no refund.
- Which side is right, and why: f-040; it passes the line on and makes no refund itself. f-051:41 already holds the refund rule.
- Smallest correction: f-051:54 "`on_cancelled` cancels the subscription" → "`on_cancelled` cancels the subscription and, on a consumer's withdrawal, refunds the line as in 1.3 step 4" (the step at line 41).

### mb-3-cs-f-055, f-056 — final order button lacks the required pay wording
- Kind: missing
- Severity: medium
- Evidence: SF/shared-f-037/specification.md:62 "Every button that places a paid order, booking or membership reads a phrase that states the obligation to pay, from the phrase keys `buy_and_pay` …, `order_and_pay` …". CSF/mb-3-cs-f-055/specification.md:15 and CSF/mb-3-cs-f-056/specification.md:20 ("and Buy") name no such phrase for the final button; f-031, f-040 and f-050 do.
- Which side is right, and why: f-037; it is a consumer-law requirement.
- Smallest correction: f-055:15 add "The final button reads f-037's `order_and_pay` (f-037 specification 1.2 step 9)."; f-056:20 add "The order page's final button reads f-037's `buy_and_pay` (f-037 specification 1.2 step 9)."

### Mybizz-Subs project library — import of existing members to a plan is designed nowhere
- Kind: missing
- Severity: medium
- Evidence: AR:269 "the contact import also maps existing members to a plan, created as memberships on the `manual` route"; BIZ/mb-2-subs-feature-list.md:37 "Import existing contacts and members from any CSV file". SF/shared-f-016/specification.md:39 `import_contacts(file, mapping, marketing_consent)` creates contacts only; f-051 has no import function.
- Which side is right, and why: INTENT. The 50 decisions do not settle it. Recommended: keep it, since both Mybizz-Subs documents promise it.
- Smallest correction (if kept): f-051 section 1.4 add a step: after `import_contacts`, each row whose mapped plan name matches a plan gets an `active` membership on the `manual` route. (If not): remove the words from AR:269 and "and members" from the feature list:37.

### Mybizz-Subs project library — segments by membership status are designed nowhere
- Kind: contradiction
- Severity: medium
- Evidence: AR:285 "membership status is a segment condition"; BIZ/mb-2-subs-feature-list.md:146 "Ready-made segments, including active, paused, overdue and former members". SF/shared-f-016/scope.md:38 lists the segment rules without membership status and "Four are built in", none about members; f-016 has no way for a feature to add one.
- Which side is right, and why: INTENT; the decisions do not settle it. Recommended: keep the promise.
- Smallest correction (if kept): f-016 scope.md:38 after "the last booking or order date" add ", and in Mybizz-Subs membership status", and after "(the top tenth by total spent)" add "; Mybizz-Subs adds active, paused, overdue and former members". (If not): remove both quoted statements.

### BIZ/mb-2-subs-feature-list.md — two apps promised where decision 28 leaves one
- Kind: contradiction
- Severity: medium
- Evidence: feature list:22 "Both apps reset every night", while :21 names only the demo app; decision 28's answer: "The try app is dropped. Each platform application has one demo app".
- Which side is right, and why: decision 28.
- Smallest correction: "Both apps reset every night" → "The demo app resets every night".

## Low

### mb-2-subs-f-052 — access function does not fit f-027's guard
- Kind: contradiction
- Severity: low
- Evidence: SUBF/mb-2-subs-f-052/specification.md:14-15 registers `can_access(contact, item)` with `register_access_guard(fn)`; SF/shared-f-027/specification.md:17 calls `fn(contact, record_type, record)`.
- Which side is right, and why: f-027 owns the call.
- Smallest correction: f-052:14 and :15 `can_access(contact, item)` / "registers `can_access`" → `can_access(contact, item_type, item)`.

### mb-2-subs-f-053, mb-3-cs-f-058 — different error name for the same function
- Kind: contradiction
- Severity: low
- Evidence: f-053/specification.md:44 and f-058/specification.md:32 `set_homepage_layout` error `invalid_layout`; SF/shared-f-027/specification.md:57 `invalid`.
- Which side is right, and why: f-027 owns the function.
- Smallest correction: `invalid_layout` → `invalid` in both (and in any test that names it).

### mb-2-subs-f-051 — Stripe page language
- Kind: contradiction
- Severity: low
- Evidence: f-051/specification.md:103 "Stripe's pages in the browser's language"; SF/shared-f-006/specification.md:23 "Stripe Checkout | The language of the screen that opens it, as its `locale`".
- Which side is right, and why: f-006 owns language rules.
- Smallest correction: "Stripe's pages in the browser's language" → "Stripe Checkout in the language of the screen that opens it (f-006)".

### mb-2-subs-f-051 — table name `invoices`
- Kind: broken-reference
- Severity: low
- Evidence: f-051/specification.md:87 "`payments`, `invoices` (f-032)"; the table is `invoice` (SF/shared-f-032/schema.md, linked as "link → invoice").
- Which side is right, and why: f-032's schema.
- Smallest correction: `invoices` → `invoice`.

### mb-2-subs-f-051 — no `source_type` value for a manual member's invoice
- Kind: missing
- Severity: low
- Evidence: f-051/schema.md:79 "`manual` route: the Mybizz invoice for the period"; SF/shared-f-032/schema.md:44 `source_type` "`booking` / `order` / `quote` / `package` / `time` / `manual`".
- Which side is right, and why: technical; each other source has its value.
- Smallest correction: f-032 schema.md:44 "`time` / `manual`" → "`time` / `membership` / `manual`".

### shared-f-001 — names f-050 as the feature that creates a member's account
- Kind: wrong
- Severity: low
- Evidence: SF/shared-f-001/scope.md:40, specification.md:40 and :109 name "`mb-2-subs` f-050"; joining is f-051 (SUBF/mb-2-subs-f-051/specification.md:14-24).
- Which side is right, and why: f-051; f-050 owns plans only.
- Smallest correction: "`mb-2-subs` f-050" → "`mb-2-subs` f-051" at the three lines.

### Mybizz-Subs architecture reference — menu visibility of Member content and Courses
- Kind: contradiction
- Severity: low
- Evidence: AR:218-219 "Member content (always)", "Courses (always)"; SUBF/mb-2-subs-f-052/specification.md:20 and :28 "(Owner, Manager)".
- Which side is right, and why: f-052. If "(always)" means only "not switchable", the role is still unstated.
- Smallest correction: "(always)" → "(Owner, Manager)" on both lines.

### Mybizz-Subs architecture explainer — joining steps
- Kind: contradiction
- Severity: low
- Evidence: SUBS/docs-local/mb-2-subs-architecture-explainer.md:48 one box "accepting the client's Terms and Privacy Policy", :50 the copy "creates the member" after payment. SUBF/mb-2-subs-f-051/specification.md:16-18 creates the contact and a `pending` membership before Checkout and records two acceptances, "the Terms and Privacy box and the renewal consent".
- Which side is right, and why: f-051.
- Smallest correction: :48 "ticks the box accepting the client's Terms and Privacy Policy" → "ticks two boxes: the client's Terms and Privacy Policy, and the renewal consent"; :50 "creates the member, starts the membership" → "starts the membership".

### mb-3-cs-f-055 — AT-18 sets up a state its own limit prevents
- Kind: wrong
- Severity: low
- Evidence: tests.md:29 "11 orders from one address in an hour | Submit another"; specification.md:15 limit "10, 1 hour", so the 11th is already refused.
- Which side is right, and why: the specification.
- Smallest correction: "11 orders" → "10 orders".

## Folders and files read in full

Findings are counted once under each folder they name.

- mb-2-subs-f-050: 2 (price rule signature; visitor's language)
- mb-2-subs-f-051: 11
- mb-2-subs-f-052: 5
- mb-2-subs-f-053: 2
- mb-3-cs-f-054: 1
- mb-3-cs-f-055: 8
- mb-3-cs-f-056: 5
- mb-3-cs-f-057: 2
- mb-3-cs-f-058: 2
- SUBS/README.md: clean
- SUBS/AGENTS.md: clean
- SUBS/planned-work/ (enter-pdlf): clean
- SUBS/docs-local/mb-2-subs-concept.md: clean
- SUBS/docs-local/mb-2-subs-architecture-reference.md: 4
- SUBS/docs-local/mb-2-subs-architecture-explainer.md: 2
- BIZ/mb-2-subs-feature-list.md: 4
- BIZ/mybizz-subs-business-plan.md: clean

Shared features were opened only where these folders cite them; they were not audited in full.
