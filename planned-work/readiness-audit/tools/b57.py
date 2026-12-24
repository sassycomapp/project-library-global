"""David's yes to question 30: the Mybizz-Subs and Mybizz-FDA client lists state what the designs give."""
import ed

exec(open('b54.py').read().split("import ed\n", 1)[1].split('# ---- question 25')[0])

S = B + 'mybizz-subs/mb-2-subs-feature-list.md'
replace_lines(S, [
    ('- Month-to-month,', '- Monthly plan: month to month, with no contract. Annual plan: one year, renewed each year. Cancel at any time, effective at the end of the paid month or paid year, with no refund for part of one.'),
    ('- No add-ons:', '- No add-ons: memberships, AI, voice, email, accounts and hosting are all included, within fair use.\n'
     '- Fair use limits are part of the client agreement. Among them, each month: 25,000 marketing emails and 50,000 emails in all, £16.80 of AI and natural voice use, and 500 GB of data transfer; and in all, 500 website images and a 2 GiB database.'),
    ('- No Mybizz transaction fee', '- No Mybizz transaction fee: Stripe charges its own fees on each payment.\n'
     '- Outside the Mybizz price, the client pays Meta for WhatsApp messages, its own phone plan for SMS, couriers for labels bought through Easyship, and Cloudflare for any storage above 10 GB.'),
    ('- The client can leave at any time', '- The client can leave at any time with its data. Images in the website\'s media library are not part of the export.'),
    ('- The demo app resets', '- The demo app resets every night, so visitors can try the day-to-day work freely. Users, the Vault, the domain, the plan, the business profile and the setup wizard can be viewed but not changed.'),
    ('- Demo emails are really sent', '- Emails caused by the visitor\'s own actions are really sent, to the visitor\'s own email address, marked "Demo". Reminders and sequences are not sent. AI and voice run within a daily allowance.'),
    ('  9. Import existing contacts', '  9. Import existing contacts and members from any CSV file, by matching its columns'),
    ('- The client\'s Cloudflare R2 storage', '- During registration the client opens a free Cloudflare account, switches on R2 storage, adds the domain and invites Mybizz, with a video to guide; Mybizz then connects the storage.'),
    ('- A Share button', '- A Share button on every public post copies an AI-written caption and opens the share window of Facebook, LinkedIn, WhatsApp or Instagram, ready for the client to post; readers share posts too.'),
    ('- Consumer protection rules', '- Consumer rights: the minimum rules of the United Kingdom, the European Union, the United States and Canada are built in and applied wherever something is sold.'),
    ('- Unlimited email addresses', '- Email is set up in one of two ways, chosen in setup and changeable later: keep the existing mailbox and forward enquiries to Mybizz, or move the domain\'s email into the Mybizz Team Inbox. The next two points come with the Team Inbox.\n'
     '- Unlimited email addresses on the client\'s own domain: personal and desk addresses.'),
    ('- No email account to set up', '- No email bill. With the Team Inbox there is no email account to set up either.'),
    ('- Automatic tasks,', '- Automatic tasks, such as "call a member whose payment failed" or "welcome a new member".\n'
     '- When a customer goes quiet, a short follow-up is drafted on the same channel, under the same approval rule; follow-ups stop on any reply or opt-out.'),
    ('- Members accept the Terms', '- At joining, booking, buying, paying and signing up, members tick one box, never ticked in advance, to accept the published Terms and confirm they have read the published Privacy Policy. Policies are optional, and the box shows only for published ones.'),
    ('- Members sign in to see', '- Members sign in to see My Dashboard, My Membership, Membership Card, My Bookings, My Content, My Orders, My Quotes, My Invoices, My Reviews and Account.'),
    ('- Works from any phone browser', '- Works from any phone or computer browser; on a phone, saved as a home-screen shortcut. No app to install.'),
    ('- A new client starts with three months', '- A new client starts with three months of sample data for a membership business in the client\'s own trade group, so every report, AI assist and voice question shows results from day one.'),
    ('- Built-in accounts:', '- Built-in accounts: membership charges, invoices, payments, refunds and expenses in one place, with an optional photo of each receipt.'),
    ('- One-click export to Wave', '- One-click export to Wave, Xero or QuickBooks: one button for each, downloading the period\'s books as files to import. Wave needs its Connect add-on for invoices, and a US QuickBooks company with automated sales tax cannot import invoices from a file.'),
    ('- On leaving, the client gets', '- On leaving, the client gets a full export of its data (website media library images are not included) and the decrypted Vault in its own R2 storage.'),
    ('- The Vault:', '- The Vault: an encrypted store for every key the client enters for its own outside accounts. Each view needs an authenticator-app code, and the Owner is emailed on every access.'),
    ('- Aligned with the UK GDPR', '- Requests from people about their data are recorded with their deadline, and the person\'s data is gathered into one file.\n'
     '- Aligned with the UK GDPR, the client\'s own privacy law and PCI DSS.'),
    ('- The client chooses the app', '- English, French, German, Spanish or Italian. The business language covers the website and documents; each user chooses the language of their own screens, emails and help videos. English is available at launch, and the other languages follow one at a time.'),
    ('- A Help button', '- A Help button in every screen sends a ticket or feedback straight to Mybizz. Response target: within 24 hours, every day; a problem that stops the business is to be acknowledged within 4 business hours (09:00 to 17:00 UK time, every day).'),
    ('- A Plan and billing tab', '- A Plan and billing tab in Settings shows the plan and the next renewal date; on the annual plan it also shows a mock-up of the next annual invoice.'),
    ('- A ready-made referral kit', '- On the annual plan, a ready-made referral kit: social posts, an email banner, and a website badge and pop-up the client can switch on.'),
    ('- WhatsApp on the client', '- WhatsApp on the client\'s own WhatsApp Business account and number, once Meta has verified Mybizz; the client pays Meta directly for messages.'),
])

F = B + 'mybizz-fda/mb-1-fda-feature-list.md'
replace_lines(F, [('- **f-046 WhatsApp:**', '- **f-046 WhatsApp:** your WhatsApp Business number, on Meta\'s official service, once Meta has verified Mybizz.')])
