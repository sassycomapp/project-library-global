---
title: "feature-ledger"
updated: "2026-12-24"
doc-id: "mb-fd1d5a8f"
---
# Readiness audit — feature ledger

One line per register row. A part takes the status of its feature folder.

Status: **verified** (read, no finding), **corrected** (findings applied), **failed** (a known defect is still open), **blocked** (waits on an outside condition), **not checked** (folder not yet audited; not a pass).

Automated checks on 2026-12-24, all rows: the part is in its scope; folders have the required files; every rule has a written test (952 rules, 1,620 tests, none run). One wording difference: f-018.2 is named differently in register and scope.

| Status | Rows |
|---|---|
| corrected | 5 |
| failed | 132 |
| not checked | 48 |
| verified | 8 |
| total | 193 |

| No. | Folder | Status | Evidence |
|---|---|---|---|
| f-001 | `shared-f-001` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-002 | `shared-f-002` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-003 | `shared-f-003` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-003.1 | `shared-f-003` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-003.2 | `shared-f-003` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-003.3 | `shared-f-003` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-004 | `shared-f-004` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-005 | `shared-f-005` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-006 | `shared-f-006` | verified | Folder read in full by a reader; no finding |
| f-006.1 | `shared-f-006` | verified | Folder read in full by a reader; no finding |
| f-006.2 | `shared-f-006` | verified | Folder read in full by a reader; no finding |
| f-006.3 | `shared-f-006` | verified | Folder read in full by a reader; no finding |
| f-006.4 | `shared-f-006` | verified | Folder read in full by a reader; no finding |
| f-007 | `shared-f-007` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-008 | `shared-f-008` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-009 | `shared-f-009` | not checked | No finished reader; some targeted corrections may apply (see remediation log) |
| f-010 | `shared-f-010` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-011 | `shared-f-011` | verified | Folder read in full by a reader; no finding |
| f-011.1 | `shared-f-011` | verified | Folder read in full by a reader; no finding |
| f-011.2 | `shared-f-011` | verified | Folder read in full by a reader; no finding |
| f-012 | `shared-f-012` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-013 | `shared-f-013` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-013.1 | `shared-f-013` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-013.2 | `shared-f-013` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-013.3 | `shared-f-013` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-014 | `shared-f-014` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-014.1 | `shared-f-014` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-014.2 | `shared-f-014` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-015 | `shared-f-015` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-015.1 | `shared-f-015` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-015.2 | `shared-f-015` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-015.3 | `shared-f-015` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-016 | `shared-f-016` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-017 | `shared-f-017` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-018 | `shared-f-018` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-018.1 | `shared-f-018` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-018.2 | `shared-f-018` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-018.3 | `shared-f-018` | failed | findings/b: high ones and the f-018 bounce item applied; rest open |
| f-019 | `shared-f-019` | failed | findings/c: high ones applied; medium and low open |
| f-020 | `shared-f-020` | failed | findings/c: high ones applied; medium and low open |
| f-020.1 | `shared-f-020` | failed | findings/c: high ones applied; medium and low open |
| f-020.2 | `shared-f-020` | failed | findings/c: high ones applied; medium and low open |
| f-021 | `shared-f-021` | failed | findings/c: high ones applied; medium and low open |
| f-021.1 | `shared-f-021` | failed | findings/c: high ones applied; medium and low open |
| f-021.2 | `shared-f-021` | failed | findings/c: high ones applied; medium and low open |
| f-021.3 | `shared-f-021` | failed | findings/c: high ones applied; medium and low open |
| f-022 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.1 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.2 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.3 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.4 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.5 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.6 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.7 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.8 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.9 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.10 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.11 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.12 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.13 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.14 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.15 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.16 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.17 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.18 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.19 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.20 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.21 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.22 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.23 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.24 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.25 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.26 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.27 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.28 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.29 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-022.30 | `shared-f-022` | failed | findings/c: high ones applied; medium and low open |
| f-023 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.1 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.2 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.3 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.4 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.5 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.6 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.7 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.8 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.9 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.10 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.11 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.12 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.13 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.14 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.15 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.16 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.17 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.18 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.19 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.20 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.21 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.22 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.23 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.24 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.25 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.26 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.27 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.28 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.29 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.30 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.31 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.32 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.33 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.34 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.35 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.36 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.37 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.38 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.39 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.40 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.41 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.42 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.43 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-023.44 | `shared-f-023` | failed | findings/c: high ones applied; medium and low open |
| f-024 | `shared-f-024` | failed | findings/c: high ones applied; medium and low open |
| f-025 | `shared-f-025` | failed | findings/c: high ones applied; medium and low open |
| f-026 | `shared-f-026` | failed | findings/c: high ones applied; medium and low open |
| f-026.1 | `shared-f-026` | failed | findings/c: high ones applied; medium and low open |
| f-026.2 | `shared-f-026` | failed | findings/c: high ones applied; medium and low open |
| f-026.3 | `shared-f-026` | failed | findings/c: high ones applied; medium and low open |
| f-026.4 | `shared-f-026` | failed | findings/c: high ones applied; medium and low open |
| f-027 | `shared-f-027` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-028 | `shared-f-028` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-029 | `shared-f-029` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-030 | `shared-f-030` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-031 | `shared-f-031` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-031.1 | `shared-f-031` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-031.2 | `shared-f-031` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-031.3 | `shared-f-031` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-031.4 | `shared-f-031` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-031.5 | `shared-f-031` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-031.6 | `shared-f-031` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-032 | `shared-f-032` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-033 | `shared-f-033` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-034 | `shared-f-034` | not checked | No finished reader; findings b, c, e and g touch some of these |
| f-035 | `shared-f-035` | failed | findings/e: nothing applied |
| f-036 | `shared-f-036` | failed | findings/e: nothing applied |
| f-037 | `shared-f-037` | failed | findings/e: nothing applied |
| f-038 | `shared-f-038` | failed | findings/e: nothing applied |
| f-039 | `shared-f-039` | failed | findings/e: nothing applied |
| f-040 | `shared-f-040` | failed | findings/e: nothing applied |
| f-041 | `shared-f-041` | failed | findings/e: nothing applied |
| f-042 | `shared-f-042` | failed | findings/e: nothing applied |
| f-042.1 | `shared-f-042` | failed | findings/e: nothing applied |
| f-042.2 | `shared-f-042` | failed | findings/e: nothing applied |
| f-042.3 | `shared-f-042` | failed | findings/e: nothing applied |
| f-043 | `shared-f-043` | corrected | findings/f applied; recheck pending |
| f-044 | `shared-f-044` | failed | findings/f: applied, except readme links to platform documents (and research.md for f-045); not rechecked |
| f-045 | `shared-f-045` | failed | findings/f: applied, except readme links to platform documents (and research.md for f-045); not rechecked |
| f-046 | `shared-f-046` | corrected | findings/f applied; recheck pending; research.md missing |
| f-047 | `shared-f-047` | corrected | findings/f applied; recheck pending; research.md missing |
| f-048 | `shared-f-048` | corrected | findings/f applied; recheck pending |
| f-049 | `shared-f-049` | corrected | findings/f applied; recheck pending |
| f-050 | `mb-2-subs-f-050` | failed | findings/g: nothing applied |
| f-051 | `mb-2-subs-f-051` | failed | findings/g: nothing applied |
| f-052 | `mb-2-subs-f-052` | failed | findings/g: nothing applied |
| f-053 | `mb-2-subs-f-053` | failed | findings/g: nothing applied |
| f-054 | `mb-3-cs-f-054` | failed | findings/g: nothing applied |
| f-055 | `mb-3-cs-f-055` | failed | findings/g: nothing applied |
| f-056 | `mb-3-cs-f-056` | failed | findings/g: nothing applied |
| f-057 | `mb-3-cs-f-057` | failed | findings/g: nothing applied |
| f-058 | `mb-3-cs-f-058` | failed | findings/g: nothing applied |
| f-059 | `mb-4-ecom-f-059` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-060 | `mb-4-ecom-f-060` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-061 | `mb-4-ecom-f-061` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-062 | `mb-4-ecom-f-062` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-063 | `mb-4-ecom-f-063` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-064 | `mb-4-ecom-f-064` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-065 | `mb-4-ecom-f-065` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-066 | `mb-4-ecom-f-066` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-067 | `mb-4-ecom-f-067` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-068 | `mb-4-ecom-f-068` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-069 | `mb-4-ecom-f-069` | not checked | No finished reader; findings/g saw "visitor's language" wording in f-059 to f-062, f-064, f-069 (unconfirmed) |
| f-070 | `mb-5-mgmt-f-070` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-071 | `mb-5-mgmt-f-071` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-072 | `mb-5-mgmt-f-072` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-073 | `mb-5-mgmt-f-073` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-074 | `mb-5-mgmt-f-074` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-075 | `mb-5-mgmt-f-075` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-076 | `mb-5-mgmt-f-076` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-077 | `mb-5-mgmt-f-077` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-078 | `mb-5-mgmt-f-078` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-079 | `mb-5-mgmt-f-079` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-080 | `mb-5-mgmt-f-080` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
| f-081 | `mb-5-mgmt-f-081` | not checked | No finished reader; schema corrected (log row 6, 7); folder not audited |
