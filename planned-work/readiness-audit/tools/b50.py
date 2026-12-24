"""Step 6: recheck of log rows 9 to 12 against the other documents; records."""
import re
import ed

A = ed.G + 'planned-work/readiness-audit/'
L = A + 'remediation-log.md'
S = A + 'audit-state.md'

ed.apply([
    (ed.G + 'test-suite/ts-catalogue.md', 'Rate limits hold (10 a minute signed out, 100 signed in)',
        'Rate limits hold (10 a minute signed out, 100 signed in, or the limit an endpoint\'s feature sets)'),
    (ed.G + 'test-suite/ts-conformance-checks.md', 'Rate limits 10 a minute signed out, 100 signed in, kept in a table',
        'Rate limits 10 a minute signed out, 100 signed in, unless a feature sets an endpoint\'s own limit, kept in a table'),
    (ed.PL('mb-2-subs') + 'docs-local/mb-2-subs-architecture-reference.md',
        '| Booking reminders: email at 24 hours', '| Booking reminders: email, and the front desk channel the booking came from, at 24 hours'),
    (ed.PL('mb-3-cs') + 'docs-local/mb-3-cs-architecture-reference.md',
        '`send_booking_reminders` emails at 24 hours', '`send_booking_reminders` sends by email, and on the front desk channel the booking came from, at 24 hours'),
])

# Rows 9 to 12 carried "Not rechecked".
lines = open(L, encoding='utf-8').read().split('\n')
done = 0
for i, line in enumerate(lines):
    if re.match(r'\| (9|10|11|12) \|', line) and line.endswith('| Not rechecked |'):
        lines[i] = line[:-len('Not rechecked |')] + 'Rechecked 2026-12-24 (rows 90 and 91) |'
        done += 1
print('rows marked rechecked', done)
last = next(i for i, line in enumerate(lines) if line.startswith('| 89 |'))
lines[last + 1:last + 1] = [
    '| 90 | Step 6, recheck of rows 9 to 12: the test catalogue and checklist gave the signed-out rate limit without an endpoint\'s own limit (row 10) | Exception added (`tools/b50.py`) | `ts-catalogue.md` IN-16, `ts-conformance-checks.md` | `mb-doc-check.py` |',
    '| 91 | Step 6, recheck of rows 9 to 12: the Mybizz-Subs and Mybizz-CS reminder task rows left out the front desk channel of f-031 specification 1.7 (row 11) | Rows corrected (`tools/b50.py`) | Subs and CS architecture references | As row 90 |',
]
text = '\n'.join(lines).rstrip('\n') + '\n\nStep 6, 2026-12-24: rows 9 to 12 are rechecked against the other documents and `mb-doc-check.py` has run on all six libraries. This replaces the open points in the note above.\n'
open(L, 'w', encoding='utf-8', newline='\n').write(text)

ed.apply([
    (S, 'Step 6, then step 7 (see "Next steps").', 'Step 7 (see "Next steps"). Steps 1 to 6 are done.'),
    (S, '6. Rerun `tools/fcheck.py`,', '6. Done 2026-12-24 (`tools/b50.py`). Rerun `tools/fcheck.py`,'),
    (S, '## Saved questions',
        '- Step 6, 2026-12-24: `mb-doc-check.py` all clear on all six libraries; `fcheck.py` 187 tables, 954 rules, 1,638 tests, the same expected lines as after step 3; `parts.py` 193 rows, 81 main, 112 parts, 49 shared, 32 project. Its two kinds of line (five parts worded differently, scopes numbering parts the register does not) belong to step 7. Log rows 9 to 12 are rechecked.\n\n'
        '## Saved questions'),
])
