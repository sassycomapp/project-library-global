"""Records David's answers of 2026-12-24 in the suite decisions (done test item 6)."""
import re

P = '/mnt/c/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md'

# (title, question, settles, answer)
D = [
    ('One confirmation after STOP', 'After a customer sends STOP, is any message still sent?', 'Mybizz-FDA concept and architecture explainer.', 'One confirmation, then nothing further.'),
    ('Languages of the Mybizz-FDA screens', 'Are the Mybizz-FDA screens in English only at first?', 'Mybizz-FDA feature list.', 'English, French, German, Spanish and Italian.'),
    ('The two acknowledgements at set-up', 'Does the Owner acknowledge the data Mybizz holds, as well as responsibility for the policies?', 'f-026.2.', 'Yes, on the same screen.'),
    ('The exchange rate of the AI gateway', 'Is the dollar rate typed by hand or fetched?', '`mb-5-mgmt` f-079.', 'Fetched automatically.'),
    ('Payment at booking in Mybizz-Subs', 'Does Mybizz-Subs take payment when a class or session is booked?', 'f-031.5; Mybizz-Subs column of the register.', 'Yes, in full only: no deposit, pay on the day or invoice.'),
    ('Who sees the Memberships settings', 'Is the Memberships tab for the Owner only?', 'f-004.', 'Owner and Manager.'),
    ('Uploading existing members', 'Can a Mybizz-Subs client bring in members who already pay?', '`mb-2-subs` f-051.', 'Yes, by upload, each with a "paid up to" date.'),
    ('Member segments', 'Are there ready-made segments by membership status?', 'f-016; `mb-2-subs` f-051.', 'Yes: active, paused, overdue and former members.'),
    ('Early fraud warnings', 'Is the client told of an early fraud warning from Stripe?', 'f-036; `stripe-config`.', 'Yes. No money moves.'),
    ('A second acknowledgement switch', 'A setting for legal compliance had no described purpose. Is it kept?', 'f-004 schema.', 'No.'),
    ('Agreement of uploaded members', 'What shows that uploaded members agreed to the terms and renewal?', '`mb-2-subs` f-051.', 'The team confirms it before an upload, and the confirmation is logged.'),
    ('Boxes for time paid ahead', 'What happens to boxes for time an uploaded member has already paid for?', '`mb-2-subs` f-051.', 'Boxes are made for each prepaid period still to start, and the upload screen says how they are dated.'),
    ('The financial audit log', 'Is the financial audit log ever deleted?', 'f-008; f-035.', 'Never. It is held in the client\'s bucket after 30 days.'),
    ('Paying for repeated bookings', 'Are repeated bookings paid up front, and do they run until cancelled?', 'f-031.', 'A repeat is never paid up front, and repeats end within 12 months.'),
    ('A public sale on a member price list', 'Does a public sale apply on top of a price-list price?', '`mb-4-ecom` f-064.', 'No. The lower of the two prices applies.'),
    ('How long an order is kept for collection', 'Does the collection email state it?', 'f-041.', 'Yes.'),
    ('Member prices and credits need sign-in', 'Can a typed email address use a member discount, an included session or a package credit?', 'f-031; f-040; `mb-2-subs` f-050.', 'No. The customer signs in, or the team makes the order or booking.'),
    ('Assisted setup for Mybizz-FDA', 'Is assisted setup sold for Mybizz-FDA?', 'Tiers model; f-003; f-013.', 'No.'),
    ('The company plan', 'Does the company plan name all four products?', '`mybizz-live-business-plan`.', 'Yes.'),
    ('Order of build and launch', 'In what order are the products built and marketed?', 'Business plans.', 'All five applications are built one at a time in number order, set up and tested before marketing. Mybizz-FDA is marketed first; Mybizz-Subs, Mybizz-CS and Mybizz-Ecom then launch together.'),
    ('Status colours and page widths', 'Are status colours and page widths added to the theme?', '`planned-work\\theme-status-colours-and-page-widths.md`.', 'Yes, later, as David\'s change to the theme.'),
    ('What the client feature lists promise', 'The Mybizz-CS feature list says more than the designs give in places. Is the wording corrected?', '`mb-3-cs-feature-list`.', 'Yes. The list states what the designs give, and no feature leaves it.'),
    ('Customer names and the writing assists', 'Do the email reply, invoice message and quote text assists send customer names to the AI?', 'f-022.', 'No. Labels are sent in place of names and contact details. Spoken requests and front desk drafting include names as said or written.'),
    ('Editing email templates', 'Can a client change the wording of its automatic emails?', 'f-018.', 'Yes, the Owner or a Manager, in Settings.'),
    ('The one-to-one pledge in the platform applications', 'Do Mybizz-Subs, Mybizz-CS and Mybizz-Ecom ask for the pledge at set-up?', 'f-003; f-049.', 'Yes, as Mybizz-FDA does.'),
    ('Research outside the PC on providers', 'May Claude check provider facts at the providers\' websites and write the research notes?', '`planned-work\\provider-research.md`.', 'Yes, as a separate job before building.'),
]

s = open(P, encoding='utf-8', newline='').read().rstrip('\n')
assert '## 51.' not in s
n = 50
for title, q, settles, answer in D:
    n += 1
    s += f'\n\n## {n}. {title}\n\n**Question:** {q}\n\n**Settles:** {settles}\n\n**Answer:** {answer} Agreed, 2026-12-24.'
s = re.sub(r'^updated: "[\d-]+"', 'updated: "2026-12-24"', s, count=1, flags=re.M)
open(P, 'w', encoding='utf-8', newline='').write(s + '\n')
print('decisions 51 to', n)
