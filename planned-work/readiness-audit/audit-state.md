---
title: "audit-state"
updated: "2026-12-24"
doc-id: "mb-b71710ba"
---
# Readiness audit — state

Read this file first when the audit resumes, then `remediation-log.md` and `feature-ledger.md`.

## Position (saved 2026-12-24)

- Phase 1, baseline: done 2026-12-23.
- Phase 2, shared library: in progress. Phase 3: only Mybizz-FDA documents and Mgmt schemas corrected. Phases 4 and 5: not started.
- Everything up to 2026-12-23 16:51 is committed in all six libraries; David ran `commit-all.sh`. All six were clean on 2026-12-24 before the record files were saved.
- No reader is running. Eight were stopped at the usage limit and left no findings; their areas are unread (step 3).
- `feature-ledger.md` is written (193 rows). `tools/ledger.py` rewrites it.

## Exact next step

Step 1. In `findings/b-f010-018.md`, start at the first MEDIUM finding, "shared-f-016 — timeline event types" (`shared-f-016/schema.md`, `event_type` row). Work down b, then c. Confirm each quote in the real file first.

Already applied, do not apply twice:

- b: all four HIGH; "bounce item" (LOW); `create_lead` arguments; the f-012 `specification.md` additions for `whatsapp_connect`, `whatsapp_disconnect`, `whatsapp_event` (f-012 `scope.md` still open).
- c: all three HIGH.
- One conflict: b wants `webform` added to `contacts.source`; f-048 now says a `webform` enquiry uses source `enquiry`. Add only `membership` and `cart`.
- b and c overlap on `finish_onboarding` (change once, to `complete_step`).

`tools/brief.md` names a temporary `schema.json`. Regenerate it with `OUT=<temp path> python3 fcheck.py`, run from a temporary copy of `tools/`.

## Baseline results

| Check | Result before any change |
|---|---|
| Register | 193 rows: 81 main features, 112 parts; 49 shared, 32 project; none marked as unscoped |
| Links and front matter, 6 libraries | No broken link |
| Feature folders | 88: 81 features and 7 adaptations. The 7 adaptations had no `readme.md` or `tests.md`; 8 features own no table and have no `schema.md` |
| Rules without a test | 0 in the 81 features; all 24 rules of the 7 adaptations |
| Written tests | 1,586, none of which can be run until the applications are built |
| App folders | 13 validate; no secret in any commit; scanner failures are listed under "Baseline detail" |
| Copies against GitHub | All 13 app folders and 6 libraries equal the last commit on GitHub |

## Next steps, in order

1. Apply the rest of `findings/b-f010-018.md` and `findings/c-f019-026.md`. Their high findings are applied, and so is the f-018 bounce item; `tools/b1.py` and `tools/b2.py` show exactly what was applied. Confirm each quote in the real file first.
2. Read and apply `findings/e-f035-042.md` and `findings/g-subs-cs.md`. Nothing from them is applied yet. Their high findings come first.
3. Read these areas, which no finished reader covered: f-001 to f-009; f-027 to f-034; Mybizz-Ecom features and documents; Mgmt features and descriptions; global decision records and policies; global specifications and Stripe documents; Mybizz-CS `docs-local`; Mybizz-CS standard documents and guides.
4. Complete the scheduled-task lists. `tools/tasks.py` lists every task in the features. Section 6 of `spec-client-app-and-deploy` and the architecture references of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom leave many out, so those tasks would never run. In Mybizz-FDA the calendar watch is added; the tasks of f-007, f-009, f-044 and f-049 are still missing.
5. Check `planned-work/paddle-account-and-product.md` (Mgmt), which names only the 119 pound product, and `mybizz-schema-impact.md`, which names a retired document.
6. Rerun `tools/fcheck.py`, `tools/parts.py` and `mb-doc-check.py` on all six libraries. The document check has not been run since the corrections began.
7. Write `feature-ledger.md` (193 rows), the project reports, `report-testing.md` and `final-report.md`; update `scoping-operation.md` and `Workflow.md`.

## Baseline detail (for `report-testing.md`)

