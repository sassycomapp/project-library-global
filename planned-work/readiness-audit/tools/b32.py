"""Step 3, sixth group: Mybizz-CS docs-local (readers s and t), 2026-12-24.
Applies every correction and updates the audit records. Nothing is written unless every correction matches.
Run once:  python3 /mnt/c/temp/readiness-audit/b32.py
"""
import os, re, sys, subprocess

ROOT = os.environ.get('ROOT', '')          # set only for testing on copies
D = ROOT + '/mnt/c/dev/'
G = D + 'project-library-global/'
SF = G + 'shared-features/shared-'
BIZ = ROOT + '/mnt/c/data-mybizz-mgt/business/'
CS = D + 'dev-mb-3-cs/mb-3-cs-project-library/'
SUBS = D + 'dev-mb-2-subs/mb-2-subs-project-library/docs-local/'
ECOM = D + 'dev-mb-4-ecom/mb-4-ecom-project-library/docs-local/'
AUD = G + 'planned-work/readiness-audit/'
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'

E = []
def R(p, old, new): E.append((p, old, new))
def after(p, anchor, text): R(p, anchor, anchor + text)
def before(p, anchor, text): R(p, anchor, text + anchor)
def link(slug, name=None):
    return f'[[[default:{slug}]]](C:/dev/project-library-global/{slug}.md)'

# ---------------------------------------------------------------- CS architecture reference
p = CS + 'docs-local/mb-3-cs-architecture-reference.md'
for old, new in [
    ('| Demo reset: as ', '| Demo reset: `demo_reset`, as '),
    ('| Overdue invoices: marks each', '| Overdue invoices: `mark_overdue_invoices` marks each'),
    ('| Exchange rates fetched when published; storefront', '| `fetch_exchange_rates` and `refresh_storefront_prices`: exchange rates fetched when published; storefront'),
    ('| Booking reminders: email at', '| Booking reminders: `send_booking_reminders` emails at'),
    ('| Payment-pending bookings: releases', '| Payment-pending bookings: `release_expired_holds` releases'),
    ('| Long timers: flags', '| Long timers: `flag_long_timers` flags'),
    ('| Package expiry: sends the', '| Package expiry: `expire_packages` sends the'),
    ('| Email sequences and broadcasts: sends each', '| Email sequences and broadcasts: `send_due_campaigns` sends each'),
    ('| Automation: runs each due automation rule and task reminder', '| Automation: `run_automations` and `send_task_reminders` run each due automation rule and task reminder'),
]:
    R(p, old, new)
after(p, '| Disputes: `remind_disputes` | Hourly | f-036 |\n', '| Consumer notices: `send_subscription_notices` | Hourly | f-037 |\n')
R(p, 'each client instance reports its memory use, storage, email volume, heavy-job activity, last team-member sign-in and last booking date to Mgmt through the management endpoints, on a schedule.',
     'each client instance sends its storage, email volume, heavy-job activity, last team-member sign-in and last booking date to Mgmt in the heartbeat, once per local day (f-012); the provisioning runner reports each container\'s memory use.')
R(p, '1. The client registers. Mgmt creates the client record and the client reference number. As part of registration,',
     '1. The client registers, then pays in Paddle\'s checkout (f-013); only after the first payment does Mgmt create the client record and the client reference number. As part of registration,')
R(p, '  sales/          accounts/\n', '  sales/          accounts/       products/       inventory/\n  storefront/     knowledge/      webchat/        queue/\n')
R(p, '  server_support/    server_management/ server_sales/      server_accounts/\n',
     '  server_support/    server_management/ server_sales/      server_accounts/\n  server_selling/    server_knowledge/  server_webchat/    server_channels/\n  server_pipeline/\n')
after(p, '  Orders                           (always)\n',
      '  New order                        (always)\n  Work orders                      (always)\n  Collections                      (always)\n  Products                         (always)\n')
after(p, '  Segments                         (marketing_enabled)\n',
      '  Capture forms                    (Owner / Manager)\n  Knowledge                        (always)\n')
