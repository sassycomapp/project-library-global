"""David's answers to questions 25 to 28 (all yes), 2026-12-24."""
import ed

B = '/mnt/c/data-mybizz-mgt/business/'
L = B + 'mybizz-cs/mb-3-cs-feature-list.md'


def lines_like(path, start):
    found = [x for x in open(path, encoding='utf-8').read().split('\n') if x.startswith(start)]
    assert len(found) == 1, (path, start, len(found))
    return found[0]


def replace_lines(path, pairs):
    ed.apply([(path, lines_like(path, start) + '\n', new + '\n') for start, new in pairs])


def after(path, start, new):
    line = lines_like(path, start)
    ed.apply([(path, line + '\n', line + '\n' + new + '\n')])


# ---- question 25: the Mybizz-CS client feature list ----
replace_lines(L, [
    ('- £119 a month', '- £119 a month, or £1,190 a year on the annual plan, one flat price.\n'
     '- Enterprise hosting plan, on a dedicated server of the client\'s own, for a business that is large all year: £299 a month, or £2,990 a year.'),
    ('- Month-to-month,', '- Monthly plan: month to month, with no contract. Annual plan: one year, renewed each year. Cancel at any time, effective at the end of the paid month or paid year, with no refund for part of one.'),
    ('- No add-ons:', '- No add-ons: AI, voice, email, accounts and hosting are all included, within fair use.\n'
     '- Fair use limits are part of the client agreement. Among them, each month: 25,000 marketing emails and 50,000 emails in all, £16.80 of AI and natural voice use, and 500 GB of data transfer; and in all, 500 website images and a 2 GiB database.'),
    ('- The client pays only', '- Mybizz adds no markup to payments; the payment gateway charges its own fee.\n'
     '- Outside the Mybizz price, the client pays Meta for WhatsApp messages, its own phone plan for SMS, and Cloudflare for any storage above 10 GB.'),
    ('- The client can leave at any time', '- The client can leave at any time with its data. Images in the website\'s media library are not part of the export.'),
    ('- Demo app (', '- Demo app (`demo-cs.mybizz.live`): a full working business loaded with sample data, reset every night, so visitors can try the day-to-day work freely. Users, the Vault, the domain, the plan, the business profile and the setup wizard can be viewed but not changed.'),
    ('- Demo emails are really sent', '- Emails caused by the visitor\'s own actions are really sent, to the visitor\'s own email address, marked "Demo". Reminders and sequences are not sent. AI and voice run within a daily allowance.'),
    ('  2. Business profile', '  2. Business profile\n  3. Front desk replies: how they are approved, and the promise to use the front desk for one-to-one replies only'),
    ('  3. Brand palette', '  4. Brand palette'),
    ('  4. System currency', '  5. System currency'),
    ('  5. Legal acknowledgement', '  6. Legal acknowledgement'),
    ('  6. Payment gateway', '  7. Payment gateway'),
    ('  7. Connect the client', '  8. Connect the client\'s domain, for the website and for email'),
    ('  8. Import existing contacts', '  9. Import existing contacts from any CSV file, such as one exported from HubSpot, Mailchimp or Acuity, by matching its columns'),
    ('- The client\'s Cloudflare R2 storage', '- During registration the client opens a free Cloudflare account, switches on R2 storage, adds the domain and invites Mybizz, with a video to guide; Mybizz then connects the storage.'),
    ('- Sign-in with email and password', '- Sign-in with email and password plus a second factor: an authenticator app, a security key or the device\'s passkey. An Owner uses a security key or passkey.\n'
     '- Password reset, rate-limited sign-in and account lockout.'),
    ('- A Share button on every published post', '- A Share button on every published post copies an AI-written caption, in the business\'s language, and opens the share window of Facebook, LinkedIn, WhatsApp or Instagram, ready for the client to post.'),
    ('- Meeting types:', '- Meeting types: at the business, at the customer\'s location (with travel time), video call (link sent automatically), phone call.\n'
     '- Each practitioner can connect Google Calendar: busy times there are never offered, bookings are written to it, and video calls carry a Google Meet link.'),
    ('- Payment recording and refunds.', '- Payment recording and refunds.\n'
     '- Card disputes and Direct Debit claims: the client hears at once, sees the deadline and gets an evidence pack ready to send to Stripe, and the books follow the outcome.\n'
     '- Consumer rights: the minimum rules of the United Kingdom, the European Union, the United States and Canada are built in and applied wherever something is sold.'),
    ('- Stripe is the only online gateway', '- Stripe is the only online gateway, with test and live modes.'),
    ('- Unlimited email addresses', '- Email is set up in one of two ways, chosen in setup and changeable later: keep the existing mailbox and forward enquiries to Mybizz, or move the domain\'s email into the Mybizz Team Inbox. The next six points come with the Team Inbox.\n'
     '- Unlimited email addresses on the client\'s own domain: personal (`john@abc.com`) and desk (`help@`, `marketing@`, `accounts@`).'),
    ('- No email account to set up', '- No email bill. With the Team Inbox there is no email account to set up either.\n'
     '- Owners and Managers can change the wording of the automatic emails, such as confirmations, reminders and invoices.'),
    ('- Automatic tasks,', '- Automatic tasks, such as "follow up an enquiry that did not book" or "ask for a review after an appointment".\n'
     '- When a customer goes quiet, a short follow-up is drafted on the same channel, under the same approval rule; follow-ups stop on any reply or opt-out.'),
    ('- An email asks each customer', '- An email asks each customer for a star rating and a comment after an appointment or delivered work.'),
    ('- Customers accept the Terms', '- When customers book, order, buy, pay, sign up or accept a quote, they tick one box, never ticked in advance, to accept the published Terms and confirm they have read the published Privacy Policy. Policies are optional, and the box shows only for published ones.'),
    ('- Customers sign in to see', '- Customers sign in to see My Dashboard, My Bookings, My Packages, My Orders, My Quotes, My Invoices, My Reviews and Account.'),
    ('- Revenue by service and by practitioner', '- Revenue by service and by practitioner, and marketing return per campaign and landing page.'),
    ('- Works from any phone browser', '- Works from any phone or computer browser; on a phone, saved as a home-screen shortcut. No app to install.'),
    ('- Business intelligence by voice', '- Business intelligence by voice: ask about best services, top clients, clients who haven\'t booked in 60 days, retention, the best campaign, the busiest days or popular time slots, or whether the business is on track. Answers are worked out from the client\'s own figures, and no customer name from the client\'s records is sent to the AI.'),
    ('- A new client starts with three months', '- A new client starts with three months of sample data for a business in the client\'s own trade group, so every report, AI assist and voice question shows results from day one.'),
    ('- Built-in accounts:', '- Built-in accounts: invoices, payments, refunds and expenses in one place, with an optional photo of each receipt.'),
    ('- One-click export to Wave', '- One-click export to Wave, Xero or QuickBooks: one button for each, downloading the period\'s books as files to import. Wave needs its Connect add-on for invoices, and a US QuickBooks company with automated sales tax cannot import invoices from a file.'),
    ('- On leaving, the client gets', '- On leaving, the client gets a full export of its data (website media library images are not included) and the decrypted Vault in its own R2 storage.'),
    ('- The Vault:', '- The Vault: an encrypted store for every key the client enters for its own outside accounts. Each view needs an authenticator-app code, and the owner is emailed on every access.'),
    ('- Aligned with the UK GDPR', '- Requests from people about their data are recorded with their deadline, and the person\'s data is gathered into one file.\n'
     '- Aligned with the UK GDPR, the client\'s own privacy law and PCI DSS.'),
    ('- Every feature has a short help video', '- Every feature has a short help video, opened from its tooltip in a pop-up, shown in each user\'s own language.'),
    ('- The client chooses the app', '- English, French, German, Spanish or Italian. The business language covers the website and documents; each user chooses the language of their own screens, emails and help videos. English is available at launch, and the other languages follow one at a time.'),
    ('- Response within 24 hours', '- Response target: within 24 hours, every day.'),
    ('- A problem that stops the business', '- A problem that stops the business is to be acknowledged within 4 business hours (09:00 to 17:00 UK time, every day).'),
    ('- A Plan and billing tab', '- A Plan and billing tab in Settings shows the plan and the next renewal date; on the annual plan it also shows a mock-up of the next annual invoice.'),
    ('- A ready-made referral kit', '- On the annual plan, a ready-made referral kit: social posts for LinkedIn, Facebook, X and WhatsApp, an email banner, and a website badge and pop-up the client can switch on.'),
    ('- WhatsApp on the client', '- WhatsApp on the client\'s own WhatsApp Business account and number, once Meta has verified Mybizz; the client pays Meta directly for messages.'),
])

