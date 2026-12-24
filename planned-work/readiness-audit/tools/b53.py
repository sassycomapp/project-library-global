"""Step 7: remediation log, audit state, scoping-operation and Workflow."""
import ed

A = ed.G + 'planned-work/readiness-audit/'
L = A + 'remediation-log.md'
S = A + 'audit-state.md'
O = ed.G + 'planned-work/scoping-operation.md'
W = ed.G + 'planned-work/Workflow.md'


def lines(path):
    return open(path, encoding='utf-8').read().split('\n')


def row(path, start):
    return next(x for x in lines(path) if x.startswith(start))


log = row(L, '| 91 |')
new = [
    '| 92 | A spoken assist offered Insert anywhere, against f-022 specification 1.4; the browser promise of the AI scoping had no test | Wording corrected; test f-023-AT-58 (`tools/b51.py`) | f-023 | `fcheck.py` |',
    '| 93 | The register left "by invoice" out of f-031.5; the organisation standard forbade what `mb-1-fda-f-016-a` does; the translation specification left out the chat window\'s language | Corrected (`tools/b51.py`) | Register, `docstd-feature-organisation`, `spec-translation` | `mb-doc-check.py` |',
    '| 94 | The business set-up created Paddle subscriptions for two products of four | Mybizz-Subs and Mybizz-Ecom added | `mybizz-live-business-setup` | As row 93 |',
    '| 95 | The readmes of f-044 and f-045 did not link platform documents their specifications rely on | Links added (`tools/b52.py`) | f-044, f-045 readmes | As row 93 |',
    '| 96 | The global Cupcake rules contradict each other and the files they protect | Not edited: they are the controls on AI agents. Saved as a task | `planned-work/cupcake-rules-corrections.md` (new) | A and B checked against the live files |',
    '| 97 | Step 7: whether the four client feature lists, the adaptation folders and the register agree | They agree; no correction | — | Compared by script |',
]
ed.apply([(L, log, log + '\n' + '\n'.join(new))])
text = open(L, encoding='utf-8').read().rstrip('\n') + (
    '\n- An adaptation may name shared rules that a reduced form does not build (suite design), rather than splitting f-016 into parts.\n'
    '- `/services` is f-054\'s route, so the website text written at set-up needs no `services` page key in f-027.\n'
    '- Step 7 verdicts follow the done test: an open question of intent makes a feature, and each project using it, not ready.\n')
open(L, 'w', encoding='utf-8', newline='\n').write(text)

ed.apply([
    (S, 'Step 7 (see "Next steps"). Steps 1 to 6 are done.',
        'Steps 1 to 7 are done. Next: apply David\'s answers to questions 25 to 29, then update the reports, `feature-ledger.md` (`tools/ledger.py`), `scoping-operation.md` and `Workflow.md`.'),
    (S, '7. Write `feature-ledger.md`', '7. Done 2026-12-24 (`tools/b51.py` to `b53.py`, `reports.py`). Write `feature-ledger.md`'),
    (S, '## Saved questions\n\n',
        '## Saved questions\n\n'
        'Open, asked 2026-12-24 (wording in the reports):\n\n'
        '- 25: correct the wording of the Mybizz-CS client feature list (`findings/z-unread.md` items 1 to 21)? Recommended: yes.\n'
        '- 26: label customer names in the `email_reply`, `invoice_message` and `quote_text` assists (`findings/y`)? Recommended: yes.\n'
        '- 27: add editing of email templates (f-018; `findings/y`)? Recommended: yes.\n'
        '- 28: add the `approval` set-up step (the one-to-one pledge) for Mybizz-Subs, Mybizz-CS and Mybizz-Ecom (f-003, f-049; `findings/z-unread.md` item 22)? Recommended: yes.\n'
        '- 29: research outside providers and write the missing `research.md` files? Recommended: yes, as a separate job.\n\n'),
])

# scoping-operation
for start, old, new_status in (('| 4 | Every project feature scoped', '| pending |', '| done 2026-12-24 |'),
                               ('| 3 | Every shared feature designed once', '| pending |', '| pending: audit questions 26 to 28 |'),
                               ('| 5 | Consistency check', '| pending |', '| pending: audit questions 26 to 28 |')):
    r = row(O, start)
    ed.apply([(O, r, r[:-len(old)] + new_status)])
for slug in ('| `mb-3-cs` | done 2026-12-16', '| `mb-1-fda` | done 2026-12-16', '| `mb-2-subs` | done 2026-12-17',
             '| `mb-4-ecom` | done 2026-12-17', '| `mb-5-mgmt` | (stage 2)'):
    r = row(O, slug)
    ed.apply([(O, r, r.replace('| pending |', '| done 2026-12-24 |', 1))])
for start, note in (('| 1 | The descriptions of shared features', ' Done 2026-12-24 by the readiness audit'),
                    ('| 7 | Each product\'s client-facing feature list', ' Checked 2026-12-24: the four lists agree with the register'),
                    ('| 10 | Global documents describe Mgmt', ' Done 2026-12-24 by the readiness audit')):
    r = row(O, start)
    cells = r.split(' | ')
    cells[-2] += '.' + note
    ed.apply([(O, r, ' | '.join(cells))])
r = row(O, '**Next action:**')
ed.apply([(O, r, '**Next action:** David answers questions 25 to 29 of the readiness audit (`planned-work/readiness-audit/final-report.md`); '
                 'the answers are applied; stages 3 and 5 are then marked done and `mb-1-fda` enters PDLF first.')])

# Workflow
for n, status in (('| 3        |', 'Done'), ('| 4        |', 'Done'), ('| 5        |', 'Done'), ('| 6        |', 'Done'),
                  ('| 7        |', 'Waits on answers')):
    r = next(x for x in lines(W) if x.startswith('|') and x.split('|')[1].strip() == '' and x.split('|')[3].strip() == n.strip('| ').strip())
    cells = r.split('|')
    cells[-2] = ' ' + status.ljust(len(cells[-2]) - 1)
    ed.apply([(W, r, '|'.join(cells))])
r = row(W, '1. The AI features have largely been left out')
ed.apply([(W, r, r + '\n\n   Checked 2026-12-24: the AI scoping is compared with the feature folders. Two gaps wait on answers (readiness audit questions 26 and 27).')])