after(p, '  Payments                         (always)\n', '  Disputes                         (Owner / Manager)\n')
R(p, 'Vault                              (Owner only)\n', 'Vault                              (Owner only; the Vault tab of Settings)\n')
after(p, 'My Packages                        (always)\n', 'My Orders                          (always)\n')
after(p, 'My Reviews                         (always)\n', 'Withdraw                           (clients with EU consumers)\n')
R(p, '`/services` and `/services/:slug` (f-031)', '`/services` and `/services/:slug` (f-054), `/shop` and `/shop/{handle}` (f-038)')
R(p, 'cancellations within the allowed window return the session.', 'a cancellation by the customer or the business returns the session, and a no-show keeps it used.')
R(p, 'contact, practitioner, service, optional booking, start, end, calculated duration, hourly rate, calculated total, description, billable flag, invoiced flag.',
     'team member (`user_id`), contact, service, optional booking, start, end, calculated duration, billed duration, hourly rate, calculated total, description, billable flag, and the invoice and invoice line that hold it (an entry is invoiced while its invoice is not cancelled).')
R(p, 'Practitioners log entries', 'Team members log entries')
R(p, 'hours and value per practitioner, per customer, per service.', 'hours and value per team member, per customer, per service.')
R(p, ' and My Packages (f-056: balance and expiry).', ', My Packages (f-056: balance and expiry), My Orders (f-040: orders, delivered work and downloads) and, for clients with EU consumers, Withdraw (f-037).')
R(p, 'Groq (practitioner configurable in Mgmt)', 'Groq (provider configurable in Mgmt)')
NEW = [('019', 'Marketing email: sequences and broadcasts', ' Packages: `crm/`, `server_marketing/`.'),
       ('033', 'Tax by Stripe Tax Basic', ''),
       ('036', 'Stripe disputes', ''),
       ('037', 'Consumer protection rule sets', ''),
       ('038', 'Catalogue of physical and digital products', ' Packages: `products/`, `storefront/`, `server_selling/`.'),
       ('039', 'Stock', ' Packages: `inventory/`, `server_selling/`.'),
       ('040', 'Orders and counter sales', ' Packages: `orders/`, `server_selling/`.'),
       ('041', 'Collection and digital downloads', ' Packages: `orders/`, `server_selling/`.'),
       ('043', 'Knowledge, FAQs and saved replies', ' Packages: `knowledge/`, `server_knowledge/`.'),
       ('044', 'Webchat channel', ' Packages: `webchat/`, `server_webchat/`.'),
       ('045', 'Voice in webchat', ' Packages: `webchat/`, `server_webchat/`.'),
       ('046', 'WhatsApp channel', ' Packages: `server_channels/`.'),
       ('047', 'SMS channel', ' Packages: `server_channels/`.'),
       ('048', 'Enquiry handling: every channel in one place, replies drafted', ' Packages: `inbox/`, `server_pipeline/`.'),
       ('049', 'Approval modes and action queue', ' Packages: `queue/`, `server_pipeline/`.')]
before(p, '\n---\n\n## 13. Technical Stack',
       ''.join(f'\n### f-{n} {name}\n- Designed in {link(f"shared-features/shared-f-{n}/scope")}.{pk}\n' for n, name, pk in NEW))

# ---------------------------------------------------------------- CS concept
p = CS + 'docs-local/mb-3-cs-concept.md'
R(p, '- Practitioners log time worked for a customer', '- Team members log time worked for a customer')
R(p, '- Hours reported per practitioner, per customer and per service', '- Hours reported per team member, per customer and per service')
after(p, '- Manual tasks linked to contacts, with due dates and notes\n', '- Automatic follow-up of a quiet conversation, stopping on reply, opt-out or the set number of attempts\n')
R(p, 'My Bookings, My Packages, My Quotes,', 'My Bookings, My Packages, My Orders, My Quotes,')
R(p, '- Ten assists: bio/profile writer, service description generator, FAQ generator, proposal generator, blog post drafts, email response suggestions, invoice message generator, terms and conditions plain-language explainer, client sentiment summary, booking and availability insights',
     '- Twelve assists: bio/profile writer, service description generator, FAQ generator, quote generator, blog post drafts, email response suggestions, invoice message generator, terms and conditions plain-language explainer, customer sentiment summary, booking insights, availability insights, product description generator')
R(p, "- Client sentiment summary and booking insights work from the client's first day on sample data, and on the client's real data once the sample data is cleared",
     "- Customer sentiment summary, booking insights and availability insights work from the client's first day on sample data, and on the client's own data once it has three months of it; on thinner data they say what is missing")
R(p, 'A client who wants Mybizz to do the setup pays', 'A client who wants Mybizz to take the Owner through the setup on a call pays')
after(p, 'billed by Cloudflare to the client, at about £0.011 per GB a month.\n',
      "- **WhatsApp (f-046):** the client holds its own WhatsApp Business account and pays Meta directly for messages.\n- **SMS (f-047):** texts go from the client's own Android phone and number, on the client's own phone plan.\n")
