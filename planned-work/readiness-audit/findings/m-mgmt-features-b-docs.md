---
title: "m-mgmt-features-b-docs"
doc-id: "mb-8d81ea19"
updated: "2026-12-24"
type: record
aliases: ["mb-8d81ea19"]
---
# Readiness audit — Mgmt features f-075 to f-081, and the descriptions of Mgmt

Paths are written from these roots:
- `MGMT` = `/mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library`
- `PLG` = `/mnt/c/dev/project-library-global`

Counts: high 1, medium 5, low 13.

---

## High

### planned-work/paddle-account-and-product — Paddle set up with one product at £119 only
- Kind: wrong
- Severity: high
- Evidence:
  - `MGMT/planned-work/paddle-account-and-product.md:8` "create the subscription product (£119 a month before tax, the annual price at 10 times the monthly price, assisted setup as a one-off price of one month's price)"
  - `PLG/docs-platform/project-suite-scope/mybizz-suite-design.md:12-17`: Mybizz-FDA "£45 a month; no annual plan"; three platform applications "£119 a month or £1,190 a year"; Enterprise "£299 a month or £2,990 a year"
  - `PLG/shared-features/shared-f-013/specification.md:14` "Each plan of each product is one Paddle price: monthly, annual, Enterprise monthly and Enterprise annual"
  - `MGMT/features/mb-5-mgmt-f-076/schema.md:59` "Paddle price id per product and plan, and assisted setup"
- Which side is right: the suite design, f-013 and f-076. Following the task as written creates no Mybizz-FDA price and no Enterprise price.
- Smallest correction: "create the subscription product (£119 a month before tax, the annual price at 10 times the monthly price, assisted setup as a one-off price of one month's price)" → "create one subscription product for each Mybizz product, with one price for each plan it sells, all before tax: Mybizz-CS, Mybizz-Subs and Mybizz-Ecom £119 a month and £1,190 a year, and Enterprise £299 a month and £2,990 a year; Mybizz-FDA £45 a month with no annual price; for each product, assisted setup as a one-off price of one month's price"

## Medium

### mb-5-mgmt-f-080 / f-077 — the incident notice to instances has no way to be sent
- Kind: contradiction
- Severity: medium
- Evidence:
  - `MGMT/features/mb-5-mgmt-f-080/specification.md:41` "each `active` or `suspended` client also gets an f-077 message without a second email"; role at line 56 is "Owner", with no fresh second factor
  - `MGMT/features/mb-5-mgmt-f-077/tests.md:23` "`send_message` is called only from the Messages screen, by the Mgmt Owner; `notify_user` only by f-078"
  - `MGMT/features/mb-5-mgmt-f-077/specification.md:38,43`: `send_message` needs "Owner, fresh second factor"; the only server-only senders listed are "`notify_user` (f-078)" (one user by email)
- Which side is right: f-080 (scope rule 8 requires the notice). f-077 lacks a server function for it. Technical.
- Smallest correction:
  - f-077 specification section 2: "Server-only: `notify_user` (f-078), " → "Server-only: `notify_user` (f-078), `notify_owners(client, texts)` (f-080: the same deliveries, the Owners as audience, no email), "
  - f-077-AT-12: "`notify_user` only by f-078;" → "`notify_user` only by f-078; `notify_owners` only by f-080;"
  - f-080 specification 1.4 step 4: "also gets an f-077 message without a second email" → "also gets an f-077 message through `notify_owners`, without a second email"

### mb-5-mgmt-f-076 — f-013 section 1.3 (which f-076 builds from) makes the client active before provisioning
- Kind: contradiction
- Severity: medium
- Evidence:
  - `PLG/shared-features/shared-f-013/specification.md:34` "Records the client's Paddle customer and subscription in the client registry and sets it active; provisioning starts"
  - `MGMT/features/mb-5-mgmt-f-070/specification.md:14` writes the `clients` row "with `state` `provisioning`"
  - `MGMT/features/mb-5-mgmt-f-071/scope.md:27` "The client is `active` only when every step has passed."
  - `MGMT/features/mb-5-mgmt-f-076/specification.md:8` takes the notification list from f-013 sections 1.3 to 1.6
