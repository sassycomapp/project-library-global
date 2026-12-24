"""Writes the step 7 reports into the records folder."""
R = '/mnt/c/dev/project-library-global/planned-work/readiness-audit/'


def write(name, body):
    head = f'---\ntitle: "{name}"\nupdated: "2026-12-24"\n---\n'
    open(R + name + '.md', 'w', encoding='utf-8', newline='\n').write(head + body.strip('\n') + '\n')


NONE = 'None open. Every removal asked for has your answer.'


def report(name, title, verdict, corrected, still_open, questions):
    write(name, '\n'.join(
        [f'# {title}', '', f'**Verdict: {verdict}**', '', '## Wrong, now corrected', '']
        + [f'- {x}' for x in corrected] + ['', '## Still open', ''] + [f'- {x}' for x in still_open]
        + ['', '## My questions', ''] + (['\n\n'.join(questions)] if questions else ['None.'])
        + ['', '## Removal requests', '', NONE]))


report('report-shared', 'Shared library',
       'READY.',
       ['The Vault would have refused the keys of five features.',
        'Payment, email and hosting records disagreed with the features, and one email rule would have taken over client mailboxes.',
        'Sign-in, backup and financial record rules had faults: old sessions passing again, and audit records deleted after 10 years.',
        'Names went to the AI in three writing helpers, and clients could not edit email wording.',
        'The test tools could not start the local app, never caught email, and failed correct code.'],
       ['The Cupcake rules (limits on the AI in OpenCode) have 11 faults. Saved as a task; they do not affect PDLF.',
        'The facts that only a provider account can prove are not yet tested; each `research.md` lists them.'],
       [])

report('report-mb-3-cs', 'Mybizz-CS',
       'READY, WAITING for one PDLF change.',
       ['15 features had no entry in the project architecture.',
        'Screens and user flows had a tax rate typed by hand, a two-box legal step and no place for the Stripe key.',
        'Standard documents put platform keys in the client Vault and promised a retry queue nothing builds.',
        'The client feature list left out the front desk and promised more than the designs give.',
        'A customer typing another email could use that customer\'s session package.'],
       ['PDLF has no way to retire the first run\'s records. Mybizz-CS cannot start again until PDLF can.',
        'App 1 still holds the first run\'s code and test files. The new run replaces them.',
        'Starter files fail some checks; PDLF Step 11 has to fix them.'],
       [])

report('report-mb-1-fda', 'Mybizz-FDA',
       'READY.',
       ['The front desk features contradicted each other in many places.',
        'The demo sign-in code was blocked, and follow-ups never started.',
        'The referral banner sat on the wrong emails.',
        'Records asked Mybizz-FDA clients for Stripe set-up they do not have.',
        'The launch guide said Mybizz-FDA is sold globally; it is sold in Mybizz\'s markets only.'],
       ['Starter files fail some checks: remember-me is on and one screen has untranslated words. PDLF Step 11 has to fix them.'],
       [])

report('report-mb-2-subs', 'Mybizz-Subs',
       'READY.',
       ['Uploading existing members was promised and designed nowhere.',
        'Uploaded members recorded no agreement to the terms.',
        'A typed email could use a member\'s discount or included sessions.',
        'Member prices did not know the booking time.',
        'The client feature list promised more than the designs give.'],
       [
        'Starter files fail some checks; PDLF Step 11 has to fix them.'],
       [])

report('report-mb-4-ecom', 'Mybizz-Ecom',
       'READY.',
       ['Gift cards never received the recipient, message or code.',
        'The abandoned cart link could not go in the email, and reminders did not stop after an order.',
        'A guest typing a member\'s email paid the member price.',
        'Returns could not be fully entered, and part withdrawal was impossible.',
        'The order life-cycle document disagreed with the features.'],
       ['Starter files fail some checks; PDLF Step 11 has to fix them.'],
       [])

report('report-mb-5-mgmt', 'Mybizz-Mgmt',
       'READY, WAITING until the four products are built and audited.',
       ['Setting up a new client would have failed.',
        'Restoring Mybizz\'s own records could never succeed.',
        'Mgmt\'s Vault would have refused its own keys.',
        'The Paddle task created one product at one price.',
        'An exposed client key could only be replaced once a year.'],
       ['Its scope is adjusted after the standards audit, as planned.',
        'PDLF runs a health check as Mgmt enters. That check expects a ledger entry for Mgmt, which does not exist yet.',
        'Starter files fail some checks; PDLF Step 11 has to fix them.'],
       [])