# ---- question 26: names replaced by labels in three writing helpers ----
S22 = ed.SF + 'f-022/'
after(S22 + 'specification.md', '3. `run_assist(key, inputs, context_ids)`',
      '   For `email_reply`, `invoice_message` and `quote_text`, `run_assist` first replaces the name, email address and telephone number of every contact in `context_ids`, and the name of that contact\'s company (f-017), with labels (`customer_1`, `company_1`) wherever they appear in the prompt, and puts them back in the answer before it is shown.')
replace_lines(S22 + 'specification.md', [
    ('- Restricted people\'s records never reach the AI;', lines_like(S22 + 'specification.md', '- Restricted people\'s records never reach the AI;').rstrip('.')
     + '; the email reply, invoice message and quote text assists send labels in place of the customer\'s name, email address, telephone number and company.')])
replace_lines(S22 + 'scope.md', [
    ('2. AI processes a person', lines_like(S22 + 'scope.md', '2. AI processes a person') +
     ' The email reply, invoice message and quote text assists send labels in place of the customer\'s name and contact details.')])
after(S22 + 'tests.md', '| f-022-AT-45 |',
      '| f-022-AT-46 | A contact "Zoe Quillfeather" of the company "Quillfeather Ltd", with an email address and a telephone number | Run the email reply, invoice message and quote text assists and record what the AI layer sends | No request holds the name, email address, telephone number or company; each text shown holds the name | 2 | SC |')

