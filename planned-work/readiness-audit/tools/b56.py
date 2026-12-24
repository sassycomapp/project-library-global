"""Records, ledger status, scoping-operation and Workflow after answers 25 to 29."""
import ed

A = ed.G + 'planned-work/readiness-audit/'
L, S, T = A + 'remediation-log.md', A + 'audit-state.md', A + 'tools/ledger.py'
O, W = ed.G + 'planned-work/scoping-operation.md', ed.G + 'planned-work/Workflow.md'


def lines(path):
    return open(path, encoding='utf-8').read().split('\n')


def row(path, start):
    return next(x for x in lines(path) if x.startswith(start))


# remediation log
new = [
    '| 98 | Answer 25: the Mybizz-CS client feature list said more than the designs give (21 points) | Wording corrected; no feature left out (`tools/b54.py`) | `mb-3-cs-feature-list` | `mb-doc-check.py` |',
    '| 99 | Answer 26: three writing assists sent customer names to the AI | Labels replace names, contact details and company; test f-022-AT-46 | f-022 | `fcheck.py` |',
    '| 100 | Answer 27: email templates could not be edited | Rule 20, section 1.8, two functions and tests AT-25, AT-26; added to the four client lists | f-018 | `fcheck.py` |',
    '| 101 | Answer 28: the one-to-one pledge was asked by one set-up wizard of four | `approval` step required for all four products; client lists and two Mybizz-CS documents follow | f-003; `mb-3-cs` PRD and DESIGN | `mb-doc-check.py` |',
    '| 102 | Answer 29: provider research notes missing | Task file and a proposed session | `planned-work/provider-research.md` (new) | — |',
    '| 103 | The answers of 2026-12-24 were not in the suite decisions, which the done test requires | Decisions 51 to 76 (`tools/b55.py`) | `mybizz-suite-decisions` | `mb-doc-check.py` |',
]
last = row(L, '| 97 |')
ed.apply([(L, last, last + '\n' + '\n'.join(new))])

# audit state
text = open(S, encoding='utf-8').read()
a = text.index('Open, asked 2026-12-24 (wording in the reports):')
b = text.index('Questions 16 to 19 answered')
text = text[:a] + ('Questions 25 to 29 answered yes by David 2026-12-24 and applied (`tools/b54.py` to `b56.py`; decisions 72 to 76).\n\n'
                   'Open:\n\n- 30: correct the Mybizz-Subs client feature list (about ten points) and the WhatsApp line of the Mybizz-FDA list the same way as Mybizz-CS? Recommended: yes.\n\n') + text[b:]
open(S, 'w', encoding='utf-8', newline='\n').write(text)
ed.apply([(S, 'Steps 1 to 7 are done. Next: apply David\'s answers to questions 25 to 29, then update the reports, `feature-ledger.md` (`tools/ledger.py`), `scoping-operation.md` and `Workflow.md`.',
           'Steps 1 to 7 are done and answers 25 to 29 are applied. Next: question 30, then mark stage 5 done and Mybizz-Subs ready.')])

# ledger: nothing waits on an answer
t = open(T, encoding='utf-8').read()
a, b = t.index('BLOCKED = {'), t.index('def evidence')
t = t[:a] + 'BLOCKED = {}\n\n\n' + t[b:]
t = t.replace('research.md not written (question 29)', 'research.md to be written (`planned-work/provider-research.md`)')
open(T, 'w', encoding='utf-8', newline='\n').write(t)

# scoping operation and Workflow
for start, status in (('| 3 | Every shared feature designed once', 'done 2026-12-24'), ('| 5 | Consistency check', 'pending: audit question 30')):
    r = row(O, start)
    ed.apply([(O, r, r.replace('pending: audit questions 26 to 28', status))])
r = row(O, '**Next action:**')
ed.apply([(O, r, '**Next action:** David runs `commit-all.sh`; `mb-1-fda` enters PDLF first. David answers question 30 of the readiness audit '
                 '(`planned-work/readiness-audit/final-report.md`), after which stage 5 is marked done.')])
r = next(x for x in lines(W) if 'Waits on answers' in x)
ed.apply([(W, r, r.replace('Waits on answers', 'Done'.ljust(len('Waits on answers'))))])
ed.apply([(W, 'Two gaps wait on answers (readiness audit questions 26 and 27).', 'Both gaps found are closed (decisions 73 and 74).')])