- Which side is right: f-070 and f-071.
- Smallest correction: "in the client registry and sets it active; provisioning starts" → "in the client registry, in state `provisioning`, and starts provisioning (`mb-5-mgmt` f-070, f-071)"

### mb-5-mgmt-f-076 / f-075 — billing and limit rows of a client who has left are never deleted
- Kind: contradiction
- Severity: medium
- Evidence:
  - `MGMT/features/mb-5-mgmt-f-070/scope.md:33` registry record, amendment log and referrals are kept 10 years, then deleted; "nothing else about the client is kept"
  - `MGMT/features/mb-5-mgmt-f-070/specification.md:43` `purge_exited_clients` deletes the client, amendments, `client_jobs` and `referrals` rows only
  - `MGMT/features/mb-5-mgmt-f-071/specification.md:68` removal deletes release_instances, client_resources, client_settings_backups, client_health, client_events, health_alerts and client_jobs only
  - `client_billing` (`MGMT/features/mb-5-mgmt-f-076/schema.md:10`) and `client_limits` (`MGMT/features/mb-5-mgmt-f-075/schema.md:10`) are deleted nowhere
- Which side is right: f-070 rule 7. `client_billing` must survive removal, because f-076-AT-17 records a chargeback for an exited client; `client_limits` need not. Technical (decision 34 covers transaction records).
- Smallest correction:
  - f-071 specification 1.6 step 3: "`health_alerts` (f-073) and earlier `client_jobs` rows" → "`health_alerts` (f-073), `client_limits` (f-075) and earlier `client_jobs` rows"
  - f-070 specification 1.4 step 2: "and its `referrals` rows (f-076)" → "its `referrals` rows and its `client_billing` row (f-076)"
  - f-070 scope rule 7: "its registry record, amendment log and referrals" → "its registry record, amendment log, billing record and referrals"

### shared-f-012 adr-mybizz-management-visibility — `referrals` columns that do not exist
- Kind: wrong
- Severity: medium
- Evidence:
  - `PLG/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md:149` "`referrer_id` and `referred_id` (each a `client_id`), `state` (...), `registered_at`, `confirmed_at` and `used_at`"
  - `MGMT/features/mb-5-mgmt-f-076/schema.md:47-53` `referrer_id`, `client_id`, `state`, `first_transaction_id`, `used_transaction_id`, `created_at`, `updated_at`
- Which side is right: f-076 schema (the owner of the table).
- Smallest correction: "`referrer_id` and `referred_id` (each a `client_id`), `state` (`pending`, `confirmed`, `used` or `void`), `registered_at`, `confirmed_at` and `used_at`" → "`referrer_id` and `client_id` (the referring and the referred client), `state` (`pending`, `confirmed`, `used` or `void`), `first_transaction_id`, `used_transaction_id`, `created_at` and `updated_at`"

### docs-local/mb-5-mgmt-concept — "only AI and voice pause" if Mgmt stops
- Kind: wrong
- Severity: medium
- Evidence:
  - `MGMT/docs-local/mb-5-mgmt-concept.md:67` "If Mgmt stops, every instance keeps working. Only AI and voice on Mybizz's keys pause"
  - `PLG/shared-features/shared-f-046/scope.md:22` "Mgmt receives Meta's webhooks, checks their signature and passes each one at once to the instance" (and `MGMT/features/mb-5-mgmt-f-074/specification.md:49`)
  - `PLG/shared-features/shared-f-007/scope.md:21` Help messages wait in the instance when Mgmt cannot be reached
