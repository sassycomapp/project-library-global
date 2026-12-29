---

title: "audit-state"
updated: "2026-12-25"
doc-id: "mb-b71710ba"
type: record
aliases: ["mb-b71710ba"]

---

# Readiness audit — state

Read this file first when the audit resumes, then `remediation-log.md` and `feature-ledger.md`.

## Position (saved 2026-12-24)

- Phase 1, baseline: done 2026-12-23.
- Phase 2, shared library: all shared feature folders, the global decision records and the policies are read and their findings applied. Global specifications and Stripe documents are read and corrected. Phase 3: Mybizz-FDA documents, Mgmt features and documents, Mybizz-Subs and Mybizz-CS features corrected. Phases 4 and 5: not started.
- Step 3, groups 1 to 3 (shared f-001 to f-009 and f-027 to f-034; Mybizz-Ecom; Mgmt): done and committed (`findings/h` to `m`; `tools/b15.py` to `b26.py`).
- Step 3, fourth group (`adr-global`, `policy-global`): done 2026-12-24 (`findings/n`, `o`; `tools/b27.py`). Committed 2026-12-24. R10 and R11 are done, R9 is declined.
- Step 3, fifth group (global specifications, `GLOSSARY.md`, Stripe documents): done 2026-12-24 (`findings/p`, `q`, `r`; `tools/b29.py` to `b31.py`). Committed 2026-12-24.
- Step 3, sixth group (Mybizz-CS `docs-local`): done 2026-12-24 (`findings/s`, `t`; `tools/b32.py`). Committed 2026-12-24. R13 to R16 are done (`tools/b33.py`).
- Step 3, seventh group (Mybizz-CS `docs-standard-local`, `guides-local`, `adr-local`, `specifications-local`, `policy-local`): done 2026-12-24 (`findings/u`, `v`; `tools/b34.py`, `b35.py`). R17 to R20 are done. Committed 2026-12-24.
- Step 3, last group (`security-global`, `test-suite`): done 2026-12-24 (`findings/w`, `x`; `tools/b41.py` to `b48.py`). Committed 2026-12-24. **Step 3 is complete.** R21 and the `RichText` prefix (`tools/b49.py`) wait for David's `commit-all.sh`.
- No reader is running.
- `feature-ledger.md` is current. `tools/ledger.py` rewrites it.

## Exact next step

The audit is complete: steps 1 to 7 done and every answer applied. The provider research is done: each shared feature that relies on an outside provider holds its `research.md`.

Start every audit session in the `Projects-Global` workspace. The other project workspaces refuse edits to these folders.

`tools/brief.md` names a temporary `schema.json`. Regenerate it with `OUT=<temp file path> python3 fcheck.py`, run from a temporary copy of `tools/`. Tell each reader not to use Bash. A reader reads `tables.txt` (one table per line) more easily than the JSON.

David's instruction of 2026-12-24: anything found is fixed in the step that finds it.

## Baseline results

| Check                               | Result before any change                                                                                                               |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| Register                            | 193 rows: 81 main features, 112 parts; 49 shared, 32 project; none marked as unscoped                                                  |
| Links and front matter, 6 libraries | No broken link                                                                                                                         |
| Feature folders                     | 88: 81 features and 7 adaptations. The 7 adaptations had no `readme.md` or `tests.md`; 8 features own no table and have no `schema.md` |
| Rules without a test                | 0 in the 81 features; all 24 rules of the 7 adaptations                                                                                |
| Written tests                       | 1,586, none of which can be run until the applications are built                                                                       |
| App folders                         | 13 validate; no secret in any commit; scanner failures are listed under "Baseline detail"                                              |
| Copies against GitHub               | All 13 app folders and 6 libraries equal the last commit on GitHub                                                                     |

## Next steps, in order

