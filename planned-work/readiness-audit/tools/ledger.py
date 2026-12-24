"""Writes feature-ledger.md from the register. Run from a folder holding parts.py. Edit ST() as work goes."""
import collections, glob, parts

R = '/mnt/c/dev/project-library-global/planned-work/readiness-audit/'


def rng(a, b):
    return {f'f-{i:03d}' for i in range(a, b + 1)}


# Folders waiting on a question of intent (audit-state.md, "Saved questions").
BLOCKED = {}


def evidence(base):
    if base in rng(1, 9):
        return 'findings/h'
    if base in rng(10, 18):
        return 'findings/b'
    if base in rng(19, 26):
        return 'findings/c'
    if base in rng(27, 34):
        return 'findings/i'
    if base in rng(35, 42):
        return 'findings/e'
    if base in rng(43, 49):
        return 'findings/f'
    if base in rng(50, 58):
        return 'findings/g'
    if base in rng(59, 69):
        return 'findings/j'
    return 'findings/l, m'


# Read by a reader with nothing found in the folder.
VERIFIED = {'f-006', 'f-007', 'f-009', 'f-011', 'f-065', 'f-066'}


def status(base):
    if base in BLOCKED:
        return 'blocked', f'{evidence(base)} applied. {BLOCKED[base]}'
    if base in VERIFIED:
        return 'verified', 'Read in full; no finding in the folder'
    note = f'{evidence(base)} applied'
    if base in ('f-045', 'f-046', 'f-047'):
        note += '; research.md written'
    return 'corrected', note


rows = [(n, fo) + status(n.split('.')[0]) for n, name, fo, use, _ in parts.rows]
c = collections.Counter(r[2] for r in rows)
out = ['---', 'title: "feature-ledger"', 'updated: "2026-12-24"', 'doc-id: "mb-fd1d5a8f"', '---', '',
       '# Readiness audit — feature ledger', '',
       'One line per register row. A part takes the status of its feature folder.', '',
       'Status: **verified** (read, no finding), **corrected** (findings applied), **failed** (a known defect is still open), '
       '**blocked** (waits on an answer or an outside condition).', '',
       'Every row, 2026-12-24: the folder is read; the folder has the files the standards require; every rule of its scope has a '
       'written test. Tests are written and not run: the applications are not built. Five parts are worded differently in '
       'register and scope (f-018.2, f-020.1, f-020.2, f-026.4, f-042.1), with the same meaning.', '',
       '| Status | Rows |', '|---|---|'] + [f'| {k} | {v} |' for k, v in sorted(c.items())] + [f'| total | {len(rows)} |', '',
       '| No. | Folder | Status | Evidence |', '|---|---|---|---|']
out += [f'| {n} | `{fo}` | {s} | {e} |' for n, fo, s, e in rows]
open(R + 'feature-ledger.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(rows), dict(c))
