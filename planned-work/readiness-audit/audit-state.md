---
title: "audit-state"
updated: "2026-12-23"
doc-id: "mb-b71710ba"
---
# Readiness audit — state

Read this file first when the audit resumes, then `remediation-log.md` and `feature-ledger.md`.

## Position

- Phase 1, baseline: done 2026-12-23. The starting facts are confirmed; every check was run before any change.
- Phase 2, shared library: in progress.
- Phase 3, projects: read in part; only the Mybizz-FDA documents and the Mgmt schemas have corrections so far.
- Phases 4 and 5: not started.

## Baseline results

| Check | Result before any change |
|---|---|
| Register | 193 rows: 81 main features, 112 parts; 49 shared, 32 project; none marked as unscoped |
| Links and front matter, 6 libraries | No broken link |
| Feature folders | 88: 81 features and 7 adaptations. The 7 adaptations had no `readme.md` or `tests.md`; 8 features own no table and have no `schema.md` |
| Rules without a test | 0 in the 81 features; all 24 rules of the 7 adaptations |
| Written tests | 1,586, none of which can be run until the applications are built |
| App folders | 13 validate; no secret in any commit; scanner failures are in the testing report |
| Copies against GitHub | All 13 app folders and 6 libraries equal the last commit on GitHub |

## Next steps, in order

1. Apply the rest of `findings/b-f010-018.md` and `findings/c-f019-026.md`. Their high findings are applied, and so is the f-018 bounce item; `tools/b1.py` and `tools/b2.py` show exactly what was applied. Confirm each quote in the real file first.
2. Read and apply `findings/e-f035-042.md` and `findings/g-subs-cs.md`. Nothing from them is applied yet. Their high findings come first.
3. Read these areas, which no finished reader covered: f-001 to f-009; f-027 to f-034; Mybizz-Ecom features and documents; Mgmt features and descriptions; global decision records and policies; global specifications and Stripe documents; Mybizz-CS `docs-local`; Mybizz-CS standard documents and guides.
4. Complete the scheduled-task lists. `tools/tasks.py` lists every task in the features. Section 6 of `spec-client-app-and-deploy` and the architecture references of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom leave many out, so those tasks would never run. In Mybizz-FDA the calendar watch is added; the tasks of f-007, f-009, f-044 and f-049 are still missing.
5. Check `planned-work/paddle-account-and-product.md` (Mgmt), which names only the 119 pound product, and `mybizz-schema-impact.md`, which names a retired document.
6. Rerun `tools/fcheck.py`, `tools/parts.py` and `mb-doc-check.py` on all six libraries. The document check has not been run since the corrections began.
7. Write `feature-ledger.md` (193 rows), the project reports, `report-testing.md` and `final-report.md`; update `scoping-operation.md` and `Workflow.md`.

## Saved questions

1. After a customer sends STOP by SMS or WhatsApp, does the customer get one confirmation message, or nothing? The feature folders (f-048 rule 3, f-016 rule 4) say one confirmation; the Mybizz-FDA concept and explainer say nothing further. Recommended: one confirmation.
2. The Mybizz-FDA feature list promises screens "in English, with French, German, Spanish and Italian to follow". f-006 gives all five. Recommended: promise all five.
3. f-004 keeps two switches, a legal compliance switch and a data governance acknowledgement, which f-026 never describes. Are they still wanted? Recommended: no; removal needs David's yes.
4. Mgmt f-079 starts at $1 = 0.80 pounds; f-013 names 0.745 as the only rate. Is the difference a deliberate safety margin? Recommended: use 0.745.
5. May the missing `.gitignore` lines (`.env`, `.pytest_cache`) be added to the FDA, Subs, Ecom and Mgmt app folders? They are report-only in this audit. Recommended: yes.
6. From readers, not yet confirmed in the files: paid bookings for non-members in Mybizz-Subs; the role for the Memberships settings tab; importing existing members to a plan; segments by membership status; early fraud warnings (f-036). See findings e and g.

## Removal requests

None yet. Question 3 becomes one if David says the switches are not wanted.