1. Done 2026-12-24: `findings/b-f010-018.md` and `findings/c-f019-026.md` (`tools/b1.py` to `b4.py`).
2. Done 2026-12-24: `findings/e-f035-042.md` and `findings/g-subs-cs.md` (`tools/b6.py`, `b7.py`). Findings that are questions are saved below.
3. Done 2026-12-24. Read these areas, which no finished reader covered (f-001 to f-009 and f-027 to f-034 are done): Mybizz-Ecom features and documents; Mgmt features and descriptions; global decision records and policies; global specifications and Stripe documents; Mybizz-CS `docs-local`; Mybizz-CS standard documents and guides; `security-global` and `test-suite`. (Mybizz-Ecom features and documents are done.)
4. Done 2026-12-24 (`tools/b30.py`): the scheduled-task lists. What it was: complete the scheduled-task lists. `tools/tasks.py` lists every task in the features. Section 6 of `spec-client-app-and-deploy` and the architecture references of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom leave many out, so those tasks would never run. In Mybizz-FDA the calendar watch is added; the tasks of f-007, f-009, f-044 and f-049 are still missing. f-041 now has the hourly task `release_downloads`.
5. Done 2026-12-24: the Mgmt documents (`findings/m`).
6. Done 2026-12-24 (`tools/b50.py`). Rerun `tools/fcheck.py`, `tools/parts.py` and `mb-doc-check.py` on all six libraries.
7. Done 2026-12-24 (`tools/b51.py` to `b53.py`, `reports.py`). Write `feature-ledger.md` (193 rows), the project reports, `report-testing.md` and `final-report.md`; update `scoping-operation.md` and `Workflow.md`.

## Baseline detail (for `report-testing.md`)

- Links and front matter before changes: global 760 documents, FDA 10, Subs 25, CS 92, Ecom 67, Mgmt 73: all clear. Not rerun since corrections began (the commit on 2026-12-23 went through).
- `anvil --json validate`: 13 of 13 app folders pass.
- gitleaks: no secret in any commit history. Working files clean except `mb-3-cs-app1`: a local `.env` and `graphify-out/cache/stat-index.json`, both ignored by Git (the second probably false). No exposed secret.
- `ts_scan.py`, 45 checks each, passed/failed/review/skipped: FDA app1 31/6/0/8, app2 33/4/0/8, app3 34/3/0/8; Subs app1 33/4/0/8, app2 33/4/0/8, app3 34/3/0/8; CS app1 37/1/2/5 (91 forms not well-formed templates), app2 34/3/0/8, app3 35/2/0/8; Ecom app1 32/5/0/8, app2 34/3/0/8, app3 34/3/0/8; Mgmt 32/5/0/8.
- Scanner failures are starter-file matters: standard tables missing, `confirm_email` not on, a pixel media query, a banned Label component, a hard-coded colour (Subs app1), and `.gitignore` not ignoring `.env` and `.pytest_cache` in FDA, Subs, Ecom and Mgmt (question 5). PDLF Step 11 keeps an existing `.gitignore`, so health check item 5 would fail for those four. Closed 2026-12-25: Step 11 adds the missing lines.
- `mb-3-cs-app1` tests: blocked. `test_vault_service.py` (on a scratch copy) cannot load: `cryptography` is not installed, and installing is not allowed. `test_pr09_environment.py` needs the local runtime and creates and deletes users. No test has passed.

- Scanner after step 3, 46 checks each (ST-15 added): FDA app1 32/7/0/7, app2 34/4/0/8, app3 34/4/0/8; Subs app1 34/5/0/7, app2 34/4/0/8, app3 34/4/0/8; CS app1 35/5/2/4, app2 34/4/0/8, app3 34/4/0/8; Ecom app1 33/6/0/7, app2 35/3/0/8, app3 34/4/0/8; Mgmt 33/6/0/7.
- The added failures are starter-file matters in app folders, not edited: `plotly` not pinned (13 folders); remember-me on and a remembered second factor; the words "Home" on a starter form and no `en.py`; `mb-3-cs-app1` links `invoice` and `payments` to bookings and customer packages, which the feature schemas do not.
- `mb-3-cs-app1/tests` holds earlier copies of `conftest.py` and `ts-config.yaml`; PDLF Step 11 copies the corrected templates over them, with David's permission.
- The local runtime does not run inside Claude Code's sandbox. In PDLF, David approves its `start`, `run` and `stop` commands to run outside the sandbox.

## PDLF entry checks so far

- b11 standard folders present in all 5 project libraries; 6 libraries have the commit hook and right remotes; the 5 project libraries are on the commit-all list; all 13 apps and 6 libraries equalled GitHub.
- Java 21, anvil CLI 0.7.7, required skills present. Deploy folders are empty repositories with no commits.
- `GLOSSARY.md` only in CS; `docs/agents` only in CS and Ecom: checked by PDLF after entry.
- Not yet checked: GBrain sources registered, ledger on port 5433, test environment versions.
- Release conditions: FDA, Subs, Ecom: stage 4 done. CS: stage 4 done; the PDLF change (open issue 5) is made, 2026-12-25. Mgmt: standards audit done and scope adjusted.

## Checks on the current files (2026-12-24)

