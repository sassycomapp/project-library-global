"""Removals R13 to R16, Mybizz-CS docs-local, approved by David on 2026-12-24. Run once, after b32.py.
Nothing is written unless every change matches.
Run:  python3 /mnt/c/temp/readiness-audit/b33.py
"""
import os, re, sys, subprocess

ROOT = os.environ.get('ROOT', '')          # set only for testing on copies
D = ROOT + '/mnt/c/dev/'
G = D + 'project-library-global/'
CS = D + 'dev-mb-3-cs/mb-3-cs-project-library/'
AUD = G + 'planned-work/readiness-audit/'

E = []
def R(p, old, new): E.append((p, old, new))

p = CS + 'docs-local/DESIGN.md'
# R13: the trust strip and the four old section orders
R(p, '6. **Trust / proof strip** — trust data points using theme text and card patterns.\n7. **CTA / contact band**', '6. **CTA / contact band**')
R(p, '8. **Footer** — Shared FooterComponent', '7. **Footer** — Shared FooterComponent')
R(p, 'Section order: Hero → Intro → Services → Video → Testimonials → Trust strip → CTA band → Footer.',
     'Section order: Hero → Intro → Features → Services showcase → Testimonials → Video → Gallery → CTA band → Map → Contact → Footer.')
R(p, 'Section order: Hero (shorter) → Services showcase → Trust strip → Testimonials → Intro (shorter) → CTA band → Video (optional) → Footer.',
     'Section order: Hero (shorter) → Services showcase → Features → Testimonials → CTA band → Video (optional) → Contact → Footer.')
R(p, 'About and video support but do not lead.', 'Video supports but does not lead.')
R(p, 'Section order: Hero (strong booking CTA) → CTA band → Trust strip → Services showcase → Testimonials → Video (optional) → Intro (short reinforcing) → Footer.',
     'Section order: Hero (strong booking CTA) → Services showcase → CTA band → Testimonials → Features → Map → Contact → Footer.')
R(p, 'CTA appears twice near top. Trust data moved up to support conversion.', 'CTA appears twice near top.')
R(p, 'Section order: Hero (concise) → Intro (very brief) → Trust strip (compact) → CTA band → Footer.',
     'Section order: Hero (concise) → Intro (very brief) → Testimonials → Contact → Footer.')
R(p, 'Hides: carousel, full services grid, full testimonials, video.', 'Hides: carousel, services grid, video.')
# R14: the swapped content panel
R(p, 'Layouts are shells; content panels are swappable templates.\n',
     'Each public page is a routed form on the public layout. The variants of one page (homepage, blog list, blog post, landing page) are chosen inside that page form.\n')
R(p, """### Content Panel Pattern

```text
Public Layout (NavigationDrawerLayout)
├── App Bar
├── Navigation
└── ContentPanel
    ├── HomePageTemplate
    ├── BlogListTemplate
    ├── BlogPostTemplate
    ├── AboutPageTemplate
    ├── ContactPageTemplate
    └── ServicePageTemplate
```

""", '')
# R15: two open notes
R(p, " (Flagged for David's approval with this document.)", '')
R(p, '**Wireframe:** To be created.\n', '')
# R16: the retry promise
R(CS + 'docs-local/user-flows.md', 'the action is queued and retried in the background; the Owner is notified if it keeps failing.',
  'the action is refused or recorded as failed with a clear message, as the feature\'s specification sets out (an email shows "Email not sent"; an upload asks the user to try again).')