- Which side is right: the feature folders. Incoming WhatsApp messages also wait (Meta sends them again), as do Help, plan changes and domain record requests. A builder could treat the relay as non-critical.
- Smallest correction: "Only AI and voice on Mybizz's keys pause, and each instance falls back as f-022 and suite design section 5.2 set out." → "Only what passes through Mgmt waits: AI and voice on Mybizz's keys (each instance falls back as f-022 and suite design section 5.2 set out), incoming WhatsApp messages (Meta sends them again), new WhatsApp and Google Calendar connections, Help messages (kept in the instance and sent later), plan changes, the Paddle portal link and domain record requests."

## Low

### mb-5-mgmt-f-076 — `clients.assisted_setup` has no source
- Kind: missing
- Severity: low
- Evidence:
  - `MGMT/features/mb-5-mgmt-f-070/schema.md:33` `assisted_setup` written by f-070
  - `MGMT/features/mb-5-mgmt-f-070/specification.md:14` `create_client(registration, paddle_customer_id, paddle_subscription_id)` writes the row from `registrations`
  - `PLG/shared-features/shared-f-003/schema.md:14-31` `registrations` has no assisted-setup column
  - `MGMT/features/mb-5-mgmt-f-076/specification.md:22` "Assisted setup messages the developer."
- Which side is right: the column is wanted; f-076, which sees the Paddle payment, must pass it in. Technical.
- Smallest correction:
  - f-070 specification 1.1 step 1: "`create_client(registration, paddle_customer_id, paddle_subscription_id)`" → "`create_client(registration, paddle_customer_id, paddle_subscription_id, assisted_setup)`"
  - f-076 specification 1.2 step 1: "f-070 `create_client`," → "f-070 `create_client`, with `assisted_setup` true where the activating payment holds the assisted setup price,"

### mb-5-mgmt-f-076 — no task deletes `paddle_events` after 12 months
- Kind: missing
- Severity: low
- Evidence:
  - `MGMT/features/mb-5-mgmt-f-076/schema.md:29` "Kept 12 months"
  - `MGMT/features/mb-5-mgmt-f-076/specification.md:69` the tasks are `process_paddle_events`, `run_payment_steps`, `apply_plan_changes`, `reconcile_billing`, `write_summaries`; none deletes
- Which side is right: the schema.
- Smallest correction: "`reconcile_billing`, `write_summaries` (daily)." → "`reconcile_billing`, `write_summaries` (daily) and `purge_paddle_events`, which daily deletes `paddle_events` rows over 12 months old."

### planned-work/paddle-account-and-product — wrong section reference
- Kind: broken-reference
- Severity: low
- Evidence:
  - `MGMT/planned-work/paddle-account-and-product.md:8` "one test checkout with a price override, recorded in Client Billing section 2"
  - `PLG/shared-features/shared-f-013/specification.md:18` the sandbox confirmation is in section 1.1; section 2 (line 88) is "Server functions"
- Which side is right: f-013.
- Smallest correction: "recorded in Client Billing section 2" → "recorded in Client Billing section 1.1"

### shared-f-012 adr-mybizz-management-visibility — key reminders cover only two of the five key kinds
- Kind: wrong
- Severity: low
- Evidence:
  - `PLG/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md:115` "before each Hetzner or Ubicloud key is due for replacement"
  - `MGMT/features/mb-5-mgmt-f-074/scope.md:47` "Each Hetzner, Ubicloud, Paddle and Groq API key and the Polly keys are replaced every year; the developer is told 14 days before"
- Which side is right: f-074.
- Smallest correction: "before each Hetzner or Ubicloud key is due for replacement" → "before each Hetzner, Ubicloud, Paddle or Groq API key, or the Polly keys, is due for replacement"

### shared-f-012 adr-mybizz-management-visibility — says every heartbeat is stored
- Kind: wrong
- Severity: low
- Evidence:
  - `PLG/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md:79` "It stores each heartbeat in its client registry table"
  - `MGMT/features/mb-5-mgmt-f-073/scope.md:28` "updates the client's registry record (f-070) and its latest health figures; no history of heartbeats is kept"