- After the Mgmt group: `fcheck.py` 1,636 tests, no new line; `mb-doc-check.py` clear on global; on Mgmt the one new file, `mb-5-mgmt-f-002-a/schema.md`, gets its code at commit.
- `parts.py`: 193 rows, 81 main, 112 parts, 49 shared, 32 project; no part missing from a scope; no adaptation mismatch.
- `fcheck.py`: 187 tables, 953 rules, 1,630 tests; no rule without a test. Remaining lines are expected: folders owning no table, adaptations without specification or schema, number order in a few test lists, Stripe event names, the Vault name table, rows listing two columns, and `config` defined in both f-004 (products) and f-070 (Mgmt).
- `mb-doc-check.py`: all six libraries clear after the step 3 corrections.

- Step 6, 2026-12-24: `mb-doc-check.py` all clear on all six libraries; `fcheck.py` 187 tables, 954 rules, 1,638 tests, the same expected lines as after step 3; `parts.py` 193 rows, 81 main, 112 parts, 49 shared, 32 project. Its two kinds of line (five parts worded differently, scopes numbering parts the register does not) belong to step 7. Log rows 9 to 12 are rechecked.

- Step 7, 2026-12-24, after all writing: `fcheck.py` 1,639 tests, no new line; `parts.py` 193 rows; `ts_scan.py` on 13 app folders unchanged since step 3; 13 of 13 validate; no broken link in the six libraries or `data-mybizz-mgt`. Secrets: none in app history; `project-library-global` hits are Anvil's own example files, `mb-4-ecom-project-library` history hits are removed third-party documents. GitHub equals all 13 app folders and 5 project libraries before this step's edits.

- After answers 25 to 29 were applied, 2026-12-24: `fcheck.py` 187 tables, 955 rules, 1,642 tests, no new line; `parts.py` 193 rows; ledger 181 corrected, 12 verified; no broken link in the six libraries or `data-mybizz-mgt`; no app folder changed.

## Saved questions

Questions 25 to 29 answered yes by David 2026-12-24 and applied (`tools/b54.py` to `b56.py`; decisions 72 to 76).

Question 30 answered yes by David 2026-12-24 and applied (`tools/b57.py`; decision 77). No saved question is open.

Questions 16 to 19 answered by David 2026-12-24 and applied (`tools/b22.py`, `b23.py`): 16 the lowest price wins, a public sale is not taken off a price-list price; 17 the collection email states how long the order is kept; 18 and 19 a member discount, included session or package credit needs sign-in. No saved question was open after 19.

Question 24 answered yes by David 2026-12-24: the status colours and page widths are added to the theme later, as David's change (`planned-work/theme-status-colours-and-page-widths.md`). No saved question is open.

Question 20 answered by David 2026-12-24 and applied: no assisted setup is sold for Mybizz-FDA (tiers model, glossary, shared f-003 and f-013, Mgmt Paddle task).

22 and 23 answered by David 2026-12-24 with a change of plan, applied: all five apps are built (one at a time, in number order), set up and tested before marketing; Mybizz-FDA is marketed first; Mybizz-Subs, Mybizz-CS and Mybizz-Ecom then launch together, Subs and Ecom carrying the Mybizz-CS figures. The launch month is two months after Mybizz-FDA's cash covers registration and three months of running costs. The Roll sheet of `marketing-plan.xlsx` is left as it is, on David's instruction. Months are numbered, with no dates: Month −4 builds finished, tested and certified; Month −3 Mybizz-FDA marketing starts; Month 1 first expected income.

After that change, not yet settled:

- David, 2026-12-24: the budget is kept exactly as he had it, restored under its own name `mybizz-live-budget.xlsx`. Whether the plans' figures tie up with it is immaterial. This audit is for readiness to build in PDLF: do not balance or change the budget. All other corrections stay.
- `mybizz-brand-profile` has no profile for Mybizz-Subs and says Mybizz-Ecom's concept is not written; it is.
- `mybizz-live-business-setup` names only Mybizz-FDA and Mybizz-CS (Paddle set-up, money flow).
- David, 2026-12-24: the four-product blueprint draft was structurally incorrect and David removed it. Do not use it, or any saved copy of it.

Question 21 answered by David 2026-12-24 and applied: the company plan names all four products.

`fda-business-plan` section 4 points to local prices that its section 7 does not hold; settle with the other-currency prices (Mgmt Paddle task).

Question 13 answered yes 2026-12-24 and applied (`tools/b13.py`). Questions 14 and 15 answered by David 2026-12-24 and applied (`tools/b18.py`): 14 the financial audit log is never deleted, held in the client's bucket after 30 days; 15 a repeated booking is never paid up front and repeats stop at 12 months.

Question 12 answered yes 2026-12-24 and applied (`tools/b12.py`).

