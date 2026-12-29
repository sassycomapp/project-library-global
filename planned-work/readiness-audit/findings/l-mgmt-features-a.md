---
title: "l-mgmt-features-a"
doc-id: "mb-4651262b"
updated: "2026-12-24"
type: record
aliases: ["mb-4651262b"]
---
# Readiness audit: mb-5-mgmt features f-070 to f-074 and adaptations f-001-a, f-002-a, f-006-a, f-010-a

Path roots:
- `M/` = /mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/
- `S/` = /mnt/c/dev/project-library-global/shared-features/

Counts: high 2, medium 5, low 4.

---

### mb-5-mgmt-f-071 — New client never writes `ses`, and its write of `r2_bucket` is refused
- Kind: contradiction
- Severity: high
- Evidence:
  - M/mb-5-mgmt-f-071/specification.md:32: "Writes `mgmt_endpoint` and `r2_bucket` (f-004) and creates the wizard steps". No step of 1.2 writes `ses`. The `email` step (:27) creates the SES tenant and records only the tenant ARN.
  - S/shared-f-018/specification.md:15: "the region, tenant, configuration set and prefix are the `config` key `ses` (f-004)", set "At New client".
  - S/shared-f-004/specification.md:70: "A key marked \"Mgmt only\" is written only through the management endpoint (f-012). f-004 registers the action `set_platform_config(key, value)`, which accepts only such a key".
  - S/shared-f-004/schema.md:110-111: `r2_bucket` and `ses` are not marked "Mgmt only" (only `mgmt_endpoint` :114 and `whatsapp_available` :115 are).
  - S/shared-f-012/specification.md:18-27: no other management action writes either key.
  - S/shared-f-008/specification.md:100: "`config` key `r2_bucket` (f-004) | `r2_service` | Mgmt at New client".
- Which side is right: f-018 and f-008 (the instance needs both keys, or it can send no email and reach no bucket). Technical.
- Smallest correction:
  - S/shared-f-004/schema.md:110: "the keys are platform credentials (f-002) | f-008" → "the keys are platform credentials (f-002); Mgmt only | f-008"
  - S/shared-f-004/schema.md:111: "the keys are platform credentials (f-002) | f-018" → "the keys are platform credentials (f-002); Mgmt only | f-018"
  - M/mb-5-mgmt-f-071/specification.md:32: "Writes `mgmt_endpoint` and `r2_bucket` (f-004)" → "Writes `mgmt_endpoint`, `r2_bucket` and `ses` (f-004) with `set_platform_config`"

### mb-5-mgmt-f-070 — `restore_records` can never succeed: Mgmt is never empty when the Owner calls it
- Kind: wrong
- Severity: high
- Evidence:
  - M/mb-5-mgmt-f-070/specification.md:49: "`restore_records(date)` (Owner, fresh second factor) reads that day's file into Mgmt only when every Mgmt table it holds is empty, else refuses `not_empty`".
  - M/mb-5-mgmt-f-070/specification.md:47 and scope.md:37: the file holds every Mgmt table except the Vault, so `users`, `activity_log`, `config` and `rate_limits` are in it.
  - To call it, the Owner must exist and be signed in: M/mb-5-mgmt-f-001-a/scope.md:16 (Owner account made at set-up); S/shared-f-001/specification.md:50 (a sign-in writes `login`). `run_health_checks` also runs every minute (M/mb-5-mgmt-f-073/specification.md:21) and keeps `health_checks_last_run` in `config` (M/mb-5-mgmt-f-073/schema.md:72).
  - M/mb-5-mgmt-f-070/tests.md:27 (AT-16): "An empty Mgmt | `restore_records` with a fresh second factor | Every table as in the copy" cannot pass.
- Which side is right: scope rule 9 (restore only into a Mgmt with no records) is right; the specification's table-by-table emptiness test is not buildable. Technical.
- Smallest correction: M/mb-5-mgmt-f-070/specification.md:49: "reads that day's file into Mgmt only when every Mgmt table it holds is empty, else refuses `not_empty`" → "reads that day's file into Mgmt only while Mgmt holds no `clients` and no `registrations` row, else refuses `not_empty`; rows made since set-up (`users`, `activity_log`, `config`, `rate_limits`) are replaced by the file's"

### mb-5-mgmt-f-071 — Exit leaves per-client rows that the rules say must go; billing row has no stated fate
- Kind: contradiction
- Severity: medium
- Evidence:
  - M/mb-5-mgmt-f-070/scope.md:33 (rule 7): "its registry record, amendment log and referrals are kept 10 years ... nothing else about the client is kept."
  - M/mb-5-mgmt-f-071/scope.md:41 (rule 11): "Only the records f-070 keeps, and the job that removed the client, remain." tests.md:24 (AT-13) tests this.
  - M/mb-5-mgmt-f-071/specification.md:68 deletes `release_instances`, `client_resources`, `client_settings_backups`, `client_health`, `client_events`, `health_alerts`, `client_jobs` only. `client_limits` (M/mb-5-mgmt-f-075/schema.md:10-16), `client_moves` (M/mb-5-mgmt-f-074/schema.md:41-45) and `client_billing` (M/mb-5-mgmt-f-076/schema.md:10-16) are never deleted, also not by the 10-year purge (f-070 specification.md:43).
  - M/mb-5-mgmt-f-076/tests.md:28 (AT-17): a chargeback for an exited client "is recorded"; chargebacks are recorded in `client_billing` (f-076 schema.md:22).
