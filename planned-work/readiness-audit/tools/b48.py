"""Step 3, last group: remediation log and audit state."""
import ed

A = ed.G + 'planned-work/readiness-audit/'
L = A + 'remediation-log.md'
S = A + 'audit-state.md'

log = open(L, encoding='utf-8').read().split('\n')
row84 = next(line for line in log if line.startswith('| 84 |'))
rows = [
    '| 85 | Reader x, test-suite: the scanner ran no ST-15; allowed remember-me and open sign-up; failed correct code (Stripe\'s verification call, `require_permission`, Mgmt\'s client links); missed theme text, a swallowed guard, unpinned packages and a missing App 2 dependency | Scanner corrected (`tools/b45.py`) | `test-suite/tools/ts_scan.py`, `ts_report.py` | Planted faults on a throwaway app all reported; 13 app folders rescanned |',
    '| 86 | The local runtime gave the app no keys, fetched one dependency flag wrongly and wrote to a fixed `/tmp`; emails sent through the SES API never reached the mail catcher; test users did not match f-001 | Runtime and templates corrected, SES stand-in added (`tools/b42.py`, `b43.py`, `b44.py`, `b46.py`) | `ts_local.sh`, `ses_standin.py` (new), `conftest.py`, `pytest.ini`, `ts-config.yaml` | 9 of 9 tests pass on a throwaway app, with a separate Postgres in place of the built-in one |',
    '| 87 | Catalogue counts and wording against f-001, the API standard, fair-use limits and dark mode; the Baseline refused the embedded Checkout form that Mybizz-Ecom uses | Corrected (`tools/b47.py`) | `ts-catalogue.md`, `ts-method.md`, regulatory baseline, f-004 schema | `mb-doc-check.py`, `fcheck.py`: no new line |',
]
decisions = [
    '- The application\'s SES email is caught locally by a stand-in that the AWS SDK is pointed at (`AWS_ENDPOINT_URL_SESV2`). This holds f-018 to the AWS SDK for sending.',
    '- The Stripe embedded Checkout form counts as Stripe Checkout.',
    '- The SES tenant name is stored as `ses_tenant`, so the tenant scan stays strict.',
    '- A webhook or management endpoint needs no rate-limit marker: it has checked its caller\'s signature or token (f-009).',
]
ed.apply([(L, row84, row84 + '\n' + '\n'.join(rows))])
text = open(L, encoding='utf-8').read().rstrip('\n') + '\n' + '\n'.join(decisions) + '\n'
open(L, 'w', encoding='utf-8', newline='\n').write(text)

ed.apply([
    (S, 'R17 to R20 are done. Waiting for David\'s `commit-all.sh`.\n',
        'R17 to R20 are done. Committed 2026-12-24.\n'
        '- Step 3, last group (`security-global`, `test-suite`): done 2026-12-24 (`findings/w`, `x`; `tools/b41.py` to `b48.py`). Waiting for David\'s `commit-all.sh`. **Step 3 is complete.**\n'),
    (S, 'Step 3, last group: `security-global` and `test-suite` (added by David 2026-12-24).',
        'Step 6, then step 7 (see "Next steps").'),
    (S, '3. Read these areas,', '3. Done 2026-12-24. Read these areas,'),
    (S, '- `security-global` and the `test-suite` documents are now the last reading group of step 3.\n\n', ''),
    (S, '## PDLF entry checks so far',
        '- Scanner after step 3, 46 checks each (ST-15 added): FDA app1 32/7/0/7, app2 34/4/0/8, app3 34/4/0/8; Subs app1 34/5/0/7, app2 34/4/0/8, app3 34/4/0/8; CS app1 35/5/2/4, app2 34/4/0/8, app3 34/4/0/8; Ecom app1 33/6/0/7, app2 35/3/0/8, app3 34/4/0/8; Mgmt 33/6/0/7.\n'
        '- The added failures are starter-file matters in app folders, not edited: `plotly` not pinned (13 folders); remember-me on and a remembered second factor; the words "Home" on a starter form and no `en.py`; `mb-3-cs-app1` links `invoice` and `payments` to bookings and customer packages, which the feature schemas do not.\n'
        '- `mb-3-cs-app1/tests` holds earlier copies of `conftest.py` and `ts-config.yaml`; PDLF Step 11 has to copy the corrected templates over them.\n'
        '- The local runtime does not run inside Claude Code\'s sandbox. In PDLF, David approves its `start`, `run` and `stop` commands to run outside the sandbox.\n\n'
        '## PDLF entry checks so far'),
    (S, '## Removal requests\n\nNone is open.\n',
        '## Removal requests\n\n'
        'R21 is open: in `security-global/testing/sec-testing-independent-review.md`, "Known Exceptions", the sentence beginning "Low-risk changes" would become "None identified.". It contradicts test SC-15, which reviews every security-relevant change. Recommended: yes.\n'),
])