# ---------------------------------------------------------------- audit records
p = AUD + 'audit-state.md'
R(p, 'Removal requests R13 to R16 are open.', 'R13 to R16 are done (`tools/b33.py`); R17 is open.')
start, end = 'Open, asked 2026-12-24 (all in Mybizz-CS `docs-local`):\n', 'Recommend: say the action is refused or recorded as failed, with a clear message.\n'
state = open(p, encoding='utf-8').read()
if start in state and end in state:
    R(p, state[state.index(start):state.index(end) + len(end)], """Open:

- R17 (found 2026-12-24, not yet asked in a report): `docs-standard-local/integration-architecture.md` of Mybizz-CS says that when R2 is unavailable "the write is queued and retried (Background Tasks); the Owner is told if it keeps failing", the same promise R16 removed from `user-flows.md`. Ask with the CS standard documents.

- R13: David approved 2026-12-24; the trust strip removed from `DESIGN.md` and its four homepage section orders replaced by f-058's (`tools/b33.py`).
- R14: David approved 2026-12-24; the content panel pattern removed from `DESIGN.md`.
- R15: David approved 2026-12-24; the approval flag on the menu style and "Wireframe: To be created" removed from `DESIGN.md`.
- R16: David approved 2026-12-24; "queued and retried in the background" replaced in `user-flows.md`.
""")
R(p, '## Observations to judge (not yet findings or corrections)\n',
     "## Observations to judge (not yet findings or corrections)\n\n- Mybizz-CS `scaffold-spec.md` (Server code, template paragraph) makes the four homepage layouts separate forms; f-058 makes a layout a section order. Judge with the CS standard documents.\n")
log = AUD + 'remediation-log.md'
R(log, '\nOn 2026-12-24 `fcheck.py` and `parts.py` were rerun',
  '| 75 | A homepage "trust strip" no feature has and old section orders; a swapped content panel; two open notes; a retry promise no feature keeps | Removed or replaced, approved by David on 2026-12-24 (removals R13 to R16; `tools/b33.py`) | Mybizz-CS `DESIGN.md`, `user-flows.md` | `fcheck.py` and `mb-doc-check.py` run by the script |\n\nOn 2026-12-24 `fcheck.py` and `parts.py` were rerun')

# ---------------------------------------------------------------- check everything, then write
if '| 75 |' in open(log, encoding='utf-8').read():
    sys.exit('Already applied. Nothing changed.')
text, bad = {}, []
for p, old, new in E:
    if p not in text:
        text[p] = open(p, encoding='utf-8', newline='').read()
    c = text[p].count(old)
    if c != 1:
        bad.append((p.split('/mnt/c/')[1], c, old[:90]))
        continue
    text[p] = text[p].replace(old, new)
# the log row joins the table: no blank line before it
text[log] = text[log].replace('\n\n| 75 |', '\n| 75 |')
if bad:
    for b in bad:
        print('NOT MATCHED', b)
    sys.exit(f'{len(bad)} of {len(E)} changes did not match. Nothing changed. Paste this to Claude.')
for p, s in text.items():
    s = re.sub(r'^updated: "[\d-]+"', 'updated: "2026-12-24"', s, count=1, flags=re.M)
    open(p, 'w', encoding='utf-8', newline='').write(s)
open(AUD + 'tools/b33.py', 'w', encoding='utf-8', newline='').write(open(__file__, encoding='utf-8').read())
print(f'APPLIED: {len(E)} changes in {len(text)} files. Records updated.')

if ROOT:
    sys.exit(0)
print('\nChecks:')
ok = True
for lib in ('/mnt/c/dev/project-library-global', '/mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library',
            '/mnt/c/dev/dev-mb-2-subs/mb-2-subs-project-library', '/mnt/c/dev/dev-mb-4-ecom/mb-4-ecom-project-library',
            '/mnt/c/data-mybizz-mgt'):
    r = subprocess.run(['python3', '/mnt/c/mybizz/scripts/mb-doc-check.py', 'check', '--root', lib], capture_output=True, text=True)
    ok &= r.returncode == 0
    print(' ', lib.split('/')[-1], 'PASS' if r.returncode == 0 else 'FAIL')
    if r.returncode:
        print((r.stdout + r.stderr)[-1500:])
r = subprocess.run(['python3', AUD + 'tools/fcheck.py'], capture_output=True, text=True)
line = r.stdout.splitlines()[1] if r.stdout.count('\n') > 1 else r.stderr[-300:]
same = line == 'tables 187 rules 954 tests 1637'
ok &= same
print('  feature check', 'PASS' if same else 'FAIL', line)
print('\nALL CHECKS PASSED. Now run commit-all.' if ok else '\nA check failed. Paste this output to Claude.')
