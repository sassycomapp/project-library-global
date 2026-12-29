---
title: "shared-f-008-specification"
updated: "2026-12-28"
doc-id: "mb-8aa3b5ea"
type: feature
tags: ["hosting", "database", "security", "personal data and law"]
aliases: ["mb-8aa3b5ea"]
---
# shared-f-008 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The bucket's folders

| Folder | Holds | Written by |
|---|---|---|
| `backups/daily/{date}/` | The daily copy: one gzip JSON Lines file per table, the media files except the media library's images (f-029), and `manifest.json` | The nightly run |
| `backups/daily/{date}-release-{HHMMSS}/` | A pre-release copy (rule 4), under the same 7-day lock | `pre_release_backup` |
| `backups/weekly/{date}/` | The Sunday copy, as above | The nightly run |
| `history/{table}/{year}/{month}/` | Rows moved out of the tables, as JSON Lines | The nightly run |
| `audit/{year}/{month}/` | `activity_log` rows older than 30 days | The nightly run (f-001) |
| `financial-audit/{year}/{month}/` | `financial_audit_log` rows older than 30 days | The nightly run (f-035) |
| `webhooks/{sender}/{year}/{month}/` | Raw webhook payloads, except those of the WhatsApp and SMS message channels | Each webhook endpoint, on receipt |
| `email/messages/{address}/{year}/{month}/`, `email/attachments/` | Email bodies and attachments | f-018 |
| `whatsapp/media/{year}/{month}/` | Images and PDF documents received on WhatsApp, kept with their message (f-048) | f-046 |
| `expenses/receipts/` | Expense receipts | f-035 |
| `disputes/{dispute_id}/` | Submitted dispute evidence packs | f-036 |
| `downloads/{file_id}/` | Digital products sold, and files a product feature restricts to its paying customers; private; uploaded and served by signed addresses only (decision 36) | f-041; product features |
| `work/{work_order_id}/` | Briefs and delivered files of work ordered as a deliverable; private; served by signed addresses only | Product features |
| `returns/{return_id}/` | Customers' photos of returned goods; private; served by signed addresses only; deleted 90 days after the return ends | Product features |
| `feeds/{feed_id}` | The latest product feed file, replaced hourly; read only through the feed's own address | Product features |
| `consents/{policy_key}/{year}/{month}/` | Consent records moved out of the table | The nightly run (f-026) |
| `legal/{policy_key or slug}/` | Published policy versions | f-026 |
| `captures/` | Files offered for download by a lead form | f-020 |
| `exports/` | Data exports and the exit export | `start_export`, `exit_export` |

`{date}` is the business's local date. The lock rules on `backups/daily/` (7 days) and `backups/weekly/` (28 days) are set by Mgmt with the bucket, and so is the bucket's one CORS rule: method `PUT` only, from the instance's own origins (the client's domain and its Mybizz address), header `Content-Type`, max age 3600 seconds, for f-041's browser uploads; no other method or origin.

### 1.2 The nightly run

1. One scheduled task, `nightly_storage_run`, runs every hour in UTC. It acts when the business's local hour is 01 or later and `storage_runs` holds no nightly run for that local date, so a clock change never runs it twice or skips it. It never acts in an Enterprise test copy (f-011).
2. **Backup:** every data table is written to `backups/daily/{date}/`, page by page, with the media files of its media columns; the `files` rows of `kind` `image` are copied without their media files, whose originals the client keeps (decision 33); `manifest.json` lists each table's row count and the files' sizes, and is written last. On Sunday the same copy is written to `backups/weekly/{date}/`. Copies beyond the last 7 daily and 4 weekly are deleted once their lock has ended.
3. **History moves:** each move registered with `register_archive(table, age_days, folder, mode)` runs in turn. `mode` is `move` (write the rows to the folder, then delete them) or `body` (write the body to the folder, empty it, keep the row as the index). A row is deleted or emptied only after its write is confirmed.
4. **History deletion:** objects in each registered folder, raw payloads in `webhooks/` and dispute evidence packs in `disputes/` (f-036) (10 years each), older than their period in the bucket are deleted; the periods are those of the regulatory compliance baseline, named in the table below.
5. **Table retention:** data requests closed for 2 years and tasks completed more than 90 days ago (f-021 rule 18) are deleted, and rows f-009 marked with an end date that has passed are deleted or anonymised (f-009 specification 1.3 step 4).
6. The run writes one `storage_runs` row per step with its counts and outcome; a failed step is retried at the next hour, and its failure shows on the dashboard's errors card (f-005) and raises a `backup_failed` item (f-049 `raise_item`).