R(p, "Registration creates the client's reference number and records the client in the Mybizz management app.",
     "After the first payment Mybizz issues the client reference number and records the client in the Mybizz management app.")
R(p, "Mybizz configures the client's instance on their behalf", 'Mybizz takes the Owner through the onboarding wizard on a call; the Owner operates the instance throughout')
R(p, '- A knowledge base, events management', '- A knowledge base built from documents or websites (f-043 holds approved FAQs and saved replies only), events management')

# ---------------------------------------------------------------- CS architecture explainer
p = CS + 'docs-local/mb-3-cs-architecture-explainer.md'
R(p, 'Mgmt records the client and issues the client reference number.', 'The client then pays, and only after the first payment does Mgmt record the client and issue the client reference number.')
R(p, 'once a month a backup is restored on the test client app to prove it works.',
     "once a month a client's latest backup is restored into a temporary scratch copy on that client's own server, which is then removed, to prove it works.")
R(p, 'a short menu of their own bookings, packages, quotes,', 'a short menu of their own bookings, packages, orders, quotes,')
R(p, 'manage their own bookings, packages, quotes,', 'manage their own bookings, packages, orders, quotes,')
R(p, 'a paid done-for-you setup is available (f-003)', 'a paid assisted setup, in which Mybizz takes the Owner through the wizard on a call, is available (f-003)')
R(p, 'If an online payment fails, the slot is held for 30 minutes while the customer is sent a payment link,',
     'While an online payment is awaited, the slot is held for 30 minutes from the booking and the customer is emailed the payment link,')
R(p, 'Practitioners record time worked', 'Team members record time worked')
R(p, 'hours and value by practitioner, customer and service.', 'hours and value by team member, customer and service.')
before(p, '### Help, AI and voice',
"""### Marketing email, tax, disputes, consumer rules and selling

**f-019 Marketing email: sequences and broadcasts.** One-off mailings to chosen groups and automatic series that follow each customer, sent from the client's own domain, so no separate email marketing service is needed.

**f-033 Tax by Stripe Tax Basic.** Stripe Tax, on the client's own Stripe account, works out the tax on every sale from what is sold and where, so the client keeps no tax table.

**f-036 Stripe disputes.** When a customer disputes a payment, the client hears at once, sees the deadline and gets an evidence pack built from what the application already holds.

**f-037 Consumer protection rule sets.** Every sale to a private customer carries at least the consumer rights of the customer's own country, without the client studying consumer law.

**f-038 to f-041 Products and counter sales.** A catalogue of physical and digital products, stock counted per location, orders taken online and at the counter, collection from the client's premises and safe downloads.

### The front desk

**f-043 to f-049.** Every enquiry from email, the website form, webchat (with voice), WhatsApp and SMS arrives in one place, is tied to the right customer and gets a reply drafted from the client's approved knowledge. A person approves replies unless the client chooses otherwise, and one action queue shows what needs the team.

""")

# ---------------------------------------------------------------- CS and common glossary
p = CS + 'docs-local/GLOSSARY.md'
R(p, 'returned when the booking is cancelled inside the cancellation window.', 'returned when the booking is cancelled.')
R(p, "A customer's order of delivered work — a unit service, no slot — which is never deleted: it moves from ordered to in progress to delivered, or is cancelled.",
     'What a customer buys on the selling module (f-040): delivered work, session packages or products; never deleted. Each piece of delivered work on an order has a **work order** (f-055), which moves from ordered to in progress to delivered, or is cancelled.')
R(p, 'Recorded work by a practitioner for a contact', 'Recorded work by a team member for a contact')
R(G + 'specifications-global/GLOSSARY.md', "where Mybizz sets a client's business up for it,", 'where Mybizz takes the Owner through the setup wizard on a call,')

# ---------------------------------------------------------------- CS DESIGN
p = CS + 'docs-local/DESIGN.md'
i = 'Each `invoice_items` row carries `tax_code`, `tax_rate`, `tax_amount` and `line_total`'
R(p, 'Tax is set per client in Settings → Invoicing:\n\n- `business_profile.tax_rate` — a percentage, default 0 (no tax).\n',
     f'Tax is calculated by Stripe Tax and recorded in Stripe Tax once per sale; the instance holds no tax rates (f-032, f-033). {i}; the invoice carries `subtotal_amount`, `tax_amount` and `total_amount`. Set in Settings → Invoicing:\n\n')
