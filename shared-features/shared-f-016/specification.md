---
title: "shared-f-016-specification"
updated: "2026-12-28"
doc-id: "mb-a1f8cfbf"
type: feature
tags: ["contacts", "database", "marketing"]
aliases: ["mb-a1f8cfbf"]
---
# shared-f-016 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Finding and creating contacts

1. `find_or_create_contact(email, phone, first_name, last_name, source, consent)` is the only way a feature reaches a contact for a person. It normalises the email address (trimmed, lowercase) and the telephone number (E.164, using the business country when no country code is given), looks for a match on email, then on telephone, and creates a contact with the next `C-{number}` from `contact_counter` inside a transaction when none matches.
2. On a match it fills only the empty fields; a different name or address given later is recorded on the timeline as an `update_suggested` event for a team member to apply.
3. It writes `contact_created` or nothing to the timeline, calls f-021's `fire_event("contact_created", contact, contact_id)` for a new contact, and returns the contact.
4. Consent given as `pending` (a public form, f-020) sets `consent.pending_since` and `source` and sends one transactional confirmation email through f-018 with a signed link to `/_/api/consent/confirm`, valid 30 days; a contact whose consent is already confirmed gets none. A GET of the link only shows a page with a Confirm button, so a mail scanner confirms nothing; its POST sets `consent.marketing` true with `confirmed_at`, keeps the source, and adds a `consent` timeline event. An expired or invalid link changes nothing.

### 1.2 Status, lifecycle and totals

1. `add_contact_event` with type `booking`, `order`, `payment` or `membership` sets `status` from `lead` to `customer`.
2. `record_contact_payment(contact, system_amount, payment_id)` adds a payment, or subtracts a refund, in `total_spent`, `total_transactions` and `average_order_value`, in the same transaction as the payment (f-032); for a payment it then calls f-021's `fire_event("payment_received", contact, payment_id)`.
3. The scheduled task `update_lifecycle_stages` runs every hour in UTC (Anvil schedules run in UTC) and acts once per local date, at the business's local 02:00 or later, when `config.lifecycle_last_run` (f-004) is not that date; it sets `lifecycle_stage` for every customer as rule 3 sets out, calls f-021's `fire_event("customer_lapsed", contact, "{contact_id}:{local date}")` for each customer newly `at_risk`, refreshes every segment's `contact_count`, then sets `lifecycle_last_run`.

### 1.3 The timeline

1. `add_contact_event(contact, event_type, related_id, event_data, actor)` adds one `contact_events` row; `actor` is the user, `ai` or `system`. Features call it for: bookings and no-shows (f-031), payments and refunds (f-032), quotes (f-017), orders (f-040), reviews (f-024), membership events (product features), consent changes and notes (f-016).
2. `get_timeline(contact_id, before, limit)` merges the contact's `contact_events` rows with the contact's `messages` rows (f-048) and the contact's `email_messages` rows that no `messages` row points to (f-018), in time order, 50 at a time.
3. `add_note(contact_id, body)` adds a `note` event; notes are never edited or deleted, except by erasure.

### 1.4 Links, merge and delete

1. `register_contact_link(table, column)` is called at import by each feature with a link to `contacts`.
2. `merge_contacts(keep_id, remove_id)` moves every registered link of the removed contact to the kept one, moves its timeline, fills the kept contact's empty fields, sets `do_not_contact` and `email_opt_out` true if either contact has them true, keeps both `consent` records with their dates and sources, adds the totals, writes `contacts_merged` to the audit trail and the timeline, and deletes the removed contact, in one background task. A Customer account (f-001) moves with its contact; two Customer accounts are refused with `two_accounts`.
3. `delete_contact` refuses with `has_records` when a booking, order, invoice or payment links to the contact.

### 1.5 Import and export

1. `import_contacts(file, mapping, marketing_consent)` is refused while f-012 `imports_paused()`; otherwise it runs as a background task: each row goes through `find_or_create_contact`; with `marketing_consent` false, new contacts get no marketing consent; the result reports created, matched and refused rows with the reason.
2. `export_contacts(contact_ids or segment_id)` needs a fresh second factor (f-001 rule 15), writes a CSV to `exports/`, offered for 24 hours (f-008), and records the export in the audit trail.

### 1.6 Leads

1. `create_lead(contact, source, service_key, summary, urgency, capture_id, landing_page_id, source_detail)`, the last three empty unless a form gives them (f-020), creates a lead at `new_enquiry` with `converted_to_contact_id` set in the same call ([[[default:shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation]]](C:/dev/project-library-global/shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation.md)). `name`, `email` and `phone` keep what the enquiry gave.
2. `move_lead_stage(lead_id, stage)` checks the stage is one of rule 11, writes a `stage_move` event and counts it for f-005.

### 1.7 Segments

`preview_segment(rules, match)` returns the count and the first 50 contacts; `segment_contact_ids(segment_id)` returns the members at the time of use. The four built-in segments are created at first start with `segment_type` `prebuilt` and cannot be edited or deleted. A product feature adds a rule with `register_segment_rule(key, match_fn)` and a built-in segment with `register_prebuilt_segment(name, rules)`; `match_fn(contact, value)` returns True when the contact meets the rule.

### 1.8 Personal data