Registered moves:

| Table | After | Folder | Mode | Kept in the bucket | Feature |
|---|---|---|---|---|---|
| `activity_log` | 30 days | `audit/` | `move` | 2 years (audit logs) | f-001 |
| `financial_audit_log` | 30 days | `financial-audit/` | `move` | Never deleted while the instance exists (Baseline) | f-035 |
| `webhook_log` | 30 days | `history/webhook_log/` | `move` | 10 years (transactions) | f-008 |
| `consents` | 30 days | `consents/{policy_key}/` | `move` | 2 years for cookie consent, 7 years for acceptance of the Terms and Conditions and the Privacy Policy, 10 years for the acceptances of f-037's keys | f-026 |
| `email_messages` (`body_text`, `body_html`) | 90 days | `email/messages/` | `body` | As long as its row; deleted with it (f-018) | f-018 |

### 1.3 Pre-release copy and restore

1. Mgmt calls `pre_release_backup` through the management endpoint (f-012) before a release reaches the instance; it writes a copy as 1.2 step 2 into its own folder, `backups/daily/{date}-release-{HHMMSS}/`, and returns its manifest. Pre-release copies are not counted among the last 7 daily copies and are deleted once their lock has ended.
2. Mgmt calls `restore_from_backup(copy, tables)`; the instance checks the copy's manifest, empties each chosen table and loads it from the copy in one background task (for `files`, only the rows not of `kind` `image`, which stay as they are), compares row counts with the manifest, applies again every erasure made since the copy (f-009 `reapply_erasures`), writes `data_restored` to the audit trail, and notifies the Owner.

3. `backup_status`, called by Mgmt daily, returns the latest daily copy's date, its manifest's table row counts and file sizes, and the business's local date.
4. `restore_drill` runs only where the `restore_drill` platform setting is on, and otherwise refuses `not_drill`. It loads the latest daily copy into the empty scratch database, image rows of `files` included, and returns each table's manifest count and loaded count; it sends, records and erases nothing. While the setting is on, scheduled tasks do nothing and `r2_service` refuses every write and delete.

### 1.4 History view and export

1. `list_history(kind, start, end, cursor)` lists the bucket's objects of one kind (`audit`, `financial_audit`, `webhooks`, `backups`) for the period and returns their rows, 50 at a time, read from the bucket.
2. `start_export` starts a background task that writes every data table as CSV into one zip file in `exports/`, records it in `data_exports`, and emails the Owner when it is ready. `get_export_link` returns a signed download address valid for 24 hours.
3. `exit_export`, called by Mgmt (f-071), writes the exit contents of rule 11 into `exports/exit-{date}/`, reads back the size of every file written, and returns the manifest; a file missing or of the wrong size makes the call fail.