R(p, "\nCalculation:\n- `invoice_items.amount` = `quantity` × `unit_price` (per line item)\n- Subtotal = sum of all `invoice_items.amount`\n- Tax = subtotal × the tax rate at the moment the invoice is issued, stored on the invoice as `tax_rate` and `tax_amount`\n- `invoice.total_amount` = subtotal + tax\n\nWhen the tax rate is 0, the invoice shows no tax line. A client registered for VAT in the United Kingdom sets 20% and label VAT.\n",
     "\nCalculation:\n- each line holds `quantity`, `unit_price`, any `discount_amount` and `line_total`\n- `subtotal_amount` = sum of the line totals before tax\n- Tax = Stripe Tax's calculation for the sale, stored as `tax_rate` and `tax_amount` on each line and `tax_amount` on the invoice\n- `invoice.total_amount` = the total charged\n\nWhen `tax_amount` is 0, the invoice shows no tax line. A client registered for VAT in the United Kingdom sets the label VAT; Stripe Tax applies the rate.\n")
R(p, '`services_video_url`, `tax_rate`, `tax_label`', '`services_video_url`, `tax_label`')
R(p, 'Tax (shown only when the tax rate is above 0,', 'Tax (shown only when `tax_amount` is above 0,')
R(p, '**Step 6 — Legal Acknowledgement (two checkboxes):**\n- `cb_legal_ack` (Checkbox) — ',
     '**Step 5 — Legal Acknowledgement (one switch):**\n- Acknowledgement text shown: ')
R(p, ' Sets `business_profile.legal_ack_accepted`.\n- `cb_data_governance_ack` (Checkbox) — ',
     '\n- Data governance statement shown (f-026 specification 1.3), ending: ')
R(p, ' Sets `business_profile.data_governance_ack_accepted`.\n- "Confirm Acknowledgement" button (`btn_confirm_legal`) is enabled only when both checkboxes are ticked.\n',
     '\n- One switch: switching it on calls `acknowledge_legal()`, which sets `legal_ack_accepted` and `data_governance_ack_accepted`, each with its time.\n')
R(p, 'Onboarding state is tracked in `business_profile.onboarding_status`;', "Each step's state is in `onboarding_steps` (`business_profile.onboarding_status` says whether setup is in progress);")
R(p, "a required step's Continue is enabled when its feature's check passes", "a required step's Done calls `complete_step`, which runs its feature's check and shows the message on failure")
R(p, '`email_config.default_from_address_id`', '`email_config.default_from`')
after(p, '- Default sender selector for confirmations, reminders, invoices and receipts.\n',
      '- Email mode (forwarding or domain mailboxes), changed by the Owner only (`set_email_mode`); in forwarding mode the inbound address is shown.\n')
R(p, 'No secret key input on this form. Secret keys are stored exclusively in the Vault',
     'The Owner enters the Stripe restricted key on this form with a fresh second factor (`connect_stripe`, f-032 specification 1.1). The key is saved straight to the Vault, never to `payment_config`, and is never shown again. Secret keys are stored exclusively in the Vault')
R(p, 'Displayed when the `vault` table has zero rows for this client instance.',
     'Displayed, above the list of registered names with their Add actions, when no name has a value yet.')
before(p, '**Vault empty state (no secrets stored):**',
       "**Enrolment and reset:** on first opening, the form enrols the Owner's Vault code (`vault_start_enrolment` shows the QR code, `vault_confirm_enrolment`). A lost code is reset by an emailed link (`vault_request_code_reset`), f-002 specification 1.3 and 1.4.\n\n")
R(p, '- Role filter dropdown (All, Owner, Manager, Admin, Staff, Customer).', '- Role filter dropdown (All, Owner, Manager, Admin, Staff).')
R(p, '- Status indicators (Active, Inactive, Pending).', '- Status indicators (Invited, Active, Deactivated).')
R(p, 'Reactivate (inactive users).\n- RBAC: Owner only.',
     'Reactivate (deactivated users).\n- RBAC: Owner, Manager (a Manager manages Admin and Staff only).')
