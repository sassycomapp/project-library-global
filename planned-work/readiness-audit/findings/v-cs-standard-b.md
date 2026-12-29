---
title: "v-cs-standard-b"
doc-id: "mb-01569e6b"
updated: "2026-12-24"
type: record
aliases: ["mb-01569e6b"]
---
# Audit: Mybizz-CS standard documents, group B

Paths: L = /mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/ ; G = /mnt/c/dev/project-library-global/
24 findings: 3 high, 16 medium, 5 low. None needs David (no INTENT findings).
For replacement scripts: on an inline `OLD:` / `NEW:` line, strip exactly one outer backtick from each end; inner backticks belong to the text. Multi-line text is in fenced blocks.

---

## HIGH

### integration-architecture — the schedule table disagrees with the authority
- Kind: contradiction
- Severity: high
- Evidence: L [[[mb-3-cs-project-library:docs-standard-local/integration-architecture]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-standard-local/integration-architecture.md):136-162, for example line 148 "| Campaign enrolment | `server_marketing/campaign_tasks` | Hourly |", line 154 "| Automatic tasks | ... | Daily 03:00 |" and line 162 "Times are in the business's time zone." Against G [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md):113-130 and L [[[mb-3-cs-project-library:docs-local/mb-3-cs-architecture-reference]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/mb-3-cs-architecture-reference.md):94-120 ("Schedule (UTC)"; `send_due_campaigns` every 15 minutes, `expire_quotes` hourly, `expire_packages` hourly once per local date). The table omits many tasks every client instance must carry (Vault summary and key age, Help outbox, rate limits, SES and Stripe event retries, anonymous chats, escalation, exchange rates, stock holds and others).
- Which side is right, and why: the architecture reference (build authority) and the global specification. Schedules run in UTC (f-005 specification 1.1).
- Smallest correction: replace the whole block under `### Scheduled` (lines 138-162).

OLD:
```
| Task | Module | Schedule | Purpose |
|---|---|---|---|
| Heartbeat to Mgmt | `server_management/heartbeat_tasks` | Every 15 minutes | [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) section 1.5 |
| Usage report to Mgmt | `server_management/heartbeat_tasks` | Daily, with a heartbeat | [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) section 1.5 step 2; Mybizz-CS registers its last booking date |
| Payment hold expiry | `server_bookings/booking_tasks` | Every 5 minutes | Release `pending` bookings older than 30 minutes, with their slot and resource |
| Webhook reconciliation | `server_payments/webhook_tasks` | Every 5 minutes | Retry `webhook_log` rows not yet processed; a late payment for a released booking follows the late-payment rule (`DESIGN.md`, Booking Status Lifecycle) |
| Appointment reminders | `server_bookings/booking_tasks` | Every 15 minutes | Send the 24-hour and 1-hour reminders that fall due, each once |
| Scheduled blog posts | `server_blog/blog_tasks` | Every 15 minutes | Publish posts whose `scheduled_at` has passed |
| Automation rules | `server_automation/automation_tasks` | Every 15 minutes | Evaluate automations, act, record each run |
| Integration retry queue | `server_shared/retry_queue` | Every 15 minutes | Retry queued SES and R2 calls; notify the Owner after repeated failure |
| Campaign enrolment | `server_marketing/campaign_tasks` | Hourly | Process active enrolments, send the next email |
| Dashboard summaries | `server_analytics/summary_tasks` | Hourly | Refresh `daily_summary`, `service_performance`, `practitioner_performance` |
| Marketing metrics and alerts | `server_analytics/summary_tasks` | Daily 02:00 | Campaign metrics, marketing alerts (UF-25) |
| Lifecycle stages | `server_customers` via `summary_tasks` | Daily 02:00 | Recalculate contact status and segments |
| Overdue invoices | `server_payments/invoice_tasks` | Daily 03:00 | Mark unpaid invoices past due as `overdue`; email the reminder |
| Expired quotes | `server_sales/quote_tasks` | Daily 03:00 | Mark sent quotes past `valid_until` as `expired` |
| Automatic tasks | `server_automation/automation_tasks` | Daily 03:00 | Follow-up tasks from enquiries without a booking |
| Package expiry | `server_packages/package_tasks` | Daily 04:00 | Notify customers before expiry; lapse expired sessions |
| Nightly storage run | `server_storage/storage_tasks` | Hourly, acting at 01:00 | The backup, then the history moves of `activity_log`, `webhook_log`, `consents` and email bodies ([[[default:shared-features/shared-f-008/specification]]](C:/dev/project-library-global/shared-features/shared-f-008/specification.md) section 1.2) |
| Consent files | `server_storage/storage_tasks` | Daily 01:40 | Delete cookie files older than 2 years and acceptance files older than 7 years (f-026) |
| Trash | `server_inbox/inbound_tasks` | Daily 01:45 | Delete Trash older than 30 days (f-018) |
| Demo reset (demo apps only) | `server_shared/demo_service` | Daily 00:30 | As [[[default:shared-features/shared-f-014/specification]]](C:/dev/project-library-global/shared-features/shared-f-014/specification.md) section 1.3 |
| Scheduled reports | `server_analytics/summary_tasks` | Daily 06:00 | Email the reports each user has scheduled (f-005) |

Times are in the business's time zone.
```
NEW:
```
Every App 3 carries the scheduled tasks of [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) section 6 and of `mb-3-cs-architecture-reference.md` section 2, which give each task's name, schedule and feature. Schedules run in UTC; a task that depends on the business's local date or time runs hourly and acts once per local date.
```

### integration-architecture and client-storage — platform credentials placed in the Vault
- Kind: contradiction
- Severity: high
- Evidence: L integration-architecture.md:19 "Client's Vault (scoped keys); Mgmt (account access)", :20 "| Client's Vault |", :89 "Mgmt writes them into the instance's Vault"; L client-storage.md:8 "The bucket credentials are in the client's Vault." Against G [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md):18 (`aws_*` and `r2_*` keys are App Server secrets from the settings file, read by `get_platform_secret`), arch ref section 5 step 3, and integration-architecture's own lines 28 and 91.
- Which side is right, and why: decision 25 and f-002.
- Smallest correction:

integration-architecture OLD: `| Mybizz; one SES tenant per client | Client's Vault (scoped keys); Mgmt (account access) |`
NEW: `| Mybizz; one SES tenant per client | Client's settings file, as platform credentials (scoped keys); Mgmt (account access) |`

integration-architecture OLD: `Mybizz is a member with R2 access | Client's Vault |`
NEW: `Mybizz is a member with R2 access | Client's settings file, as platform credentials |`

integration-architecture OLD: `Mgmt writes them into the instance's Vault through the management endpoints at provisioning, and keeps no copy.`
NEW: `Mgmt writes them into the client's settings file as platform credentials (f-002).`

client-storage OLD: `Each client's own Cloudflare R2 buckets, in a Cloudflare account`
NEW: `Each client's own Cloudflare R2 bucket, in a Cloudflare account`

client-storage OLD: `The bucket credentials are in the client's Vault.`
NEW: `The bucket credentials are platform credentials in the client's settings file (f-002).`

### spec-test-specification — the booking tests call the wrong functions
- Kind: wrong
- Severity: high
- Evidence: L [[[mb-3-cs-project-library:specifications-local/spec-test-specification]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/specifications-local/spec-test-specification.md):38 `get_booking_context`, :41 `get_available_slots`, :45 "Call 3 (`confirm_booking`) processes payment and creates booking", :177 `get_available_slots()`. Against G [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md) section 2: `get_free_times` and `create_booking` (Anyone); `confirm_booking` is team only; no `get_available_slots` or `get_booking_context`. L DESIGN.md Booking Design names `get_free_times` and `create_booking`.
- Which side is right, and why: f-031 specification.
- Smallest correction:

OLD: `Booking form loads with service list from Call 1 (`get_booking_context`)`
NEW: `Booking form loads with service list from the first server call`

OLD: `(from Call 2 `get_available_slots`)`
NEW: `(from Call 2 `get_free_times`)`

OLD: `Call 3 (`confirm_booking`) processes payment and creates booking`
NEW: `Call 3 (`create_booking`) creates the booking as `pending` and opens Stripe Checkout in the page; the payment webhook confirms it`

OLD: `**Scenario:** `get_available_slots()` takes longer than 30 seconds`
NEW: `**Scenario:** `get_free_times()` takes longer than 30 seconds`

---

## MEDIUM

### globals-contract — current_order names a table that does not exist
- Kind: broken-reference
- Severity: medium
- Evidence: L [[[mb-3-cs-project-library:docs-standard-local/globals-contract]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-standard-local/globals-contract.md):100 "`app_tables.orders` row". The schema has no `orders` table; f-040 owns `sales_orders`.
- Which side is right, and why: the feature schema.
- Smallest correction:

OLD: `| **Type** | `app_tables.orders` row or `None` |`
NEW: `| **Type** | `app_tables.sales_orders` row or `None` |`

### globals-contract — booking flow state names functions that do not exist
- Kind: wrong
- Severity: medium
- Evidence: L globals-contract.md:175 "the response of `get_booking_context`", :177-178 "reserves it at `confirm_booking`" / "`confirm_booking` re-checks". G shared-f-031 specification 1.3 step 2 and section 2: `create_booking` does this; `confirm_booking` is the team's confirmation.
- Which side is right, and why: f-031 specification.
- Smallest correction:

OLD: `| `cached_context` | `dict` or `None` — the response of `get_booking_context` |`
NEW: `| `cached_context` | `dict` or `None` — the service, its practitioners and its intake form, loaded once (`DESIGN.md` Booking Design, round-trip 1) |`

OLD: `reserves it at `confirm_booking`.`
NEW: `reserves it at `create_booking`.`

OLD: `- `confirm_booking` re-checks the slot`
NEW: `- `create_booking` re-checks the slot`

### globals-contract and integration-architecture — deposit and invoice offered for delivered work
- Kind: contradiction
- Severity: medium
- Evidence: L globals-contract.md:185 order `payment_option` (`full`, `deposit`, `invoice`); L integration-architecture.md:45-53 offers deposit, pay on the day and invoice "at booking or ordering" (f-031, f-055). Against L [[[mb-3-cs-project-library:features/mb-3-cs-f-055/scope]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/features/mb-3-cs-f-055/scope.md) rule 1 (paid in full at ordering) and L [[[mb-3-cs-project-library:docs-local/user-flows]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/user-flows.md) UF-09 step 3 ("delivered work takes no deposit and no invoice terms").
- Which side is right, and why: f-055 and UF-09.
- Smallest correction:

globals-contract OLD: `| **Type** | `dict` — `service` (row), `brief` (`str`), `attachments` (list of media), `payment_option` (`full`, `deposit`, `invoice`) |`
NEW: `| **Type** | `dict` — `service` (row), `brief` (`str`), `attachments` (list of media) |`

integration-architecture OLD: `### Payment options (f-031, f-055, f-032)`
NEW:
```
### Payment options (f-031, f-055, f-032)

A delivered-work order (f-055) is paid in full at ordering; the options other than paying in full are for bookings.
```

### spec-test-specification — four rows of the form access matrix are wrong
- Kind: contradiction
- Severity: medium
- Evidence: L spec-test-specification.md:216, 217, 229, 231. Against G shared-f-016 specification section 2 (`get_contact`: Staff for their own, rule 7), shared-f-032 section 2 (`record_manual_payment`: Owner, Manager, Admin) with arch ref section 9 (Invoices, always), shared-f-017 (`save_quote`, `send_quote`: Staff for own leads), shared-f-035 (`save_expense`: Owner, Manager, Admin; scope rule 11).
- Which side is right, and why: the feature specifications.
- Smallest correction:

OLD: `| ContactViewerForm | ✅ | ✅ | ✅ | ❌ | ❌ |`
NEW: `| ContactViewerForm | ✅ | ✅ | ✅ | ✅ (own only) | ❌ |`

OLD: `| InvoiceListForm | ✅ | ✅ | ❌ | ❌ | ❌ |`
NEW: `| InvoiceListForm | ✅ | ✅ | ✅ | ❌ | ❌ |`

OLD: `| QuoteEditorForm | ✅ | ✅ | ✅ | ❌ | ❌ |`
NEW: `| QuoteEditorForm | ✅ | ✅ | ✅ | ✅ (own leads) | ❌ |`

OLD: `| ExpenseEditorForm | ✅ | ✅ | ❌ | ❌ | ❌ |`
NEW: `| ExpenseEditorForm | ✅ | ✅ | ✅ | ❌ | ❌ |`

### spec-test-specification — decorator pattern does not exist
- Kind: wrong
- Severity: medium
- Evidence: L spec-test-specification.md:253-263 `@authenticated_endpoint(roles=['Owner', 'Manager', 'Admin'])`, "Any function without one is a bug." G shared-f-001 specification section 2: the decorators are `require_role(*roles)` and `require_permission(flag)`; role values are lower case; G [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) ST-02 allows a public list (`get_free_times`, `create_booking` are for Anyone).
- Which side is right, and why: f-001 and ST-02.
- Smallest correction:

OLD: `Every server function must have an RBAC decorator.`
NEW: `Every server function carries f-001's access decorator, or is on the public list (test ST-02).`

OLD: `@authenticated_endpoint(roles=['Owner', 'Manager', 'Admin'])`
NEW: `@require_role('owner', 'manager', 'admin')`

OLD:
```
**Test:** Grep all server functions in `server_*/` for `@authenticated_endpoint` or equivalent
decorator. Any function without one is a bug.
```
NEW:
```
**Test:** Grep all server functions in `server_*/` for `@require_role` or `@require_permission`.
A function without one is a bug unless its feature specification gives it to Anyone.
```

### spec-test-specification — acceptance tests that cannot pass as written
- Kind: wrong
- Severity: medium
- Evidence (L spec-test-specification.md against the authority):
  - :102 and :128 `processed=True/False`: `webhook_log` has `status`, no `processed` column.
  - :144 "next hourly run": f-019 `send_due_campaigns` runs every 15 minutes.
  - :157 "`health_log` with status `"unhealthy"`": f-002 specification section 2, a failed credential read logs an error code; `health_log` is written by the heartbeat.
  - :170, :173 "Existing contact updated", "logged for manual review": f-016 1.1 step 2 fills only empty fields and records `update_suggested`.
  - :276 "with scope `all`": `email_suppressions` has no scope column (email, email_hash, reason).
- Which side is right, and why: the feature specifications and schema.
- Smallest correction:

OLD: `- `webhook_log` row has `processed=True` and no `error_message``
NEW: `- `webhook_log` row has `status` `processed` and no `error_message``

OLD: `- `webhook_log` row created with `processed=False``
NEW: `- `webhook_log` row created with `status` `received``

OLD: `- Failed contact retried on next hourly run`
NEW: `- Failed contact retried on a later run of the 15-minute send task`

OLD: `- Error logged in `health_log` with status `"unhealthy"``
NEW: `- An error code is logged in `error_log``

OLD: `- Existing contact updated (not rejected)`
NEW: `- Existing contact kept (not rejected); only its empty fields are filled`

OLD: `- Name discrepancy logged for manual review`
NEW: `- The different name is recorded on the timeline as `update_suggested``

OLD: `holds the address with scope `all``
NEW: `holds the address with its reason`

### deployment-procedures and observability-requirements — promise a retry queue and alert that do not exist
- Kind: contradiction
- Severity: medium
- Evidence: L deployment-procedures.md:177 "outgoing email is queued in each instance's retry queue and sent when sending returns"; L observability-requirements.md:89 "An integration call (Amazon SES, R2) still failing after its retries | Email to the Owner and a notice on the Dashboard". Against G shared-f-018 specification 1.3 step 5 (a failed send writes `email_log` `failed`; the caller shows its fallback), no retry task in either schedule, shared-f-005 1.2 and 1.3 (no such alert; errors card for channel and backup errors), shared-f-008 1.2 step 6. (The same promise at integration-architecture.md:147 is removed by the first finding; line 109 is already listed elsewhere.)
- Which side is right, and why: f-018, f-005, f-008.
- Smallest correction:

deployment-procedures OLD: `outgoing email is queued in each instance's retry queue and sent when sending returns;`
NEW: `an email sent meanwhile is recorded as failed (`email_log`), and the calling feature shows its own fallback (f-018 specification 1.3 step 5);`

observability-requirements OLD: `| An integration call (Amazon SES, R2) still failing after its retries | Email to the Owner and a notice on the Dashboard |`
NEW: `| A failed nightly storage step, or a failing channel | The Dashboard's errors card (f-005); a failed storage step also raises a `backup_failed` item (f-049) |`

### observability-requirements — webhook record retention is wrong
- Kind: contradiction
- Severity: medium
- Evidence: L observability-requirements.md:140 "`webhook_log` rows | 90 days | Deleted", :142 "R2, for the life of the client", :145 "nightly audit archive task". Against G shared-f-008 specification 1.2 steps 3-4 and the registered moves (`webhook_log`: 30 days, moved to `history/webhook_log/`, kept 10 years; raw payloads kept 10 years; one `nightly_storage_run`).
- Which side is right, and why: f-008.
- Smallest correction:

OLD: `| `webhook_log` rows | 90 days | Deleted; the payloads stay in R2 |`
NEW: `| `webhook_log` rows | 30 days | Moved to the client's R2 bucket nightly (f-008), kept 10 years |`

OLD: `| Webhook payloads | — (never in the tables) | R2, for the life of the client |`
NEW: `| Webhook payloads | — (never in the tables) | R2, for 10 years |`

OLD: `Retention clean-up runs with the nightly audit archive task.`
NEW: `Retention clean-up runs with the nightly storage run (f-008).`

### integration-architecture — storage table rows disagree with f-008
- Kind: contradiction
- Severity: medium
- Evidence: L integration-architecture.md:97 "release and migration backups are kept for 30 days", :98 "When the history is created | current state only", :105 "`consents/{document}/...`" with no 10-year class. Against G shared-f-008 specification 1.1, 1.2 and 1.3 step 1 (pre-release copy deleted once its 7-day lock ends; history moved by the nightly run; folder `consents/{policy_key}/`; 10 years for f-037's acceptances).
- Which side is right, and why: f-008.
- Smallest correction:

OLD: `the release and migration backups are kept for 30 days`
NEW: `a pre-release copy is deleted once its 7-day lock ends`

OLD: `| History records | `history/{table}/` | When the history is created | current state only |`
NEW: `| History rows | `history/{table}/{year}/{month}/` | Nightly, by the storage run | the rows still within the table's period |`

OLD: ``consents/{document}/{year}/{month}/``
NEW: ``consents/{policy_key}/{year}/{month}/``

OLD: `cookie files deleted after 2 years, acceptance files after 7 years`
(line 105 and the block of the first finding both contain "7 years"; this exact string occurs only on line 105)
NEW: `cookie files deleted after 2 years, acceptance files after 7 years, and after 10 years for the acceptances of f-037's keys`

### observability-requirements and spec-test-specification — heartbeat contents are wrong
- Kind: contradiction
- Severity: medium
- Evidence: L observability-requirements.md:125-126 ("instance status ... last error, queued retries"; "Every heartbeat also carries ... the client's AI and voice spend for the month"); L spec-test-specification.md:309 "Send heartbeats with ... AI spend". Against G shared-f-012 specification 1.5 (field table) and G [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) point 4 (AI and voice spend is counted by Mgmt's gateway).
- Which side is right, and why: f-012 and the ADR.
- Smallest correction:

observability OLD: `- Contents: instance status, release version, schema fingerprint, background task status, error count since the last heartbeat, last error, queued retries.`
NEW: `- Contents: release version, schema fingerprint, errors and task failures in the last 15 minutes, the background tasks running, database size, last team sign-in, events waiting and dropped, account state (f-012 specification 1.5).`

observability OLD: `- Every heartbeat also carries the client database's size and the client's AI and voice spend for the month.`
NEW: `- AI and voice spend is counted by Mgmt's AI and voice gateway, not sent by the instance.`

spec-test OLD: `Send heartbeats with a database size of 1.1 GiB, then 2.1 GiB, and AI spend of £5.70, then £16.90`
NEW: `Send heartbeats with a database size of 1.1 GiB, then 2.1 GiB; count AI spend of £5.70, then £16.90, at Mgmt's AI and voice gateway`

### integration-architecture — booking times shown in the wrong time zone
- Kind: contradiction
- Severity: medium
- Evidence: L integration-architecture.md:189 "A customer booking from another time zone sees the times in the business's time zone". G shared-f-031 specification 1.2 step 4: the public booking page shows the visitor's own time zone, with a switch to the business's.
- Which side is right, and why: f-031.
- Smallest correction:

OLD: `- A customer booking from another time zone sees the times in the business's time zone, labelled with it.`
NEW: `- The public booking page shows times in the visitor's own time zone, named, with a switch to the business's; in-person meetings show the business's time zone (f-031 specification 1.2).`

### spec-calendar-feature — calendar times in the user's time zone
- Kind: contradiction
- Severity: medium
- Evidence: L spec-calendar-feature.md:169 and :323 "user's time zone". Against G [[[default:adr-global/adr-timezone-utc-storage-display-conversion]]](C:/dev/project-library-global/adr-global/adr-timezone-utc-storage-display-conversion.md), shared-f-031 specification header (business time zone); `users` has no time zone column.
- Which side is right, and why: the ADR and f-031.
- Smallest correction:

OLD: `All times are stored in UTC and shown in the signed-in user's time zone.`
NEW: `All times are stored in UTC and shown in the business's time zone (`business_profile.timezone`).`

OLD: `- Times display in the user's time zone.`
NEW: `- Times display in the business's time zone.`

### spec-calendar-feature — the controller code would fail: no "show cancelled" control
- Kind: missing
- Severity: medium
- Evidence: L spec-calendar-feature.md:160 (cancelled shown only when "show cancelled" is on) and :274 `show_cancelled=self.show_cancelled,`; the component tree (:72-74) has no such control and nothing sets `self.show_cancelled` (AttributeError). G shared-f-031 1.11 step 2 takes `show_cancelled`.
- Which side is right, and why: technical.
- Smallest correction:

OLD:
```
    │   └── dd_resource (DropdownMenu)               "All resources" + each room/equipment; hidden when the client has no resources
```
NEW:
```
    │   ├── dd_resource (DropdownMenu)               "All resources" + each room/equipment; hidden when the client has no resources
    │   └── cb_show_cancelled (Checkbox)             "Show cancelled"
```
OLD: `show_cancelled=self.show_cancelled,`
NEW: `show_cancelled=self.cb_show_cancelled.checked,`

OLD: `- `DropdownMenu` (`dd_`) for filters, `DatePicker` (`dp_`) for go-to-date`
NEW:
```
- `DropdownMenu` (`dd_`) for filters, `DatePicker` (`dp_`) for go-to-date
- `Checkbox` (`cb_`) for the show-cancelled filter
```

### pol-development — says the Anvil agent prepares schema changes
- Kind: contradiction
- Severity: medium
- Evidence: L [[[mb-3-cs-project-library:policy-local/pol-development]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/policy-local/pol-development.md):53 "used for two jobs ... preparing schema changes". Against G [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) section 2.4 (Claude edits `anvil.yaml`), G [[[default:docs-platform/mo-ui-production]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) section 2 (the Anvil agent only wires forms).
- Which side is right, and why: the global specification and method.
- Smallest correction:

OLD: `used for two jobs: wiring`
NEW: `used for one job: wiring`

OLD: `, and preparing schema changes from `schema-migration-log.md` (Step 17). The agent cannot apply a schema change; the developer applies every schema change in the Data Tables view through **Resolve**.`
NEW: `. Claude Code writes every schema change into `anvil.yaml` with the `anvil-yaml` skill (Step 17), and the developer applies it in the Data Tables view through **Resolve**.`

### adr-blank-client-template — App 3's tables taken from the wrong list
- Kind: wrong
- Severity: medium
- Evidence: L [[[mb-3-cs-project-library:adr-local/adr-blank-client-template]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/adr-local/adr-blank-client-template.md):16 and :28 "the full schema of `authoritative-schema.md`". G [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) holds only the rules and the tables no feature owns; L arch ref section 2: "every table of the features in the register's Mybizz-CS column".
- Which side is right, and why: the architecture reference.
- Smallest correction:

OLD: `defines the full schema of `authoritative-schema.md`, from which`
NEW: `defines every table Mybizz-CS applies (`mb-3-cs-architecture-reference.md` section 2), from which`

OLD: `| The table definitions of `authoritative-schema.md` | Yes |`
NEW: `| The table definitions of every Mybizz-CS table (reference section 2) | Yes |`

### backup-and-recovery — says files are not copied
- Kind: wrong
- Severity: medium
- Evidence: L backup-and-recovery.md:21 "The client's files ... already live in its R2 bucket and are not copied again." G shared-f-008 specification 1.2 step 2: each backup includes the media files of the tables' media columns; only the media library's images are left out.
- Which side is right, and why: f-008.
- Smallest correction:

OLD: `The client's files, archived rows and email bodies already live in its R2 bucket and are not copied again.`
NEW: `Archived rows, email bodies and files already held in the bucket are not copied again. Each nightly copy includes the media files of the tables' media columns, except the media library's images.`

---

## LOW

### globals-contract — wrong feature switch key
- Kind: wrong
- Severity: low
- Evidence: L globals-contract.md:46 `comments_enabled`; G shared-f-004 specification 1.4: `enable_comments`.
- Which side is right, and why: f-004 and the `business_profile` schema.
- Smallest correction:

OLD: `| **Type** | `dict` — `marketing_enabled`, `blog_enabled`, `comments_enabled` (all `bool`) — or `None` |`
NEW: `| **Type** | `dict` — `marketing_enabled`, `blog_enabled`, `enable_comments` (all `bool`) — or `None` |`

### integration-architecture — open events and a `processed` column that do not exist
- Kind: wrong
- Severity: low
- Evidence: L integration-architecture.md:127 "sets `processed`", :170 "(bounce, complaint, open, click)". G shared-f-018 1.1 step 2 and f-019 1.5 step 2 (no open events, decision 31); `webhook_log` has `status`.
- Which side is right, and why: decision 31 and the schema.
- Smallest correction:

OLD: `and sets `processed`. A duplicate delivery`
NEW: `and sets the row's `status` to `processed`. A duplicate delivery`

OLD: `| Apply an SES event (bounce, complaint, open, click) |`
NEW: `| Apply an SES event (delivery, bounce, complaint, click) |`

### spec-calendar-feature — column attributed to the wrong document
- Kind: broken-reference
- Severity: low
- Evidence: L spec-calendar-feature.md:226 "bookings.payment_status (authoritative-schema.md)"; `bookings` is owned by shared-f-031.
- Which side is right, and why: the schema ownership rule.
- Smallest correction:

OLD: `# bookings.payment_status (authoritative-schema.md)`
NEW: `# bookings.payment_status (shared-f-031 schema.md)`

### spec-test-specification — broken table row and footer naming files that do not exist
- Kind: broken-reference
- Severity: low
- Evidence: L spec-test-specification.md:294 has five cells in a four-column table; :318-320 names test-specifications.md, spec-testing.md and testing-standards.md, none of which exists.
- Which side is right, and why: technical.
- Smallest correction:

OLD: `a Manager does not see the tab | BR-10 |`
NEW: `a Manager does not see the tab (BR-10) |`

OLD:
```
*Test Specification (Canonical) v2.0 — consolidated from test-specifications.md into
spec-testing.md. testing-standards.md's content is superseded by testing-methodology-standards.md
(Standards Library) and is not duplicated here.*
```
NEW:
```
*End of file — Test Specification*
```

### adr-schema-scope-reduction — practitioner called provider
- Kind: wrong
- Severity: low
- Evidence: L [[[mb-3-cs-project-library:adr-local/adr-schema-scope-reduction]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/adr-local/adr-schema-scope-reduction.md):39 "`is_provider` ... `provider_id`"; the columns are `users.is_practitioner` and `practitioner_id`. (The ADR is marked superseded.)
- Which side is right, and why: the schema; a Provider is an outside service.
- Smallest correction:

OLD: `Providers are not resources: a provider is a user with `is_provider` set, linked as `provider_id``
NEW: `Practitioners are not resources: a practitioner is a user with `is_practitioner` set, linked as `practitioner_id``

---

## Outside this group (seen while checking; not counted)

- G [[[default:specifications-global/spec-testing-methodology-standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) uses the same `@authenticated_endpoint` pattern.
- G [[[default:anvil-docs/ai-agent/anvil-ai-agent]]](C:/dev/project-library-global/anvil-docs/ai-agent/anvil-ai-agent.md) still says the Anvil agent prepares schema changes.
- G shared-f-018 specification 1.3 check 6 stops a demo email to "another address", while shared-f-014-AT-08 expects the prospect to receive the confirmation of a booking made for a sample customer; confirm the redirect is stated.

---

## Documents read in full

(A finding covering two documents is counted under each.)

docs-standard-local
- api-specification.md: clean (headings only)
- backup-and-recovery.md: 1
- client-storage.md: 1
- data-retention-schedule.md: clean (headings only)
- deployment-procedures.md: 1
- globals-contract.md: 4
- incident-response-plan.md: clean
- integration-architecture.md: 7
- notification-system.md: clean (headings only)
- observability-requirements.md: 3
- onboarding-implementation-plan.md: clean (headings only)
- third-party-services-register.md: clean (headings only)
- vault-implementation.md: clean

guides-local
- README.md, client-user-guide.md, client-onboarding-guide.md, faq.md, video/README.md: clean

adr-local
- README.md: clean
- adr-blank-client-template.md: 1
- adr-common-feature-reads-trade-data.md: clean
- adr-crm-package-replaces-marketing.md: clean
- adr-schema-scope-reduction.md: 1

specifications-local
- README.md: clean
- spec-calendar-feature.md: 3
- spec-test-specification.md: 6

policy-local
- pol-development.md: 1