**The closing page.** While `account_state` is suspended with reason `exit`, the Owner opens `storage.ExitForm`: it says that the account is closing and the data is copied into the business's own storage, warns that the exit export holds the saved keys, which are to be changed once the account is closed, says that the website's images are not included, and offers a fresh export (`start_export`, `get_export_link`) and Help.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_history` | Owner | `kind`, `start`, `end`, `cursor` | Rows from the bucket | `not_allowed`, `bad_range`, `storage_unavailable` |
| `start_export` | Owner, fresh second factor (f-001 rule 15) | — | The export's id | `not_allowed`, `fresh_second_factor_needed`, `export_running`, `demo_read_only` |
| `get_export_link` | Owner | `export` | A signed address valid 24 hours | `not_allowed`, `not_ready`, `expired` |
| `get_export_status` | Owner | — | The latest export, its state and end time | `not_allowed` |

Called by Mgmt through the management endpoint (f-012): `pre_release_backup`, `restore_from_backup`, `exit_export`, `storage_check`, `backup_status`.

Called by the server's runner, inside the server, on a restore drill's scratch instance: `restore_drill`.

Server-only functions:

| Function | Used by | Does |
|---|---|---|
| `r2_service` (`put`, `get`, `list`, `delete`, `signed_url`, `signed_upload_url`, `head`, `read_range`) | Every feature that stores in the bucket | The only access to the bucket, with the platform credential (f-002 `get_platform_secret`) |
| `register_archive` | f-001, f-018, f-026, f-008 | Registers a history move (1.2 step 3) |
| `nightly_storage_run` | Scheduled task, hourly in UTC | 1.2 |
| `storage_check` | f-003's `storage` step (mb-1-fda), Mgmt | Writes, reads and deletes a test object outside `backups/`, and confirms the lock rules exist |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| Every data table | The backup; `start_export`; `exit_export` | `restore_from_backup` |
| `storage_runs` | `nightly_storage_run`; f-005's errors card | `nightly_storage_run`, `pre_release_backup`, `restore_from_backup` |
| `data_exports` | `get_export_link` | `start_export` |
| `activity_log` (f-001), `webhook_log` (`authoritative-schema`), `consents` (f-026), `email_messages` (f-018) | The history moves | The history moves (delete or empty the body) |
| `config` key `r2_bucket` (f-004) | `r2_service` | Mgmt at New client |

## 4. Integrations

- Cloudflare R2 through its S3-compatible API, with the bucket-only token.
- Mgmt, through the management endpoint (f-012), for the pre-release copy, restore, exit export and storage check.

## 5. Security

- **Role scope:** the Owner only, as section 2.
- **Fresh second factor:** a data export (f-001 rule 15).
- **Credential:** the bucket token is a platform credential read with `get_platform_secret`; it reaches only this bucket.
- **Locked copies:** no key can delete or overwrite a copy before its lock ends (test RL-18).
- **Download:** an export's address is signed, expires after 24 hours and is shown only to the Owner.
- **Audited:** every export, restore and exit export.
- **Exit export:** it holds the decrypted Vault; the Owner is told to change those keys once the instance is closed (f-071), and that the website's images are not in the export, since the client holds the originals (f-029 rule 4).

## 6. Text and languages

The Data tab, the history view, the export email and every message of f-008 exist in English, French, German, Spanish and Italian, in the user's language (f-006). CSV column names are the tables' own column names and are not translated.

## Links

- **Governs:** [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (retention periods of bucket history); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/infrastructure/sec-backup-recovery-integrity]]](C:/dev/project-library-global/security-global/infrastructure/sec-backup-recovery-integrity.md) (locked copies); [[[default:security-global/threat-models/sec-data-exfiltration-bulk-export]]](C:/dev/project-library-global/security-global/threat-models/sec-data-exfiltration-bulk-export.md) (full exports and the signed link); [[[default:security-global/infrastructure/sec-audit-log-integrity]]](C:/dev/project-library-global/security-global/infrastructure/sec-audit-log-integrity.md) (audit rows moved to the bucket); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (the nightly run, in UTC); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (exports run in the background); [[[default:anvil-docs/data-tables/csv-and-excel]]](C:/dev/project-library-global/anvil-docs/data-tables/csv-and-excel.md) (tables written as CSV); [[[default:anvil-docs/other-concepts/working-with-files/media/files-on-disk]]](C:/dev/project-library-global/anvil-docs/other-concepts/working-with-files/media/files-on-disk.md) (building the archive files); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (the management endpoint); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (consent records and policy versions in the bucket); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md) (the financial audit log folder); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md) (dispute evidence folder); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md) (product download folder); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (WhatsApp media folder); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-008/shared-f-008-schema]]](C:/dev/project-library-global/shared-features/shared-f-008/shared-f-008-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-008/tests]]](C:/dev/project-library-global/shared-features/shared-f-008/tests.md).
- **Topics:** hosting; database; security; personal data and law.