# invoice tables, booking table, booking flow, quotes, accounts
after(p, '| Sent | No | No | Yes | No | Yes |\n', '| Partially paid | No | No | Yes | No | Yes |\n')
after(p, '| Sent | Yes | No |\n', '| Partially paid | Yes | No |\n')
R(p, '(All, Draft, Sent, Paid, Overdue, Cancelled)', '(All, Draft, Sent, Partially paid, Paid, Overdue, Cancelled)')
R(p, """| Status | Edit | Reschedule | Mark Completed | Mark No-Show | Cancel | View Invoice |
|--------|------|------------|----------------|--------------|--------|-------------|
| Pending | Yes | Yes | No | No | Yes | No |
| Confirmed | No | Yes | Yes | Yes | Yes | Yes |
| Completed | No | No | No | No | No | Yes |
| No-show | No | No | No | No | No | Yes |
| Cancelled | No | No | No | No | No | No |""",
"""| Status | Edit | Confirm | Reschedule | Mark Completed | Mark No-Show | Cancel | View Invoice |
|--------|------|---------|------------|----------------|--------------|--------|-------------|
| Pending | Yes | Yes | Yes | No | No | Yes | No |
| Confirmed | No | No | Yes | Yes | Yes | Yes | Yes |
| Completed | No | No | No | No | No | No | Yes |
| No-show | No | No | No | No | No | No | Yes |
| Cancelled | No | No | No | No | No | No | No |""")
R(p, '**Round-trip 1: `get_booking_context(service_id)`**', '**Round-trip 1: load the service, its practitioners and its intake form**')
R(p, '**Round-trip 2: `get_available_slots(practitioner_id, date_range)`**', '**Round-trip 2: `get_free_times(service, practitioner_or_any, date_from, date_to, places)`**')
R(p, '**Round-trip 3: `confirm_booking(booking_data)`**', '**Round-trip 3: `create_booking(...)`**')
R(p, '| 6. Payment | Order summary card (', "| 6. Details and payment | Customer details (name, email, phone; pre-filled when signed in) and notes; the f-026 acceptance box, with the confirm button disabled until it is ticked; order summary card (")
R(p, 'expired On Surface Variant.', 'expired On Surface Variant, superseded On Surface Variant.')
R(p, 'tabs Profit and Loss, Outstanding, Tax, Statements, Export;', 'tabs Profit and Loss, Outstanding, Tax, Statements, Awaiting conversion, Export, and Audit trail (Owner only);')
R(p, 'Download for QuickBooks, Download CSV.', 'Download for QuickBooks, Download ledger CSV.')
R(p, 'The empty state pattern has three elements: a warm message, a primary action button, and a brief explanation of what will appear here. Every empty state is exactly four components:',
     'Every empty state carries a warm message, a brief explanation of what will appear here and a primary action button. It is exactly four components:')
R(p, 'They are created automatically or manually. | (no action — explain that segments are auto-created) |', 'They are created automatically or manually. | "+ New Segment" |')
R(p, '(no action — explain that activity appears automatically)', '"Open Bookings"')
R(p, '(no action — explain that data appears as the business operates)', '"Open Bookings"')
R(p, '(no action — explain how orders arrive)', '"View Services"')
R(p, '(no action — explain how reviews arrive)', '"Open Bookings"')
R(p, "Navigation is `open_form('package.FormName')`:", "Navigation is `open_form(FormClass())`, with the form's class imported:")
R(p, '- App bar shows notifications icon and user menu icon (both icon-only buttons).',
     '- App bar shows the three always-available controls of UI Standards section 12 (Tooltips on/off, Help videos, Dashboard) and the notifications and user menu icons.')

# ---------------------------------------------------------------- CS user flows
p = CS + 'docs-local/user-flows.md'
R(p, '| UF-12 | Managing an order | f-055 | Owner, Admin, Staff | Sales & Operations → Orders |',
     '| UF-12 | Managing an order | f-055 | Owner, Manager, Admin, Staff | Sales & Operations → Work orders |')
