---
title: "shared-f-008-tests"
updated: "2026-12-28"
doc-id: "mb-7a68ba95"
type: test
tags: ["testing", "hosting"]
aliases: ["mb-7a68ba95"]
---
# shared-f-008 — Acceptance tests

Shared by every product that uses f-008. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-008-AT-01 | A new instance | Read the Vault and the settings file | The bucket token is a platform credential in the settings file, not a Vault entry | 1 | SC |
| f-008-AT-02 | Every server module | Search for R2 calls | Only `r2_service` reaches the bucket; nothing is written outside the folders of 1.1 | 2 | BR |
| f-008-AT-03 | A business in `Europe/Paris` | The night of a Sunday | One daily copy and one weekly copy are written after 01:00 local time, each with a manifest whose row counts match the tables | 3 | IN |
| f-008-AT-04 | A locked daily copy | Delete it with the instance's token, then with Mybizz's Cloudflare user | Both are refused (RL-18) | 3 | SC |
| f-008-AT-05 | Eight daily copies whose locks have ended | Run the nightly run | The oldest is deleted; 7 remain | 3 | BR |
| f-008-AT-06 | The night the clocks go back in `Europe/London` | Hourly runs through the night | One nightly run for that date | 3 | BR |
| f-008-AT-07 | A release due | Mgmt calls `pre_release_backup` | A copy with its manifest is written under `backups/daily/` before the release | 4 | IN |
| f-008-AT-08 | Mgmt's daily check | One client's copy missing | Mgmt reports it the same day | 5 | IN |
| f-008-AT-09 | A copy and a damaged `contacts` table | Mgmt calls `restore_from_backup` for `contacts` | The table's row count matches the manifest; `data_restored` is in the audit trail; the Owner is notified | 6 | DM |
| f-008-AT-10 | Audit rows 31 days old | The nightly run | They are in `audit/` and no longer in `activity_log` | 7 | BR |
| f-008-AT-11 | The bucket unreachable during a move | The nightly run | No row is deleted; the step is `failed` and retried next hour; the errors card shows it | 7 | BR |
| f-008-AT-12 | An email 91 days old | The nightly run | Its body is in `email/messages/`, its row stays with the body empty | 7 | BR |
| f-008-AT-13 | A Stripe webhook | It arrives | The payload is in `webhooks/stripe/`, with a `webhook_log` row pointing to it | 8 | IN |
| f-008-AT-14 | Audit rows moved to the bucket | The Owner opens the Data tab's audit history for that month | The rows show, read from the bucket | 9 | LG |
| f-008-AT-15 | Signed in as Manager | Call `list_history` | Refused with `not_allowed` | 9 | SC |
| f-008-AT-16 | Signed in as Owner | Start an export, then use the link after 25 hours | The zip holds every table as CSV; the email arrives; the late link is refused with `expired` | 10 | BR |
| f-008-AT-17 | The test client instance | Mgmt calls `exit_export` | `exports/exit-{date}/` holds every table as CSV, the emails and attachments, the accounting export, `encryption_key` and the decrypted Vault | 11 | DM |
| f-008-AT-18 | The Data tab | Open it in each of the five languages | Every label and message is in that language | — | LG |
| f-008-AT-19 | Audit history in the bucket 2 years and 1 day old, and a Stripe payload 6 years old | The nightly run | The audit objects are deleted; the payload stays | 7, 8 | BR |
| f-008-AT-20 | A scratch instance with `restore_drill` on, and a live instance | Call `restore_drill` on each; let an hour pass on the scratch instance | The scratch counts match the manifest and nothing is sent or written to the bucket; the live call is refused with `not_drill` | 5 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-008/specification]]](C:/dev/project-library-global/shared-features/shared-f-008/specification.md).
- **Topics:** testing; hosting.
