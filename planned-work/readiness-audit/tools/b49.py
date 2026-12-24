"""R21 (approved by David 2026-12-24) and the RichText name prefix; records."""
import ed

A = ed.G + 'planned-work/readiness-audit/'
L = A + 'remediation-log.md'
S = A + 'audit-state.md'
R = ed.G + 'security-global/testing/sec-testing-independent-review.md'
N = ed.G + 'specifications-global/spec-nomenclature.md'

ed.apply([
    (R, 'Low-risk changes, per Sentinel\'s own step-intensity table (`mb-sentinel-review` Section 1), may not warrant this — the requirement scales with the same intensity already defined there.',
        'None identified.'),
    (N, '| Plot | `plot_` |\n', '| Plot | `plot_` |\n| RichText | `rt_` |\n'),
])

log = open(L, encoding='utf-8').read().split('\n')
row87 = next(line for line in log if line.startswith('| 87 |'))
ed.apply([
    (L, row87, row87 + '\n'
     '| 88 | A security document let a low-risk change skip the independent review that test SC-15 requires for every security-relevant change | Sentence replaced by "None identified.", approved by David on 2026-12-24 (removal R21) | `sec-testing-independent-review.md` | `mb-doc-check.py` |\n'
     '| 89 | `RichText` is allowed by the UI standards and had no name prefix | Prefix `rt_` added | `spec-nomenclature.md` 1.6 | As row 88 |'),
    (S, 'R21 is open: in `security-global/testing/sec-testing-independent-review.md`, "Known Exceptions", the sentence beginning "Low-risk changes" would become "None identified.". It contradicts test SC-15, which reviews every security-relevant change. Recommended: yes.\n',
        'None is open.\n\n'
        '- R21: David approved 2026-12-24; the low-risk exception removed from `sec-testing-independent-review.md` (`tools/b49.py`).\n'),
    (S, '`tools/b41.py` to `b48.py`). Waiting for David\'s `commit-all.sh`. **Step 3 is complete.**',
        '`tools/b41.py` to `b48.py`). Committed 2026-12-24. **Step 3 is complete.** R21 and the `RichText` prefix (`tools/b49.py`) wait for David\'s `commit-all.sh`.'),
])