R(p, '| UF-23 | Email campaign setup | f-018 |', '| UF-23 | Email campaign setup | f-019 |')
R(p, '| UF-24 | Email broadcast | f-018 |', '| UF-24 | Email broadcast | f-019 |')
R(p, '| UF-28 | Clause Builder | f-026 | Owner |', '| UF-28 | Clause Builder | f-026 | Owner, Manager |')
R(p, 'role (Manager, Admin or Staff)', 'role (Owner, Manager, Admin or Staff; a Manager invites Admin and Staff only)')
R(p, "chooses the invitee's personal email address on the client's domain and the desks the invitee belongs to (UF-39).", "then adds the invitee's personal address and desks in Settings → Email (UF-39).")
R(p, "3. Pays by the service's payment option (in full, deposit, or invoice with payment terms).", '3. Pays in full: delivered work takes no deposit and no invoice terms.')
R(p, '4. Any balance due is invoiced (UF-14).', '4. No balance is left to invoice: the work is paid in full at ordering.')
R(p, 'returns a package session where the window allows.', 'returns a package session.')
R(p, 'the invoice is generated (or the deposit balance invoiced)', 'a pay-on-the-day booking or a deposit balance is invoiced')
R(p, "enrols the contact in the form's sequence when the visitor ticked marketing consent", "enrols the contact in the form's sequence when the visitor ticked marketing consent; its emails are sent only once the visitor confirms from the confirmation email")
R(p, 'as in onboarding step 9.', "as in onboarding's `contact_import` step.")
R(p, 'Customers & Marketing → Campaigns → New Broadcast', 'Customers & Marketing → Broadcasts → New Broadcast')
R(p, 'a nightly background task at 02:00 calculates the metrics and generates alerts.', "the figures are refreshed hourly; alerts are generated at 02:00 in the business's time zone.")
R(p, 'After an appointment is completed, the customer receives', 'After an appointment is completed, or 3 days after work is delivered, the customer receives')
R(p, "Assists 9 (client sentiment summary) and 10 (booking and availability insights) give results on the sample data from the first day, and on the client's own data once the sample data is cleared (UF-43)",
     "The customer sentiment summary and the booking and availability insights give results on the sample data from the first day, and on the client's own data once it has three months of it (UF-43)")
R(p, 'Download for Wave, Download for Xero or Download for QuickBooks', 'Download for Wave, Download for Xero, Download for QuickBooks or Download ledger CSV')
R(p, '3. Every client instance runs the new release immediately through its dependency.',
     "3. Mgmt's Release action moves every client container to the new release image, in stages: the test client instance, then 10% of clients, then all (spec-client-instance-hosting section 6).")
R(p, '4. If the release changes the schema, Mybizz applies the schema change to each client instance and records it in `schema-migration-log.md`.',
     "4. The release's new tables and columns are added to each client's database as its container starts; the change is recorded in `schema-migration-log.md`.")
R(p, '2. A personal address is created for each team member on invitation (UF-03); its member is that team member.',
     '2. The Owner or a Manager adds a personal address for a team member here; its member is that team member.')

R(CS + 'docs-local/schema-migration-log.md', 'The migration is applied to App 1 only.',
  'This section is history and is not run: the 2026-11-17 row supersedes it, and the schema is applied from `authoritative-schema.md`. The migration was applied to App 1 only.')

# ---------------------------------------------------------------- CS standard documents (same navigation mistake)
p = CS + 'docs-standard-local/scaffold-spec.md'
R(p, "Opening a page is `open_form('package.FormName')`;", "Opening a page is `open_form(FormClass())`, with the form's class imported;")
R(p, "`open_form('dashboard.DashboardForm')`", '`open_form(DashboardForm())`')
R(p, "`open_form('portal.MyDashboardForm')`", '`open_form(MyDashboardForm())`')
R(CS + 'docs-standard-local/globals-contract.md', "open_form('crm.ContactListForm')", 'open_form(ContactListForm())')

# ---------------------------------------------------------------- shared library
R(G + 'adr-global/adr-payment-security-boundary-vault.md', 'Secret keys are entered only in the Vault.',
  'Secret keys are kept only in the Vault. The Stripe restricted key is typed on Settings → Payment Gateway with a fresh second factor and saved straight to the Vault (`stripe-reference` 3.1).')
R(G + 'adr-global/adr-payment-security-boundary-vault.md', 'its secret key is entered in the Vault.', 'its secret key is kept in the Vault.')
R(SF + 'f-003/specification.md', "for example f-032's key entry in the Vault", "for example f-032's entry of the restricted key")
R(SF + 'f-027/specification.md', 'the referral badge when `referral_badge_on` is true (f-013).',
  'the referral badge when `referral_badge_on` is true (f-013), and the line "Report abuse: abuse@mybizz.live", which the client cannot remove (`adr-fair-use-limits`).')

