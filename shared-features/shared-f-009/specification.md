---
title: "shared-f-009-specification"
updated: "2026-12-28"
doc-id: "mb-41c2bb6b"
type: feature
tags: ["security", "personal data and law", "database"]
aliases: ["mb-41c2bb6b"]
---
# shared-f-009 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Rate limiting

1. `check_rate(identifier, limit, window)` counts the attempt in `rate_limits` inside one transaction and raises `RateLimited` past the limit; the caller's message is "Too many attempts, try again in {minutes} minutes".
2. Every server function's role decorator calls it with `user:{id}` (100 a minute); every unauthenticated function and HTTP endpoint with `ip:{address}` (10 a minute) (spec-security section 3), except an endpoint whose feature sets a limit of its own, and an endpoint that has already checked its caller's token or signature.
3. `clean_rate_limits` runs every hour and deletes rows whose `reset_time` has passed.

### 1.2 Events to Mgmt

1. A background task that fails, or an unhandled exception, is written to `error_log`; when it passes the threshold of [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) section 1.4 it is pushed to Mgmt as an event (f-012), with no personal data (rule 4).

### 1.3 Data requests

1. Each feature that holds personal data registers it with `register_personal_data(table, find_fn, erase_mode, keep_for, bucket_fn)`: how to find a person's rows by email address, how to find and erase the history it keeps in the client's bucket (`bucket_fn`), and whether erasure deletes them (`delete`), makes them anonymous (`anonymise`), or keeps them for the Baseline's period (`keep`, with `keep_for`).
2. The Owner records a request (`record_data_request`); `find_subject` gathers the person's rows from every registration into `subject_rows` and shows them.
3. **Access and portability:** `run_access_export` writes one zip of the person's rows and their bucket history, as JSON and CSV per table, to `exports/data-request-{id}/` and returns a signed link valid 24 hours (f-008).
4. **Erasure:** `run_erasure` applies each registration's mode inside one background task. Kept rows are marked with their end date, and f-008's nightly run deletes or anonymises them when it passes. Each registration's `bucket_fn` erases the person's history in the bucket the same way. The request records what was done; `subject_email` is replaced by `subject_email_hash`, `subject_name` and `subject_rows` are emptied; `data_erased` is written to the audit trail with the request id only.
5. **Restriction:** `set_restriction` sets `restricted` on the request; `is_restricted(email)` reads it, and f-019, f-021, f-022 and f-048 call it before any marketing, automatic message or AI processing.
6. `restore_from_backup` (f-008) calls `reapply_erasures(since)` after loading: for each erasure done after the copy, it finds restored rows whose lower-case email hashes to `subject_email_hash` and erases them again.
7. A Customer's portal request (`request_my_data`, f-025) creates an `access` or `erasure` request with `received_via` `portal` and notifies every active Owner.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_data_requests` | Owner | `status` | Requests with their deadlines | `not_allowed` |
| `record_data_request` | Owner | `kind`, `subject_email`, `subject_name`, `received_at`, `received_via` | The request | `not_allowed`, `field_invalid` |
| `find_subject` | Owner | `request` | The person's rows, per table | `not_allowed` |
| `run_access_export` | Owner, fresh second factor | `request` | A signed link | `not_allowed`, `fresh_second_factor_needed` |
| `run_erasure` | Owner, fresh second factor | `request` | — | `not_allowed`, `fresh_second_factor_needed`, `demo_read_only` |
| `set_restriction` | Owner; lifting needs a fresh second factor | `request`, `on` | — | `not_allowed`, `fresh_second_factor_needed` |
| `extend_data_request` | Owner | `request`, `months` (1 or 2), `reason` | The new deadline | `not_allowed`, `too_late`, `too_long` |
| `close_data_request` | Owner | `request`, `status`, `outcome` | — | `not_allowed` |
| `request_my_data` | Customer | `kind` (`access` / `erasure`) | — | `not_allowed`, `request_open` |

Server-only functions:

| Function | Used by | Does |
|---|---|---|
| `check_rate` | Every server function and HTTP endpoint; f-001, f-002, f-003, f-007 | 1.1 |
| `clean_rate_limits` | Scheduled task, hourly | 1.1 step 3 |
| `register_personal_data` | Every feature holding personal data | 1.3 step 1 |
| `reapply_erasures(since)` | f-008's restore | 1.3 step 6 |
| `is_restricted(email)` | f-019, f-021, f-022, f-048 | 1.3 step 5 |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `rate_limits` | `check_rate` | `check_rate`, `clean_rate_limits` |
| `data_requests` | `list_data_requests`, `reapply_erasures`, `is_restricted` | Every data request function |
| Every registered table | `find_subject`, `run_access_export` | `run_erasure` |
| `error_log` (`authoritative-schema`) | The event push | Failures and exceptions |
| `activity_log` (f-001) | — | `data_erased`, `data_request_recorded`, `data_exported` |

## 4. Integrations

- Mgmt, through f-012, for error events.
- The client's bucket, through f-008, for access exports.

## 5. Security

- **Role scope:** as section 2; data requests are the Owner's only.
- **Fresh second factor:** access exports, erasure and lifting a restriction (rule 13).
- **Audited:** every data request action, by request id, never by the person's details.
- **Logs:** rule 4 is checked by test on every release.

## 6. Text and languages

The data request screens, the portal request, the rate-limit message and every message of f-009 exist in English, French, German, Spanish and Italian, in the user's language (f-006). Mgmt's screens are in English (`mb-5-mgmt-f-006-a`).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (rate limits and role checks); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (data protection rights); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-denial-of-service-resource-exhaustion]]](C:/dev/project-library-global/security-global/threat-models/sec-denial-of-service-resource-exhaustion.md) (rate limiting); [[[default:security-global/threat-models/sec-data-exfiltration-bulk-export]]](C:/dev/project-library-global/security-global/threat-models/sec-data-exfiltration-bulk-export.md) (access exports); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (counting attempts in one transaction); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (hourly clean-up of counters); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (erasure and export tasks); [[[default:anvil-docs/other-concepts/error-reporting]]](C:/dev/project-library-global/anvil-docs/other-concepts/error-reporting.md) (unhandled exceptions); [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) (the error event threshold); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (restriction check before marketing); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (restriction check before follow-ups); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (restriction check before AI processing); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (restriction check before replies); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (the portal request); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-009/shared-f-009-schema]]](C:/dev/project-library-global/shared-features/shared-f-009/shared-f-009-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-009/tests]]](C:/dev/project-library-global/shared-features/shared-f-009/tests.md).
- **Topics:** security; personal data and law; database.
