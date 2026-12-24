"""Writes feature-ledger.md from the register. Run from a folder holding parts.py. Edit ST() as work goes."""
import collections,parts
R='/mnt/c/dev/project-library-global/planned-work/readiness-audit/'
def rng(a,b): return {f'f-{i:03d}' for i in range(a,b+1)}
def ST(base):
    if base in('f-006','f-007','f-009','f-011'): return 'verified','Folder read in full by a reader; no finding'
    if base in('f-031','f-050','f-056'): return 'corrected','Earlier findings applied; question 19 answered and applied'
    if base in('f-008','f-035'): return 'corrected','Findings applied; question 14 answered and applied'
    if base=='f-029': return 'corrected','findings/i applied; removal R4 applied'
    if base=='f-031': return 'corrected','findings/i applied; question 15 and removal R5 applied'
    if base in rng(1,5): return 'corrected','findings/h applied'
    if base in rng(27,34): return 'corrected','findings/i applied'
    if base in('f-044','f-045'): return 'failed','findings/f: applied, except readme links to platform documents (and research.md for f-045); not rechecked'
    if base in rng(43,49): return 'corrected','findings/f applied; recheck pending' + ('; research.md missing' if base in('f-046','f-047') else '')
    if base in rng(10,18): return 'corrected','findings/b applied'
    if base in rng(19,26): return 'corrected','findings/c applied'
    if base in rng(36,42): return 'corrected','findings/e applied'
    if base in rng(50,58): return 'corrected','findings/g applied'
    if base=='f-064': return 'corrected','findings/j applied; question 16 answered and applied'
    if base=='f-068': return 'corrected','findings/j applied; question 17 answered and applied'
    if base in('f-065','f-066'): return 'verified','Folder read in full by a reader; no finding'
    if base in rng(59,69): return 'corrected','findings/j applied'
    if base in rng(70,81): return 'corrected','findings/l and m applied'
    return 'not checked','No finished reader; folder not audited'
rows=[(n,name,fo,)+ST(n.split('.')[0]) for n,name,fo,use,_ in parts.rows]
c=collections.Counter(r[3] for r in rows)
out=['---','title: "feature-ledger"','updated: "2026-12-24"','doc-id: "mb-fd1d5a8f"','---','# Readiness audit — feature ledger','',
 'One line per register row. A part takes the status of its feature folder.','',
 'Status: **verified** (read, no finding), **corrected** (findings applied), **failed** (a known defect is still open), **blocked** (waits on an outside condition), **not checked** (folder not yet audited; not a pass).','',
 'Automated checks on 2026-12-24, all rows: the part is in its scope; folders have the required files; every rule has a written test (954 rules, 1,637 tests, none run). Five parts are worded differently in register and scope (f-018.2, f-020.1, f-020.2, f-026.4, f-042.1).','',
 '| Status | Rows |','|---|---|']+[f'| {k} | {v} |' for k,v in sorted(c.items())]+[f'| total | {len(rows)} |','','| No. | Folder | Status | Evidence |','|---|---|---|---|']
out+=[f'| {n} | `{fo}` | {s} | {e} |' for n,name,fo,s,e in rows]
open(R+'feature-ledger.md','w').write('\n'.join(out)+'\n'); print(len(rows),dict(c))