# ---------------------------------------------------------------- Mybizz-Subs (same gaps)
p = SUBS + 'mb-2-subs-architecture-reference.md'
R(p, '  accounts/       selling/        shipping/\n', '  accounts/       products/       inventory/      storefront/\n  orders/         shipping/       knowledge/      webchat/\n  queue/\n')
after(p, '  server_shipping/   server_plans/      server_memberships/ server_access/\n', '  server_knowledge/  server_webchat/    server_channels/   server_pipeline/\n')
R(p, '- `selling/` and `server_selling/` hold the selling module (f-038 to f-041);', '- `products/`, `inventory/`, `orders/`, `storefront/` and `server_selling/` hold the selling module (f-038 to f-041);')
after(p, '  Orders                           (always)\n', '  New order                        (always)\n  Collections                      (always)\n')
after(p, '  Segments                         (marketing_enabled)\n', '  Capture forms                    (Owner / Manager)\n  Knowledge                        (always)\n')
after(p, '  Payments                         (always)\n', '  Disputes                         (Owner / Manager)\n')
R(p, 'Vault                              (Owner only)\n', 'Vault                              (Owner only; the Vault tab of Settings)\n')
after(p, 'My Reviews                         (always)\n', 'Withdraw                           (clients with EU consumers)\n')
after(p, '| f-042 | Shipping by Easyship | As designed, for box orders and posted product orders (section 12.7). |\n',
      "| f-043 to f-049 | Front desk: knowledge, webchat with voice, WhatsApp, SMS, enquiry handling, approval modes and the action queue | As designed, with AI on Mybizz's keys (f-022.1). |\n")
R(SUBS + 'mb-2-subs-architecture-explainer.md', 'booking, the selling module and shipping) is designed once', 'booking, the selling module, shipping and the front desk) is designed once')

# ---------------------------------------------------------------- Mybizz-Ecom (same gaps)
p = ECOM + 'mb-4-ecom-architecture-reference.md'
after(p, '| Disputes: `remind_disputes` | Hourly | f-036 |\n', '| Consumer notices: `send_subscription_notices` | Hourly | f-037 |\n')
p = ECOM + 'mb-4-ecom-feature-list.md'
R(p, 'accounts, AI and voice, customer portal,', 'accounts, AI and voice, the front desk, customer portal,')
before(p, '| Dashboard and reports (f-005) |', '| Front desk (f-043 to f-049) | Every enquiry from email, the website form, webchat with voice, WhatsApp and SMS in one place, with a reply drafted from approved knowledge and approved by the team before sending unless the client chooses otherwise |\n')

# ---------------------------------------------------------------- client feature lists
DESK = """## 31. Front desk (f-043 to f-049)

- One place for every enquiry, from email, the website form, website chat, WhatsApp and SMS, each with a drafted reply on the channel it came in on, in the customer's language (English, French, German, Spanish or Italian; English for any other language).
- Nothing goes out without the team's approval until the Owner or a Manager chooses otherwise; only texts the client has approved are ever sent automatically.
- An action queue of the things that need the team that day.
- A chat bubble on the client's website that answers from the client's approved knowledge at any hour.
- Customers can speak to the website chat and hear the answer.
- WhatsApp on the client's own WhatsApp Business account and number; the client pays Meta directly for messages.
- SMS from the client's own Android phone and number, through the SMSGate app; the client pays only its phone plan.
- Approved FAQs and saved replies; a new answer can be saved for next time with one click.
"""
OLD_SETUP = "- Assisted setup, where Mybizz configures everything, costs one month's subscription, once."
NEW_SETUP = "- Assisted setup, where Mybizz takes the Owner through the setup wizard on a call, costs one month's subscription, once."
p = BIZ + 'mybizz-cs/mb-3-cs-feature-list.md'
R(p, OLD_SETUP, NEW_SETUP)
R(p, '- Time tracking per practitioner, customer and service.', '- Time tracking per team member, customer and service.')
R(p, '- Ten assists:\n', '- Twelve assists:\n')
R(p, '  - proposals\n', '  - quotes\n')
R(p, '  - client sentiment summary\n  - booking and availability insights\n',
     '  - customer sentiment summary\n  - booking insights\n  - availability insights\n  - product descriptions\n')
R(p, "- Client sentiment and booking insights work from the first day on sample data, and on the client's own data once the sample data is cleared.",
     "- Customer sentiment, booking insights and availability insights work from the first day on sample data, and on the client's own data once it has three months of it.")
E.append((p, None, '\n' + DESK))           # appended at the end
p = BIZ + 'mybizz-subs/mb-2-subs-feature-list.md'
R(p, OLD_SETUP, NEW_SETUP)
R(p, '## 31. Not included', DESK + '\n## 32. Not included')

# ---------------------------------------------------------------- audit records
p = AUD + 'audit-state.md'
R(p, "`tools/b29.py` to `b31.py`). Waiting for David's `commit-all.sh`.",
     "`tools/b29.py` to `b31.py`). Committed 2026-12-24.\n- Step 3, sixth group (Mybizz-CS `docs-local`): done 2026-12-24 (`findings/s`, `t`; `tools/b32.py`). Waiting for David's `commit-all.sh`. Removal requests R13 to R16 are open.")
