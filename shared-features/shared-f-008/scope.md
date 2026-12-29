---
title: "shared-f-008-scope"
updated: "2026-12-28"
doc-id: "mb-e89a0d33"
type: feature
tags: ["hosting", "database", "personal data and law"]
aliases: ["mb-e89a0d33"]
---
# shared-f-008 — Scope

## Purpose

The client's data is safe, small in the application and always the client's own. Every night the instance copies its data to the client's own storage, where no one can delete the copies; history leaves the working tables for the same storage; and the client can look at that history, export everything at any time, and leave with all of it.

## Parts

f-008 has no parts.

## Rules

### The client's storage

1. Each client has one Cloudflare R2 bucket, in a free Cloudflare account in the client's own name, as [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) sets out. The bucket, its lock rules and its token are created by Mgmt at New client (`mb-5-mgmt` f-071). The token is a platform credential (f-002, decision 25), never a Vault entry.
2. Only `r2_service` reaches the bucket. The bucket's folders are those of specification 1.1; nothing is written outside them.

### Backups

3. Every night, at 01:00 by the business's time zone, the instance copies every data table, with its media files except the media library's images (f-029 rule 4, decision 33), to `backups/daily/`; the copy made on Sunday is also written to `backups/weekly/`. The last 7 daily and 4 weekly copies are kept, each locked for its retention period (7 and 28 days), so no key, Mybizz's included, can delete or overwrite it.
4. A copy is also made before each release (`mb-5-mgmt` f-072), kept as a daily copy.
5. Each copy carries a manifest of its tables and row counts. Mgmt checks every day that the night's copy arrived, with the right date and a plausible size, and a monthly restore drill loads one client's copy into a scratch instance on its own server (`mb-5-mgmt` f-073; [[[default:specifications-global/spec-observability]]](C:/dev/project-library-global/specifications-global/spec-observability.md) section 4).
6. A restore is done by Mybizz at the Owner's request through Help (f-007): Mybizz chooses the copy and the tables, the instance restores them, and the Owner is told when it is done. A restore is recorded in the audit trail.

### History outside the tables

7. Records past their time in the working tables move to the bucket in the same nightly run, after the backup. Each feature registers its own: the audit trail after 30 days (f-001 rule 22), webhook records after 30 days (`webhook_log`), consent records after 30 days (f-026), email bodies after 90 days (f-018). A moved row is written to the bucket before it is deleted, or, where its feature keeps an index row, before its body is emptied. Each move names how long the bucket keeps what it moved, from the retention periods of [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md), and the nightly run deletes bucket history past that period.
8. Webhook payloads are written to the bucket on receipt and kept for 10 years, as transaction records; the tables keep only the `webhook_log` index row and the state the event produced. The payloads of the WhatsApp and SMS message channels are not kept: the `messages` row is the record.

### Viewing and exporting

9. The Owner views history from the bucket on the Settings Data tab (f-004): the audit trail, webhook records and the list of backups, by period.
10. The Owner exports all the data at any time: every data table as CSV in one archive, leaving out sample rows (f-015), written to `exports/` and offered for download for 24 hours. The export runs in the background and is recorded in the audit trail.

### Leaving Mybizz

11. When the client leaves, the instance writes the exit export to `exports/` at Mgmt's request: every data table as CSV without sample rows (f-015), every email still in the instance with its attachments, the accounting export (f-035), the instance's `encryption_key` and the Vault's contents decrypted (f-002). The exit itself is run by Mgmt (`mb-5-mgmt` f-071).

## Limits

- The database service's own backup (restore to any minute for 7 days) belongs to hosting (f-011).
- What each feature moves, and when, is that feature's rule; f-008 runs the move.
- The Clear sample data button on the Data tab belongs to f-015.

## Depends on

- f-001: the audit trail.
- f-002: the bucket token and the Vault contents at exit.
- f-004: the Data tab and the `r2_bucket` key.
- `mb-5-mgmt` f-071, f-072 and f-073: the bucket, releases and the daily check.

## Links

- **Governs:** [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (retention periods and exit); [[[default:specifications-global/spec-observability]]](C:/dev/project-library-global/specifications-global/spec-observability.md) (the daily check of each copy); [[[default:security-global/infrastructure/sec-backup-recovery-integrity]]](C:/dev/project-library-global/security-global/infrastructure/sec-backup-recovery-integrity.md) (locked copies and the restore drill).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the audit trail); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the bucket token and the Vault contents at exit); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the Data tab and the r2_bucket key); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md) (the database service's own backup); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows left out of exports); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md) (the accounting export at exit); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-008/tests]]](C:/dev/project-library-global/shared-features/shared-f-008/tests.md).
- **Topics:** hosting; database; personal data and law.