f-016 registers with f-009: `contacts` (anonymise: names, email, telephone, address, notes, preferences and consent emptied; the row stays for the financial records that link to it), `contact_events` (delete, except `payment` and `order` events, which are anonymised), `leads` (delete).

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_contacts` | Owner, Manager, Admin | Search, status, segment, page | Contacts | `not_allowed` |
| `get_contact` | Owner, Manager, Admin; Staff for rule 7 | `contact_id` | The contact with its totals | `not_allowed`, `not_found` |
| `save_contact` | Owner, Manager, Admin | Fields | The contact | `not_allowed`, `field_invalid`, `email_in_use` |
| `set_do_not_contact` | Owner, Manager, Admin | `contact_id`, `on` | — | `not_allowed` |
| `get_timeline` | As `get_contact` | `contact_id`, `before` | Events and messages | `not_allowed` |
| `add_note` | As `get_contact` | `contact_id`, `body` | — | `not_allowed`, `empty` |
| `merge_contacts` | Owner, Manager | `keep_id`, `remove_id` | Task id | `not_allowed`, `same_contact`, `two_accounts` |
| `delete_contact` | Owner | `contact_id` | — | `not_allowed`, `has_records` |
| `import_contacts` | Owner, Manager, Admin | File, mapping, `marketing_consent` | Task id | `not_allowed`, `file_invalid`, `imports_paused` |
| `export_contacts` | Owner, Manager, fresh second factor | Contact ids or segment | Download link | `not_allowed`, `fresh_second_factor_needed` |
| `list_leads` | Owner, Manager, Admin; Staff their own | Stage, assignee | Leads | `not_allowed` |
| `move_lead_stage`, `assign_lead`, `set_next_action`, `archive_lead` | Owner, Manager, Admin; Staff their own | `lead_id` and the value | — | `not_allowed`, `stage_invalid` |
| `save_segment`, `delete_segment` | Owner, Manager | Name, rules, match | The segment | `not_allowed`, `prebuilt` |
| `preview_segment` | Owner, Manager | Rules, match | Count and contacts | `not_allowed` |

Server-only:

| Function | Used by | Does |
|---|---|---|
| `find_or_create_contact` | Every feature that meets a person | 1.1 |
| `register_assist("customer_sentiment", …)` (f-022) | At start-up | Registers the customer sentiment summary on the contact record ([[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) 1.2) |
| `register_voice_question`, `register_voice_form("contact", …)`, `register_insight`, `register_briefing_line` (f-023) | At start-up | Registers the voice questions number of customers and a customer's contact number, the contact voice form, the top-customer, lapsed-customer, retention and lead-count insights, and the new leads in the briefing ([[[default:shared-features/shared-f-023/specification]]](C:/dev/project-library-global/shared-features/shared-f-023/specification.md) 1.4–1.6) |
| `/_/api/consent/confirm` | Recipients of the confirmation email | 1.1 step 4 |
| `add_contact_event` | Features of 1.3 step 1 | 1.3 |
| `record_contact_payment` | f-032 | 1.2 step 2 |
| `register_contact_link` | Every feature linking to `contacts` | 1.4 |
| `create_lead` | f-020, f-043 to f-049, Add as lead | 1.6 |
| `segment_contact_ids` | f-019 and product features | 1.7 |
| `register_segment_rule`, `register_prebuilt_segment` | Product features, at start-up | 1.7 |
| `update_lifecycle_stages` | Scheduled task, hourly in UTC, acting once per local date | 1.2 step 3 |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `contacts`, `contact_counter` | Every function of section 2 | `find_or_create_contact`, `save_contact`, `merge_contacts`, `delete_contact`, `import_contacts`, `record_contact_payment`, `update_lifecycle_stages` |
| `contact_events` | `get_timeline` | `add_contact_event`, `add_note`, `merge_contacts` |
| `messages` (f-048) | `get_timeline` | — |
| `leads` | `list_leads` | `create_lead`, `move_lead_stage`, `assign_lead`, `set_next_action`, `archive_lead` |
| `segments` | `segment_contact_ids`, `preview_segment` | `save_segment`, `delete_segment`, `update_lifecycle_stages` |

## 4. Integrations

None.

## 5. Security

- Staff see only the contacts rule 7 allows; every function checks the role on the server.
- Bulk export is limited to the Owner and Manager, needs a fresh second factor (f-001 rule 15) and is audited; merge and delete are audited.
- Marketing consent is recorded with its date and source, and `do_not_contact` is checked by every sending feature before each message, with no exception; a merge never loosens either.

## 6. Text and languages

Every screen text, the built-in segment names and the stage names exist in English, French, German, Spanish and Italian; contact data is shown as entered.

## Links

- **Governs:** [[[default:adr-global/adr-single-contacts-table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md) (one contacts table); [[[default:shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation]]](C:/dev/project-library-global/shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation.md) (a lead and contact made together); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-insecure-direct-object-reference]]](C:/dev/project-library-global/security-global/threat-models/sec-insecure-direct-object-reference.md) (Staff reach only their own contacts); [[[default:security-global/threat-models/sec-data-exfiltration-bulk-export]]](C:/dev/project-library-global/security-global/threat-models/sec-data-exfiltration-bulk-export.md) (contact export); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (consent and marketing law); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (contact numbers and totals); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (the hourly lifecycle task); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (merge and import tasks); [[[default:anvil-docs/data-tables/csv-and-excel]]](C:/dev/project-library-global/anvil-docs/data-tables/csv-and-excel.md) (contact import and export); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the consent confirmation link); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (confirmation email and email messages); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (events that start follow-ups); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (imports can be paused); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (payment totals); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md).
- **Built from:** [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-016/tests]]](C:/dev/project-library-global/shared-features/shared-f-016/tests.md).
- **Topics:** contacts; database; marketing.
