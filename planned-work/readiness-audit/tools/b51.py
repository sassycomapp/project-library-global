"""Step 7: corrections found while comparing the five projects (findings/y, z and the open observations)."""
import ed

G = ed.G
S = ed.SF
B = '/mnt/c/data-mybizz-mgt/business/mybizz-live/mybizz-live-business-setup.md'

ed.apply([
    (S + 'f-023/specification.md', 'for the user to insert, edit or discard.',
        'for the user to edit, copy or discard, and to insert when the user is on the assist\'s own page (f-022 specification 1.4).'),
    (G + 'docs-platform/project-suite-scope/mybizz-feature-register.md', 'Payment at booking: in full, by deposit or on the day',
        'Payment at booking: in full, by deposit or on the day, or by invoice'),
    (G + 'docs-standard-global/docstd-feature-organisation.md', 'it never changes or overrides it.',
        'it never changes or overrides it. It may name rules of the shared feature that the project does not build, where the suite design gives that project a reduced form.'),
    (G + 'specifications-global/spec-translation.md', 'each user\'s screens, emails and help videos follow that user\'s own language (`users.language`).',
        'each user\'s screens, emails and help videos follow that user\'s own language (`users.language`). The chat window\'s own texts follow the visitor\'s browser language where it is offered (f-044 rule 3).'),
    (B, 'each with the fixed local prices in the other currencies of the billing specification. |',
        'each with the fixed local prices in the other currencies of the billing specification. Create the Mybizz-Subs and Mybizz-Ecom subscriptions, at the prices of the tiers model (`project-library-global`, `adr-global\\adr-tiers-model.md`), when those products launch. |'),
    (B, 'or £119 a month or £1,190 a year for Mybizz-CS.', 'or £119 a month or £1,190 a year for Mybizz-CS, Mybizz-Subs or Mybizz-Ecom.'),
])

p = S + 'f-023/tests.md'
lines = open(p, encoding='utf-8').read().split('\n')
last = next(i for i, line in enumerate(lines) if line.startswith('| f-023-AT-57 |'))
ed.apply([(p, lines[last], lines[last] + '\n| f-023-AT-58 | A phone or PC with Chrome, Edge, Safari or Firefox | In each, speak a question and play the answer | The speech is turned into text and the answer plays | 1 | BR |')])
