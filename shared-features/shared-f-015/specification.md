---
title: "shared-f-015-specification"
updated: "2026-12-28"
doc-id: "mb-de115b16"
type: feature
tags: ["database", "reports", "screens"]
aliases: ["mb-de115b16"]
---
# shared-f-015 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The sample data files

1. Each trade group has one file in the product's App 2, `sample_data/{trade}.json`, holding the tables in load order. Each row has a local reference, its fields, and its links given as the local references of the rows it links to.
2. A date or time is held as a number of days before or after the load day, with a time of day. A text is held in the five languages. An amount is held in GBP, EUR, USD and CAD; any other system currency takes the EUR amount times the fixed factor in the release's currency table, rounded to whole units.
3. The release's test suite checks every file: every text in the five languages, every amount in the four currencies, every link resolving, every email address at `example.com`, every telephone number in Ofcom's drama ranges (+44), and one case at least of each item of rule 12 that the product has.

### 1.2 Loading

1. When the onboarding wizard finishes (f-003), `complete_step` starts the background task `load_sample_set(trade)` with `business_profile.trade`; the finish screen shows "Preparing the sample business" until the task ends, then opens the Dashboard.
2. The task refuses when `config.sample_set` is set. Otherwise it inserts the rows table by table in the business language and the system currency, with every date counted from the current day, records each row in `sample_rows`, sets `config.sample_set` to `{"trade": ..., "loaded_at": ...}`, and runs f-005's `recompute_days` for every day the sample covers.
3. In a demo app, `demo_reset` (f-014) empties `sample_rows` with the other tables and calls the same loader with the product's demo trade group, without the `sample_set` check.
4. A failed load writes `error_log` and pushes `task_failed` (f-012); the instance works without sample data.

### 1.3 Telling sample rows apart

`is_sample(row)` and `sample_ids(table_name)` read `sample_rows`, cached for the length of one server call. Every check of rules 6 to 8 uses them:

| Feature | Outside demo mode, for a sample row |
|---|---|
| f-018 email, f-043 to f-049 channels, reminders and campaigns | Not sent; recorded as skipped |
| f-032 payments, f-042 shipping, calendar sync, social posting, outgoing webhooks | Not started |
| Public website, shop, customer portal, feeds, sitemap | Left out |
| f-022 AI answers to visitors and customers (webchat, voice, WhatsApp) | Left out of the context; the team's own AI assists use sample rows |
| f-008 data and exit exports, f-035 accounting export | Left out |
| f-012 usage figures | Not counted |

In demo mode, the public pages show sample rows and outgoing actions follow f-014.

The functions behind the team's own screens never call `is_sample` to leave a row out (rule 11). A feature that serves both the team and the public leaves sample rows out only in its public functions, exports, reminders and usage figures.

### 1.4 The banner and clearing

1. `sample_data_present()` is True while `sample_rows` holds a row. While it is True, every team layout shows the banner "You are viewing sample data." with **Clear sample data** for the Owner; other roles see the message only. In demo mode the banner is not shown, and f-014's banner is shown instead.
2. **Clear sample data**, on the banner and on the Settings Data tab (f-008), opens a dialog stating that every sample record is removed, that the client's own records stay, how many of the client's own records link to a sample record and will lose that link (`count_sample_links`), and that the step cannot be undone.
3. On confirmation, `clear_sample_data` starts a background task. The task empties, in every real row, each link to a sample row; deletes every recorded row; empties `sample_rows`; runs f-005's `recompute_days` for the days the sample covered; and writes `sample_data_cleared` to the audit trail.
4. `config.sample_set` stays set, so sample data is never loaded again.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `sample_data_present` | Team member | — | bool | — |
| `count_sample_links` | Owner | — | The number of real rows linking to a sample row | `not_allowed` |
| `clear_sample_data` | Owner | — | The task's id | `not_allowed`, `no_sample_data`, `already_clearing`, `demo_read_only` |

Server-only:

| Function | Used by | Does |
|---|---|---|
| `load_sample_set(trade)` | f-003 `complete_step`, f-014 `demo_reset` | 1.2 |
| `is_sample(row)`, `sample_ids(table_name)` | The features of 1.3 | 1.3 |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `sample_rows` | `is_sample`, `sample_ids`, `sample_data_present` | `load_sample_set`, `clear_sample_data`, `demo_reset` |
| `config`: `sample_set` (f-004) | `load_sample_set` | `load_sample_set` |
| `business_profile`: `trade`, `app_language`, `system_currency` (f-004) | `load_sample_set` | — |
| Every business table of the product | — | `load_sample_set`, `clear_sample_data` |

## 4. Integrations

None.

## 5. Security

- Sample people are fictional, with addresses and numbers that reach no one, so sample data holds no personal data.
- Rule 7 keeps every sample review, product and post off the public pages, so a client never publishes invented reviews or offers.
- `clear_sample_data` is Owner only; it deletes only rows recorded in `sample_rows`.

## 6. Text and languages

The banner, the dialog, the finish screen message and every text of every sample business exist in English, French, German, Spanish and Italian; sample data is loaded in the business language (f-006).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (sample texts in five languages).
- **Uses:** [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (loading and clearing run in the background); [[[default:anvil-docs/data-tables/data-files/_index]]](C:/dev/project-library-global/anvil-docs/data-tables/data-files/_index.md) (reading the sample data files); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (recompute_days after loading or clearing); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (sample rows left out of AI answers); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md) (no shipment for a sample record); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (channels skip sample rows); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (channels skip sample rows); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-015/shared-f-015-schema]]](C:/dev/project-library-global/shared-features/shared-f-015/shared-f-015-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-015/tests]]](C:/dev/project-library-global/shared-features/shared-f-015/tests.md).
- **Topics:** database; reports; screens.