- Which side is right: `client_limits` and `client_moves` are working rows and go at exit (rule 11). `client_billing` holds chargebacks, a transaction record (10 years, decision 34), and f-076 still writes it after exit, so it must be kept. Technical.
- Smallest correction:
  - M/mb-5-mgmt-f-071/specification.md:68: "`release_instances` (f-072), `client_resources`" → "`release_instances` (f-072), `client_moves` (f-074), `client_limits` (f-075), `client_resources`"
  - M/mb-5-mgmt-f-070/scope.md:33: "its registry record, amendment log and referrals are kept 10 years" → "its registry record, amendment log, referrals and billing row (`client_billing`, f-076) are kept 10 years"
  - M/mb-5-mgmt-f-070/specification.md:43: "and its `referrals` rows (f-076)" → "and its `referrals` and `client_billing` rows (f-076)"

### mb-5-mgmt-f-070 — Restore relies on a Vault copy that no document defines
- Kind: broken-reference
- Severity: medium
- Evidence:
  - M/mb-5-mgmt-f-070/specification.md:49: "the Vault is restored from its own copy (`mb-5-mgmt-f-002-a`)."
  - M/mb-5-mgmt-f-002-a/scope.md:10-20 has no copy of the Vault (no specification or schema in the folder); S/shared-f-002 defines none; M/mb-5-mgmt-f-070/scope.md:37: "all its tables, except the Vault".
- Which side is right: f-002-a and f-070 scope: there is no Vault copy. After a restore, Mybizz's keys and every management token and OAuth state key are gone and must be re-made. Technical.
- Smallest correction: M/mb-5-mgmt-f-070/specification.md:49: "the Vault is restored from its own copy (`mb-5-mgmt-f-002-a`)." → "the Vault is not in the copy: the Owner enters Mybizz's keys again, and each client's platform credentials are then replaced as `mb-5-mgmt-f-071` 1.7 sets out."

### mb-5-mgmt-f-072 — Previous digest has no column, and a test copy would overwrite the client's digest
- Kind: missing
- Severity: medium
- Evidence:
  - M/mb-5-mgmt-f-072/specification.md:31: "Store the previous and new digest in `client_resources` (f-071)."
  - M/mb-5-mgmt-f-071/schema.md:38: only `image_digest`; no column for the previous one. Schema :30: "One row per client".
  - M/mb-5-mgmt-f-072/specification.md:37 moves each Enterprise test copy by the same method (1.3). A test copy has no row of its own, so its new digest would replace the live container's, which `align_instances` (:52) and a container move (M/mb-5-mgmt-f-074/specification.md:26) read.
- Which side is right: the f-072 specification needs the previous digest (rollback :45, build answer :16); the schema must hold it. Technical.
- Smallest correction:
  - M/mb-5-mgmt-f-071/schema.md, after line 38, add: "| `previous_digest` | string | The image before the last move; written by f-072 |"
  - M/mb-5-mgmt-f-072/specification.md:31: "Store the previous and new digest in `client_resources` (f-071)." → "Store the previous and new digest in `client_resources` (f-071); for an Enterprise test copy, store the previous digest in its `release_instances` row only."

### mb-5-mgmt-f-072 — Rule "no move without a fresh copy" cannot be met by an Enterprise test copy
- Kind: contradiction
- Severity: medium
- Evidence:
  - M/mb-5-mgmt-f-072/scope.md:32: "No instance is moved without a fresh copy of its data in its bucket (f-008)." specification.md:29: "Call `pre_release_backup` (f-008)"; :33: an instance that fails it "is not moved"; :37 moves "each Enterprise test copy".
  - S/shared-f-011/specification.md:28: "the test copy holds no key to the client's bucket; the nightly storage run and every bucket action are skipped (f-008)". Also spec-client-instance-hosting.md:269.
- Which side is right: f-011 and the hosting specification; a test copy can have no copy and needs none (hosting :274: `refresh_test_copy` rebuilds it). Technical.
- Smallest correction:
  - M/mb-5-mgmt-f-072/scope.md:32: "No instance is moved without" → "No client instance is moved without"
  - M/mb-5-mgmt-f-072/specification.md:29: "Call `pre_release_backup` (f-008)." → "Call `pre_release_backup` (f-008), except for an Enterprise test copy, which holds no key to a bucket (f-011)."