- Links and front matter before changes: global 760 documents, FDA 10, Subs 25, CS 92, Ecom 67, Mgmt 73: all clear. Not rerun since corrections began (the commit on 2026-12-23 went through).
- `anvil --json validate`: 13 of 13 app folders pass.
- gitleaks: no secret in any commit history. Working files clean except `mb-3-cs-app1`: a local `.env` and `graphify-out/cache/stat-index.json`, both ignored by Git (the second probably false). No exposed secret.
- `ts_scan.py`, 45 checks each, passed/failed/review/skipped: FDA app1 31/6/0/8, app2 33/4/0/8, app3 34/3/0/8; Subs app1 33/4/0/8, app2 33/4/0/8, app3 34/3/0/8; CS app1 37/1/2/5 (91 forms not well-formed templates), app2 34/3/0/8, app3 35/2/0/8; Ecom app1 32/5/0/8, app2 34/3/0/8, app3 34/3/0/8; Mgmt 32/5/0/8.
- Scanner failures are starter-file matters: standard tables missing, `confirm_email` not on, a pixel media query, a banned Label component, a hard-coded colour (Subs app1), and `.gitignore` not ignoring `.env` and `.pytest_cache` in FDA, Subs, Ecom and Mgmt (question 5). PDLF Step 11 keeps an existing `.gitignore`, so health check item 5 would fail for those four.
- `mb-3-cs-app1` tests: blocked. `test_vault_service.py` (on a scratch copy) cannot load: `cryptography` is not installed, and installing is not allowed. `test_pr09_environment.py` needs the local runtime and creates and deletes users. No test has passed.

## PDLF entry checks so far

- b11 standard folders present in all 5 project libraries; 6 libraries have the commit hook and right remotes; the 5 project libraries are on the commit-all list; all 13 apps and 6 libraries equalled GitHub.
- Java 21, anvil CLI 0.7.7, required skills present. Deploy folders are empty repositories with no commits.
- `GLOSSARY.md` only in CS; `docs/agents` only in CS and Ecom: checked by PDLF after entry.
- Not yet checked: GBrain sources registered, ledger on port 5433, test environment versions.
- Release conditions: FDA, Subs, Ecom: stage 4 done. CS: stage 4 done and the PDLF change (open issue 5). Mgmt: standards audit done and scope adjusted.

## Checks on the current files (2026-12-24)

- `parts.py`: 193 rows, 81 main, 112 parts, 49 shared, 32 project; no part missing from a scope; no adaptation mismatch.
- `fcheck.py`: 187 tables, 952 rules, 1,620 tests; no rule without a test. Remaining lines are expected: folders owning no table, adaptations without specification or schema, number order in a few test lists, Stripe event names, the Vault name table, rows listing two columns, and `config` defined in both f-004 (products) and f-070 (Mgmt).

## Saved questions

1. After a customer sends STOP by SMS or WhatsApp, does the customer get one confirmation message, or nothing? The feature folders (f-048 rule 3, f-016 rule 4) say one confirmation; the Mybizz-FDA concept and explainer say nothing further. Recommended: one confirmation.
2. The Mybizz-FDA feature list promises screens "in English, with French, German, Spanish and Italian to follow". f-006 gives all five. Recommended: promise all five.
3. f-004 keeps two switches, a legal compliance switch and a data governance acknowledgement, which f-026 never describes. Are they still wanted? Recommended: no; removal needs David's yes.
4. Mgmt f-079 starts at $1 = 0.80 pounds; f-013 names 0.745 as the only rate. Is the difference a deliberate safety margin? Recommended: use 0.745.
5. May the missing `.gitignore` lines (`.env`, `.pytest_cache`) be added to the FDA, Subs, Ecom and Mgmt app folders? They are report-only in this audit. Recommended: yes.
6. From readers, not yet confirmed in the files: paid bookings for non-members in Mybizz-Subs; the role for the Memberships settings tab; importing existing members to a plan; segments by membership status; early fraud warnings (f-036). See findings e and g.

## Observations to judge (not yet findings or corrections)

- `mb-1-fda-f-016-a` says f-016 rules 13 and 14 do not apply, but the standard says an adaptation only adds; suite design 2.4 says Mybizz-FDA builds a reduced form.
- AI scoping (known point 4): reader c checked 81 parts and found every feature number present; seven promises are not fully covered, listed at the end of `findings/c-f019-026.md`. `Workflow.md`'s "largely left out" looks out of date. Parts outside f-006, f-015, f-022, f-023 are not compared.
- `findings/g`, high: paid bookings for non-members in Mybizz-Subs is an intent question (question 6).

## Removal requests

None yet. Question 3 becomes one if David says the switches are not wanted.