SCAN = 'Code checker, passed / failed / to review / not applicable (46 checks)'
write('report-testing', '''
# Testing report

**Verdict: documents are checked; no app behaviour is proven, because nothing is built.**

Tests written and not run: 1,647. None counts as passed. The per-project numbers below overlap, because projects share features.

## Shared library

- Full: 49 of 49 shared features read; standards, decisions, specifications, security and test documents read.
- Full: links, all documents; schema, 187 tables; 955 rules, each with a written test.
- Full: the test runtime and templates, 9 of 9 tests on a throwaway app. The code checker caught every planted fault.
- Partial: Cupcake rules, two of 11 faults checked. Email stand-in not tried with Amazon's library.
- Secrets: the only hits are Anvil's own example files. **Confidence: MEDIUM**, because each document was read once.

## Mybizz-CS

- Full: 53 of 53 features; 3 of 3 apps validate; 1,153 tests written, not run.
- ''' + SCAN + ''': App 1 35/5/2/4, App 2 34/4/0/8, App 3 34/4/0/8.
- Not tested: App 1's earlier tests. One needs a library that is not installed; one needs the private settings file and creates users.
- Secrets: none in history. App 1 has two local files with key-like text, both kept out of GitHub.
- **Confidence: MEDIUM**, because the earlier code is replaced by a new run.

## Mybizz-FDA

- Full: 28 of 28 features; 3 of 3 apps validate; 625 tests written, not run.
- ''' + SCAN + ''': App 1 32/7/0/7, App 2 34/4/0/8, App 3 34/4/0/8.
- Not tested: anything that needs built code or an outside company.
- Secrets: none.
- **Confidence: MEDIUM**, because nothing is built.

## Mybizz-Subs

- Full: 53 of 53 features; 3 of 3 apps validate; 1,194 tests written, not run.
- ''' + SCAN + ''': App 1 34/5/0/7, App 2 34/4/0/8, App 3 34/4/0/8.
- Not tested: anything that needs built code or an outside company.
- Secrets: none.
- **Confidence: MEDIUM**, because nothing is built.

## Mybizz-Ecom

- Full: 59 of 59 features; 3 of 3 apps validate; 1,250 tests written, not run.
- ''' + SCAN + ''': App 1 33/6/0/7, App 2 35/3/0/8, App 3 34/4/0/8.
- Not tested: anything that needs built code or an outside company.
- Secrets: none now. The library's history holds example keys from removed third-party documents.
- **Confidence: MEDIUM**, because nothing is built.

## Mybizz-Mgmt

- Full: 18 of 18 features; 1 of 1 app validates; 314 tests written, not run.
- ''' + SCAN + ''': 33/6/0/7.
- Not tested: anything that needs built code or an outside company.
- Secrets: none.
- **Confidence: MEDIUM**, because its scope changes after the four products.

## Code checker failures

All are in starter files or earlier code: standard tables missing, one package without a fixed version, sign-in settings, untranslated words, and in Mybizz-CS App 1 two money tables linked to bookings.
''')

write('final-report', '''
# Final report

**Overall verdict: ready. Mybizz-FDA can enter PDLF after the commit.**

| Project | Verdict |
|---|---|
| Mybizz-FDA | READY |
| Mybizz-Subs | READY |
| Mybizz-CS | READY, WAITING for a PDLF change |
| Mybizz-Ecom | READY |
| Mybizz-Mgmt | READY, WAITING for the four products |
| Shared library | READY |

## Features

- 81 main features and 112 parts: 193 rows. 49 main features shared, 32 in one project.
- Corrected 181, verified 12, waiting 0, failed 0.
- 955 rules, each with a written test. 1,647 tests written, none run.

## Biggest risks

1. Nothing is built, so no behaviour is proven.
2. PDLF's local test commands do not run inside Claude Code's safety box. You approve them each time.
3. Starter files fail some checks, and PDLF Step 11 keeps some existing files.
4. The facts that only a provider account can prove are not yet tested. Each `research.md` lists them.
5. The Cupcake rules are wrong in places. This matters only in OpenCode.

## What you do next

1. Run `commit-all.sh`.
2. Start PDLF with Mybizz-FDA, first in the build order.
''')
print('written')