### mb-5-mgmt-f-002-a — Mgmt's Vault entries have no registered names, so the Vault refuses them
- Kind: missing
- Severity: medium
- Evidence:
  - S/shared-f-002/scope.md:22: "Every Vault entry has a registered name. A feature that keeps a credential registers its names in `schema.md` ... The Vault refuses any other name."
  - M/mb-5-mgmt-f-002-a/scope.md:12 lists the provider keys with no names; the folder has no schema.md. Only `client_{reference}_mgmt_bearer_token` (scope.md:13) and `client_{reference}_oauth_state_key` (M/mb-5-mgmt-f-074/schema.md:64) are named.
  - M/mb-5-mgmt-f-074/schema.md:57: `platform_keys.name` is "The Vault name of the key", a name defined nowhere.
- Which side is right: shared f-002 rule 3. Technical.
- Smallest correction: add M/mb-5-mgmt-f-002-a/schema.md registering one name for each key of rule 1 and each other secret Mgmt keeps there (for example the Paddle notification secret, f-076 specification.md:88; the runner job key, f-074 specification.md:14; the database address and provisioning role, f-074 specification.md:35; the Meta app secret and verify token, f-074 specification.md:41; the R2 token, f-070 specification.md:82).

### mb-5-mgmt-f-070 — `suspend_reason` "empty unless suspended", but exit sets it while the state is `exiting`
- Kind: contradiction
- Severity: low
- Evidence: M/mb-5-mgmt-f-070/schema.md:29: "empty unless `suspended`". M/mb-5-mgmt-f-071/specification.md:39: `suspend_client` sets `suspend_reason`; "An exiting client's `state` stays `exiting`"; :51 calls it with reason `exit`.
- Which side is right: f-071 (the reason ranking of f-071 rule 5 needs the value). Technical.
- Smallest correction: M/mb-5-mgmt-f-070/schema.md:29: "empty unless `suspended`" → "empty unless `suspended`, `exiting` or `exited`"

### mb-5-mgmt-f-070 — `clients.assisted_setup` has no source
- Kind: missing
- Severity: low
- Evidence: M/mb-5-mgmt-f-070/schema.md:33: "`assisted_setup` | bool | f-070". specification.md:14: `create_client` takes the registration and Paddle ids and writes from the `registrations` row, which has no such column (S/shared-f-003/schema.md:16-31). Only f-076 learns it from Paddle (M/mb-5-mgmt-f-076/specification.md:22: "Assisted setup messages the developer"), and `amend_client` refuses a field another feature owns (f-070 specification.md:20).
- Which side is right: f-076 is the feature that has the fact. Technical.
- Smallest correction:
  - M/mb-5-mgmt-f-070/schema.md:33: "| `assisted_setup` | bool | f-070 |" → "| `assisted_setup` | bool | f-076 |"
  - M/mb-5-mgmt-f-076/specification.md:22: "then `plan`, `price_currency`," → "then `plan`, `price_currency`, `assisted_setup`,"

### mb-5-mgmt-f-071 — New client never sets `credentials_replaced_at`, which the yearly replacement reads
- Kind: missing
- Severity: low
- Evidence: M/mb-5-mgmt-f-071/specification.md:73: starts a job for each client "whose `credentials_replaced_at` is over 364 days old". No step of 1.2 (:22-35) sets it, so an empty value is never due (scope rule 12: replaced once a year).
- Which side is right: scope rule 12. Technical.
- Smallest correction: M/mb-5-mgmt-f-071/specification.md:35: "`state` `active` through `amend_client`" → "`state` `active` through `amend_client`; sets `client_resources.credentials_replaced_at`"

### mb-5-mgmt-f-002-a — Says an instance holds only the Google client; it also holds the Meta app id and configuration id
- Kind: contradiction
- Severity: low
- Evidence: M/mb-5-mgmt-f-002-a/scope.md:12: "A client instance holds none of them except the Google calendar client" (the list includes "the Meta app"); tests.md:12: "the instance holds only the Google calendar client". M/mb-5-mgmt-f-074/specification.md:41 and S/shared-f-002/specification.md:18: the instance also holds `meta_app_id` and `meta_config_id`.
- Which side is right: f-074 and shared f-002 (the instance needs both ids for Embedded Signup). Technical.
- Smallest correction:
  - scope.md:12: "except the Google calendar client, as a platform credential" → "except the Google calendar client and the Meta app id and configuration id, as platform credentials"
  - tests.md:12: "the instance holds only the Google calendar client" → "the instance holds only the Google calendar client and the Meta app id and configuration id"

---

## Folders read in full

(A finding is counted under the folder named in its heading.)

- mb-5-mgmt-f-070: 4
- mb-5-mgmt-f-071: 3
- mb-5-mgmt-f-072: 2
- mb-5-mgmt-f-073: clean
- mb-5-mgmt-f-074: clean
- mb-5-mgmt-f-001-a: clean
- mb-5-mgmt-f-002-a: 2
- mb-5-mgmt-f-006-a: clean
- mb-5-mgmt-f-010-a: clean