- Which side is right: f-073.
- Smallest correction: "It stores each heartbeat in its client registry table," → "It keeps only the latest heartbeat's figures, on the client's registry record and health figures (`mb-5-mgmt` f-073 scope rule 4),"

### shared-f-012 adr-mybizz-management-visibility — fair-use check frequency
- Kind: wrong
- Severity: low
- Evidence:
  - `PLG/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md:110` "Continuous, and daily for sizes and monthly totals"
  - `MGMT/features/mb-5-mgmt-f-075/scope.md:27` "every 15 minutes. Email counts arrive once a day"; `PLG/specifications-global/spec-observability.md:82` database size "Every 15 minutes"
- Which side is right: f-075.
- Smallest correction: "Continuous, and daily for sizes and monthly totals" → "Every 15 minutes; email counts arrive once a day"

### specifications-global/spec-observability section 4 — broken status sentence; developer left off the storage notice
- Kind: wrong
- Severity: low
- Evidence:
  - `PLG/specifications-global/spec-observability.md:92` "reports a fault when the application fails when any heartbeat check fails"
  - `PLG/specifications-global/spec-observability.md:87` storage notice message: "Client"
  - `MGMT/features/mb-5-mgmt-f-073/scope.md:39` a warning goes into the daily summary; line 46 lists the fault conditions as alternatives
- Which side is right: f-073.
- Smallest correction: "when the application fails when any heartbeat check fails" → "when the application itself fails, when any heartbeat check fails"; and in line 87 "| Notice at 8 GB | Client |" → "| Notice at 8 GB | Client and developer |"

### shared-f-003 specification section 2 — a Mgmt refusal is missing from the errors
- Kind: missing
- Severity: low
- Evidence:
  - `PLG/shared-features/shared-f-003/specification.md:85` errors of `request_domain_records`: `not_allowed`, `invalid_mode`, `confirmation_needed`, `mgmt_unavailable`
  - `MGMT/features/mb-5-mgmt-f-071/specification.md:79` `domain_records` refuses "`zone_unavailable` when Mybizz cannot reach the zone"
- Which side is right: f-071.
- Smallest correction: "`confirmation_needed`, `mgmt_unavailable` |" → "`confirmation_needed`, `mgmt_unavailable`, `zone_unavailable` |"

### docs-platform/project-suite-scope/mybizz-schema-impact — names the retired `mb-1-fda-schema-scope.md`
- Kind: broken-reference
- Severity: low
- Evidence:
  - `PLG/docs-platform/project-suite-scope/mybizz-schema-impact.md:44` "PDLF builds its schema from `mb-1-fda-schema-scope.md`." The file does not exist; `PLG/planned-work/scoping-operation.md:41` says it was retired (last held at `0e84ff2`)
  - Same file, line 39: "Each scope lists the columns it applies where it applies fewer than all.", against lines 34-37 "tables applied whole"
- Which side is right: the retirement, and suite design section 4.
- Smallest correction: "PDLF builds its schema from `mb-1-fda-schema-scope.md`." → "PDLF builds its schema from the `schema.md` of each feature the register gives `mb-1-fda`."; delete "Each scope lists the columns it applies where it applies fewer than all."

### planned-work/mgmt-r2-bucket — bucket contents incomplete
- Kind: wrong
- Severity: low
- Evidence:
  - `MGMT/planned-work/mgmt-r2-bucket.md:8` "which holds Paddle's billing notifications"
  - `MGMT/features/mb-5-mgmt-f-070/scope.md:37` and `specification.md:47` the daily copy of Mgmt's records goes to the same bucket, under `records/`
- Which side is right: f-070.
- Smallest correction: "which holds Paddle's billing notifications." → "which holds Paddle's billing notifications (`paddle/`) and the daily copy of Mgmt's records (`records/`)."