Question 8 answered yes, with a "paid up to" date, 2026-12-24, and applied (`tools/b11.py`).

Question 11: David approved 2026-12-24; `legal_compliance_enabled` and `legal_compliance_enabled_at` removed from the f-004 schema.

Question 4 answered 2026-12-24 (fetch the rate automatically) and applied (`tools/b10.py`).

Answered by David 2026-12-24 and applied (`tools/b8.py`, `b9.py`): 1 one confirmation after STOP; 2 five languages; 3 keep both switches (data governance acknowledgement added to f-026.2; the other is question 11); 5 ignore lines added to the 10 app folders; 6 Mybizz-Subs takes payment at booking, in full only; 7 Memberships tab Owner and Manager; 9 segments by membership status; 10 the client is told of early fraud warnings.

## Observations to judge (not yet findings or corrections)

- A few shared-feature tests sampled use BR or DM for matters that look like business rules (for example f-032). Mgmt's were corrected (log row 55). Check the group letters of the shared and product tests in step 7.
- `mb-1-fda-f-016-a` says f-016 rules 13 and 14 do not apply, but the standard says an adaptation only adds; suite design 2.4 says Mybizz-FDA builds a reduced form.
- AI scoping (known point 4): reader c checked 81 parts and found every feature number present; seven promises are not fully covered, listed at the end of `findings/c-f019-026.md`. `Workflow.md`'s "largely left out" looks out of date. Parts outside f-006, f-015, f-022, f-023 are not compared.
- f-044 rule 3 shows the chat window's texts in the visitor's browser language; decision 26 puts the public website in the business language. Judge in step 7.
- Mybizz-Ecom tasks missing from the task lists (step 4) include `advance_discounts`, `send_gift_cards` and `remove_return_photos`.
- The other project root `README.md` files (`C:\dev\dev-{slug}\`) are not checked.

- Step 7: `parts.py` shows five parts worded differently in register and scope (f-018.2, f-020.1, f-020.2, f-026.4, f-042.1), and scopes that list parts the register does not number (the register appears to number parts only where products differ; confirm).
- Step 7: these belong to no reading group: `docs-platform/mo-ui-production.md`, `statutory-justification-register.md` (not read in full), `rules-cupcake-global`.

## Removal requests

None is open.

- R21: David approved 2026-12-24; the low-risk exception removed from `sec-testing-independent-review.md` (`tools/b49.py`).

- R17: David approved 2026-12-24; the retry queue and its alerts removed (`tools/b36.py`).
- R18: David approved 2026-12-24; the old scheduled-task table replaced by a pointer (`tools/b37.py`).
- R19: David approved 2026-12-24; the four homepage local forms removed and the homepage layouts stated as section orders of one form (`tools/b39.py`).
- R20: David approved 2026-12-24; the Dashboard notice for a failed webhook removed; retry of `received` and `failed` rows stated (`tools/b40.py`).

- R13: David approved 2026-12-24; the trust strip removed from `DESIGN.md` and its four homepage section orders replaced by f-058's (`tools/b33.py`).
- R14: David approved 2026-12-24; the content panel pattern removed from `DESIGN.md`.
- R15: David approved 2026-12-24; the approval flag on the menu style and "Wireframe: To be created" removed from `DESIGN.md`.
- R16: David approved 2026-12-24; "queued and retried in the background" replaced in `user-flows.md`.

- R12: David approved 2026-12-24; the `process_scheduled_notifications` task removed from `spec-mastertemplate-notification-system`.


- R11: David approved 2026-12-24; the task priority table and fallback removed from `adr-real-time-and-background-tasks`, the staggering note kept.
- R10: David approved 2026-12-24; the content panel design removed from `adr-form-architecture-and-state` (`tools/b28.py`).
- R9: David decided on 2026-12-24 to keep both sentences.
- R8: David approved 2026-12-24; the sentence on columns listed in each scope removed from section 2 of `mybizz-schema-impact.md` (`tools/b26.py`).

R6 and R7: David approved 2026-12-24; done (`tools/b22.py`).

- R5: David approved 2026-12-24; "or until cancelled" removed from f-031 rule 14 (`tools/b18.py`).
- R4: David approved 2026-12-24; f-029-AT-20 now has a Staff member refused both upload and delete (`tools/b19.py`).
- R3: David approved 2026-12-24; "unpaid `expenses`" removed from the f-035 currency decision and `statutory-justification-register.md`.
- R1 (f-019, f-020 daily summary) and R2 (f-025 team inbox words): David approved both; done 2026-12-24 (`tools/b5.py`).