R(p, 'Step 3, next group: Mybizz-CS `docs-local`. Then, one group per session: Mybizz-CS standard documents and guides; `security-global` and `test-suite` (added by David 2026-12-24).',
     'Step 3, next group: Mybizz-CS standard documents and guides. Then `security-global` and `test-suite` (added by David 2026-12-24).\n\nStart every audit session in the `Projects-Global` workspace. The other project workspaces refuse edits to these folders.')
R(p, '## Removal requests\n\nNone open.\n', """## Removal requests

Open, asked 2026-12-24 (all in Mybizz-CS `docs-local`):

- R13: `DESIGN.md` homepage layouts describe a "trust strip" that no feature has, and four section orders that differ from f-058. Recommend: remove the trust strip and use f-058's orders.
- R14: `DESIGN.md` "Content Panel Pattern" (swapped content panel), the design already removed from the form record (R10). Recommend: remove, and say each public page is a routed form.
- R15: `DESIGN.md` notes "(Flagged for David's approval with this document.)" and "**Wireframe:** To be created." Recommend: remove both.
- R16: `user-flows.md` promises that a failed email, storage or payment action is "queued and retried in the background". No feature does this. Recommend: say the action is refused or recorded as failed, with a clear message.
""")
p = AUD + 'remediation-log.md'
before(p, '\nOn 2026-12-24 `fcheck.py` and `parts.py` were rerun',
"""| 72 | Reader s, Mybizz-CS architecture, concept and glossary documents: 15 features with no architecture entry; screens with no menu item; assisted setup promised as Mybizz configuring the instance; WhatsApp and SMS costs not listed; assists, time entries, package returns, usage reporting, restore drill and order of payment disagreeing with the features | Corrected against the register and feature folders (`tools/b32.py`) | Mybizz-CS `docs-local`; common `GLOSSARY.md` | `fcheck.py` and `mb-doc-check.py` run by the script |
| 73 | Reader t, Mybizz-CS design, user flows and migration log: typed-in tax rate, two-box legal step, no Stripe key field, wrong booking functions, roles, statuses, releases through a dependency | Corrected against the features; the footer abuse line added to f-027, as `adr-fair-use-limits` already requires; the Stripe key record and f-003 wording made to match | `DESIGN.md`, `user-flows.md`, `schema-migration-log.md`, `scaffold-spec.md`, `globals-contract.md`, one record, f-003, f-027 | As row 72 |
| 74 | The front desk (f-043 to f-049, decision 17) was missing from the Mybizz-CS and Mybizz-Subs client feature lists, the Mybizz-Ecom feature list and the Subs architecture documents; the Subs menu and packages had the same gaps as CS; Ecom had no consumer notice task | Added; Subs selling forms use the package names of the UI standards | Three client feature lists, Subs and Ecom documents | As row 72 |
""")

# ---------------------------------------------------------------- check everything, then write
log = AUD + 'remediation-log.md'
if '| 72 |' in open(log, encoding='utf-8').read():
    sys.exit('Already applied. Nothing changed.')
text, bad = {}, []
for p, old, new in E:
    if p not in text:
        text[p] = open(p, encoding='utf-8', newline='').read()
    if old is None:
        text[p] = text[p].rstrip('\n') + '\n' + new
        continue
    c = text[p].count(old)
    if c != 1:
        bad.append((p.split('/mnt/c/')[1], c, old[:90]))
        continue
    text[p] = text[p].replace(old, new)
if bad:
    for b in bad:
        print('NOT MATCHED', b)
    sys.exit(f'{len(bad)} of {len(E)} corrections did not match. Nothing changed. Paste this to Claude.')

for p, s in text.items():
    s = re.sub(r'^updated: "[\d-]+"', 'updated: "2026-12-24"', s, count=1, flags=re.M)
    open(p, 'w', encoding='utf-8', newline='').write(s)
for src, name in (('s-cs-docs-a.md', 's-cs-docs-a.md'), ('t-cs-docs-b.md', 't-cs-docs-b.md')):
    body = open(SRC + src, encoding='utf-8').read()
    head = f'---\ntitle: "{name[:-3]}"\nupdated: "2026-12-24"\n---\n\n'
    open(AUD + 'findings/' + name, 'w', encoding='utf-8', newline='').write(head + body)
open(AUD + 'tools/b32.py', 'w', encoding='utf-8', newline='').write(open(__file__, encoding='utf-8').read())
print(f'APPLIED: {len(E)} corrections in {len(text)} files. Records updated.')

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