### mb-5-mgmt-f-075, f-076, f-077 — test group codes given other meanings
- Kind: contradiction
- Severity: low
- Evidence:
  - `MGMT/features/mb-5-mgmt-f-075/tests.md:8`, `f-076/tests.md:8`, `f-077/tests.md:8` "Groups: LG languages, IN integration, SC security, BR business rules, DM data."
  - `PLG/test-suite/ts-catalogue.md:69,140,185` LG is Logic, BR is Browser, DM is Business domains
  - `PLG/docs-standard-global/docstd-feature-scoping.md:72` the group is `LG`, `IN`, `SC`, `BR` or `DM` "of `ts-catalogue.md`"
- Which side is right: ts-catalogue and the standard.
- Smallest correction: in the three files, "Groups: LG languages, IN integration, SC security, BR business rules, DM data." → "Groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md)."; then retag the rows: `BR` → `LG`; `DM` → `IN`; `LG` → `BR` (f-075-AT-13, f-076-AT-14, f-077-AT-03, AT-04, AT-06)

### mb-5-mgmt-f-080 — no test proves rule 9
- Kind: missing
- Severity: low
- Evidence:
  - `MGMT/features/mb-5-mgmt-f-080/scope.md:28` rule 9: reviewed within 14 days, kept 6 years
  - `MGMT/features/mb-5-mgmt-f-080/tests.md:22` f-080-AT-11 cites rule 9 but tests `steps_missing` on closing; no other test cites rule 9
- Which side is right: the standard (every rule has a test).
- Smallest correction: f-080-AT-11 Rule "9" → "5"; add "| f-080-AT-13 | An incident just closed; another closed 6 years and a day ago | Run `check_incidents` | The new one shows its review due 14 days after closing; the old one is deleted | 9 | LG |"

### mb-5-mgmt-f-079 — AT-11 cites the wrong rule
- Kind: wrong
- Severity: low
- Evidence: `MGMT/features/mb-5-mgmt-f-079/tests.md:22` "Signed in as Staff | Open Gateway | Refused | 7"; rule 7 (`scope.md:26`) is about counting spend. No scope rule limits the screen; specification 1.6 does.
- Which side is right: the specification; the test proves no scope rule.
- Smallest correction: Rule "7" → "—" (as f-076-AT-13 does)

---

## Read in full

| Folder or document | Result |
|---|---|
| `features/mb-5-mgmt-f-075` | 2 findings (both shared with other folders) |
| `features/mb-5-mgmt-f-076` | 5 findings |
| `features/mb-5-mgmt-f-077` | 2 findings (both shared with other folders) |
| `features/mb-5-mgmt-f-078` | clean |
| `features/mb-5-mgmt-f-079` | 1 finding |
| `features/mb-5-mgmt-f-080` | 2 findings |
| `features/mb-5-mgmt-f-081` (with `decisions`) | clean |
| `AGENTS.md`, `README.md` (MGMT) | clean |
| `docs-local/mb-5-mgmt-concept.md` | 1 finding |
| `planned-work/paddle-account-and-product.md` | 2 findings |
| `planned-work/mgmt-r2-bucket.md` | 1 finding |
| `planned-work/enter-pdlf.md`, `planned-work/ai-gateway-accounts.md` | clean |
| shared-f-012 `adr-mybizz-management-visibility` | 4 findings |
| shared-f-013 specification sections 4 and 5 | clean (1 finding in section 1.3, listed under f-076) |
| shared-f-011 `adr-automatic-resizing` | clean |
| shared-f-003 specification section 2 | 1 finding |
| `spec-observability` section 4 | 1 finding |
| `mybizz-schema-impact` | 1 finding |

Limits of this audit:
- The `planned-work` folder could not be listed. The four files above are the ones search returned.
- Two empty `true` commands were run in Bash by mistake, against the instruction. They changed nothing.