# ---- question 27: editing email templates ----
S18 = ed.SF + 'f-018/'
after(S18 + 'scope.md', '19. Email is personal data',
      '20. In a client instance the Owner or a Manager changes the wording of the automatic emails in Settings → Email, per email type and language: the subject and the message. The links, amounts, attachments and legal lines are added by the sending feature and cannot be changed or removed. An email not edited uses the default from the phrase files, and an edit can be reset to it. Sign-in emails, campaigns, sequences and saved replies are not edited here.')
ed.apply([(S18 + 'specification.md', '\n## 2. Server functions', '''
### 1.8 Email templates

1. Settings → Email lists the types of `email_templates.template_type`, except `auto_reply`, which is the front desk's acknowledgement and is edited as a saved reply (f-043). For each type and language it shows the subject and message in use.
2. `save_template(template_type, language, subject, message)` stores the row, with `body_text` the message and `body_html` built from it on the server, every character escaped. The message is plain text and may hold the placeholders `{first_name}` and `{business_name}`; any other placeholder is refused.
3. `reset_template(template_type, language)` sets the row's `is_active` false.
4. `get_template(template_type, language)` returns the active row, otherwise the default from the phrase files (f-006). Every feature that sends an email of one of these types takes its subject and message from it and adds its own links, amounts, attachments and legal lines.

## 2. Server functions''')])
after(S18 + 'specification.md', '| `save_address`, `delete_address` | Owner, Manager |',
      '| `get_templates` | Owner, Manager | Language | Each type with the subject and message in use, and whether edited | `not_allowed` |\n'
      '| `save_template`, `reset_template` | Owner, Manager | Type, language, subject, message | The template | `not_allowed`, `unknown_placeholder` |')
after(S18 + 'specification.md', '| `send_email` | Every feature that emails',
      '| `get_template` | Every feature that sends an email of a template type | 1.8 step 4 |')
after(S18 + 'specification.md', '| `email_suppressions` | `send_email` | Events |',
      '| `email_templates` | `get_template`, `get_templates` | `save_template`, `reset_template` |')
after(S18 + 'schema.md', 'The tables this feature owns.',
      '\nThis feature also reads and writes `email_templates`, declared in the authoritative schema.')
after(S18 + 'tests.md', '| f-018-AT-24 |',
      '| f-018-AT-25 | An Owner, a Manager and a Staff member of a client instance | Each edits the booking confirmation in Settings → Email; a booking is made; then reset it and book again | The Owner\'s and Manager\'s wording is sent with the booking details and manage link kept; the Staff member is refused; after reset the default is sent | 20 | BR |\n'
      '| f-018-AT-26 | The template editor | Save a message holding `{password}` and one holding an HTML script tag | The first is refused; the second arrives as plain text and nothing runs | 20 | SC |')

# ---- question 28: the pledge step for the platform products ----
ed.apply([(ed.SF + 'f-003/specification.md',
           '| `approval` | Approval policy and the one-to-one pledge | f-049 | R | | | |',
           '| `approval` | Approval policy and the one-to-one pledge | f-049 | R | R | R | R |')])
P = ed.PL('mb-3-cs')
ed.apply([(P + 'docs-standard-local/product-requirements-document.md',
           'Continue at steps 5 and 6 stays disabled', 'Continue at the legal acknowledgement and payment gateway steps stays disabled'),
          (P + 'docs-local/DESIGN.md', '**Step 5 — Legal Acknowledgement (one switch):**', '**The legal acknowledgement step (one switch):**')])
