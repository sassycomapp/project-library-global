"""Step 3, last group: catalogue, method and the rules the findings in findings/x touch."""
import ed

T = ed.G + 'test-suite/'
C = T + 'ts-catalogue.md'
M = T + 'ts-method.md'
L = T + 'tools/ts_local.sh'

ed.apply([
    (C, '| `ST` | 13 |', '| `ST` | 15 |'),
    (C, '| `LG` | 7 |', '| `LG` | 14 |'),
    (C, '**115**', '**124**'),
    (C, 'all seven dark tokens are defined', 'light and dark colours come only from the chosen theme palette'),
    (C, 'every entry point is rate-limited |', 'every entry point is rate-limited, except an endpoint that has checked its caller\'s signature or token |'),
    (C, 'email headers and uploads checked', 'email headers checked (uploads are proven by SC-07)'),
    (C, '`org_id`, `instance_id`) |', '`org_id`, `instance_id`); `mb-5-mgmt`\'s `client_id` links to its own `clients` registry are not one |'),
    (C, 'remember-me and remembered second factor at most 7 days; embedding off', 'open sign-up, remember-me and a remembered second factor are off; embedding off'),
    (C, 'with the same placeholders and plural forms |', 'with the same placeholders and plural forms; `mb-5-mgmt`\'s screens are English only, its emails are not |'),
    (C, 'a forged, altered or old event gets 400 and changes nothing', 'a forged or altered event gets 400 (Easyship and SMSGate: 401) and changes nothing, and so does a Stripe event older than the library\'s tolerance'),
    (C, 'unsubscribe link (local mail catcher)', 'unsubscribe link (in the local mail catcher, which receives both Anvil\'s emails and those sent through the SES API)'),
    (C, 'breached passwords refused, no composition rules; ten failures lock the account',
        'breached passwords and passwords holding the application\'s name, the business\'s name or the email address refused, no composition rules; five failures within 15 minutes lock sign-in for the address for 15 minutes'),
    (C, 'the Owner\'s high-value functions are refused while', 'every Owner-only function is refused to an Owner while'),
    (C, 'credential changes need the current password and send a notice |', 'credential changes need the current password and send a notice; a second-factor reset and a Vault code reset work only by their emailed links, and each is logged |'),
    (C, 'Payment is taken only on the gateway\'s page or fields', 'Payment is taken only in Stripe Checkout (its page or its embedded form) or the Stripe customer portal, never in the app\'s own inputs'),
    (C, 'its connection limit of 3, 60-second', 'its connection limit of 3 (10 for an Enterprise client), 60-second'),
    (ed.G + 'specifications-global/spec-regulatory-compliance-baseline.md', 'card details are taken only on Stripe Checkout\'s hosted page, never in the app\'s own inputs',
        'card details are taken only in Stripe Checkout (its hosted page or its embedded form), never in the app\'s own inputs'),
    (ed.G + 'shared-features/shared-f-004/schema.md', 'SES region, tenant name, configuration set', 'SES region, tenant name (`ses_tenant`), configuration set'),

    (M, '| `tools\\ts_local.sh` | Writes an app\'s `.env`, starts and stops its local runtime, and runs test commands with `.env` loaded |',
        '| `tools\\ts_local.sh` | Writes an app\'s `.env`, starts and stops its local runtime, and runs test commands with `.env` loaded |\n'
        '| `tools\\ses_standin.py` | The local stand-in for the SES API, which `ts_local.sh` starts and which delivers into the mail catcher |'),
    (M, 'starts the mail catcher on port 8025 and the App Server', 'starts the mail catcher on port 8025, the local stand-in for the SES API on port 8026 and the App Server'),
    (M, '- `bash ts_local.sh APP_FOLDER stop` stops both.', '- `bash ts_local.sh APP_FOLDER stop` stops them all.\n\n'
        'The runtime runs in a WSL terminal or in a command outside Claude Code\'s sandbox, which blocks the built-in database. '
        'App 3 holds no code and no `tests` folder; it is scanned with `python3 ts_scan.py APP3_FOLDER --role app3 --config APP1_FOLDER/tests/ts-config.yaml`.'),

    (L, 'TMPDIR is unset). Inside Claude Code\'s sandbox each command has its own\n# network, so there start, run and stop go in one command.',
        'TMPDIR is unset). The runtime does not start inside Claude Code\'s sandbox,\n# which blocks the Unix socket of the built-in database.'),
    (L, 'fuser -k "${port}/tcp" 2>/dev/null || true', 'fuser -k "${port}/tcp" >/dev/null 2>&1 || true'),
    (T + 'templates/ts-config.yaml', '# from the app folder.\naccess_matrix: ""',
        '# from the app folder, for example\n# ../mb-3-cs-project-library/docs-local/design/app1/access-matrix.yaml\naccess_matrix: ""'),
])
