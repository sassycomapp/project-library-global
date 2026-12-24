"""Step 3, global decision records and policies (findings n and o). Run once from tools/."""
import re, ed
G = ed.G
A = G + 'adr-global/'
P = G + 'policy-global/'
S = G + 'specifications-global/'
CS = ed.PL('mb-3-cs')
MG = ed.PL('mb-5-mgmt')

def L(path):  # link in the standard form
    return f'[[[default:{path}]]](C:/dev/project-library-global/{path}.md)'

E = []
def e(p, o, n):
    E.append((p, o, n))

# email record against f-003 and decision 16
p = A + 'adr-amazon-ses-email-and-crm.md'
e(p, "| Received email | MX record on the client's domain → SES → ", "| Received email | Domain mailboxes: the MX record on the client's domain points to SES. Forwarding: the client's own mailbox forwards to the instance's inbound address (f-018). Then SES → ")
e(p, "| MX | `inbound-smtp.eu-west-1.amazonaws.com` |", "| MX (domain mailboxes only, after the Owner confirms; never in forwarding mode) | `inbound-smtp.eu-west-1.amazonaws.com` |")
e(p, "| SPF | `v=spf1", "| SPF (on `mail.{domain}` only, never the root domain) | `v=spf1")
e(p, "| DMARC | `v=DMARC1", "| DMARC (only where the domain has no DMARC record) | `v=DMARC1")
e(p, "(Webhook Architecture)", f"({L('specifications-global/spec-api-specification')} section 2.3)")

# navigation: Anvil passes keyword arguments only
e(A + 'adr-navigation-lambda-link-open-form.md', "lambda e, f=form_class, a=attr_name: self._nav_click(f, a)", "lambda f=form_class, a=attr_name, **event_args: self._nav_click(f, a)")
e(S + 'spec-ui-standards.md', "`lambda e, f=form_class: self._nav_click(f)`", "`lambda f=form_class, **event_args: self._nav_click(f)`")
p = S + 'spec-anvil-spec-table.md'
e(p, "`lambda e, fn=form_name, a=attr_name: self._nav_click(fn, a)` |", "`lambda fn=form_name, a=attr_name, **event_args: self._nav_click(fn, a)` |")
e(p, "                lambda e, fn=form_name, a=attr_name: self._nav_click(fn, a),", "                lambda fn=form_name, a=attr_name, **event_args: self._nav_click(fn, a),")
e(p, "| Sidebar nav | Plain `Link` + lambda capture |", "| Sidebar nav | `NavigationLink` + lambda capture |")
e(CS + 'docs-standard-local/scaffold-spec.md', "`lambda e, fn=form_name: self._nav_click(fn)`", "`lambda fn=form_name, **event_args: self._nav_click(fn)`")

# Stripe events, money columns
p = A + 'adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md'
s = open(p, encoding='utf-8').read()
old = re.search(r'Canonical handled events: .*?`payout\.failed`\.', s).group(0)
e(p, old, f"Canonical handled events: those of {L('docs-platform/stripe-config')} section 4.1.")
e(p, "exact whole minor-unit integers (`BIGINT`)", "exact whole minor-unit integers (in Anvil `number` columns)")

# form architecture: names, navigation call, section number
p = A + 'adr-form-architecture-and-state.md'
e(p, "(service → provider → date/time", "(service → practitioner → date/time")
e(p, "Load provider availability", "Load practitioner availability")
e(p, '"get provider details"', '"get practitioner details"')
e(p, "open_form('content_panel', 'contact_detail')", "open_form(ContactDetailForm())  # the imported form class")
e(p, "| Section 5: Three-Tier Module Pattern; Section 6: Navigation Architecture |", "| Section 3: Three-Tier Module Pattern |")
p = G + 'docs-standard-global/docstd-globals-contract.md'
e(p, "open_form('content_panel', 'contact_list')", "open_form(ContactListForm())  # the imported form class")

# data access patterns
p = A + 'adr-data-access-patterns.md'
e(p, "`.search()`, `.get()`, `.get_by_id()`, and `.limit_to()` methods.", "`.search()`, `.get()` and `.get_by_id()` methods, with `tables.order_by()` for sorting and slicing for a bounded result.")
e(p, "or `.limit_to()` to bound the result set.", "or a slice to bound the result set.")
e(p, "frequently accessed related data is denormalized into the primary table. For example, `bookings` stores `contact_name` alongside `contact_id` to avoid a second lookup.", "a server function follows the row links (for example `booking['contact_id']`). Related data is copied into another table only where the owning feature's `schema.md` defines the column.")
s = open(p, encoding='utf-8').read()
i = s.index('# Server module\ndef get_bookings_for_date'); j = s.index('```', i)
e(p, s[i:j], """# Server module
def get_bookings_for_date(day_start, day_end):
    return app_tables.bookings.search(
        tables.order_by('start_datetime'),
        start_datetime=q.between(day_start, day_end, max_inclusive=False)
    )
""")
e(p, "**Pattern 3: Denormalized read**", "**Pattern 3: Read through row links**")
i = s.index('# Server module — bookings table has contact_name stored directly'); j = s.index('```', i)
e(p, s[i:j], """# Server module
def get_booking_list():
    bookings = app_tables.bookings.search(tables.order_by('start_datetime', ascending=False))
    return [
        {
            'id': b.get_id(),
            'contact_name': f"{b['contact_id']['first_name']} {b['contact_id']['last_name']}",
            'service': b['service_id']['name'],
            'date': b['start_datetime'],
            'amount': b['total_price'],
            'status': b['status']
        }
        for b in bookings
    ]
""")
i = s.index('# Background task — runs daily'); j = s.index('```', i)
e(p, s[i:j], """# f-031's summary function, registered with f-005:
# register_summary("f-031", summarise_booking_day, "daily_summary").
# f-005's one hourly task calls it for today and yesterday by the business's time zone.
def summarise_booking_day(day):
    start, end = day_bounds(day)  # the day in the business's time zone
    made = app_tables.bookings.search(created_at=q.between(start, end, max_inclusive=False))
    on_day = app_tables.bookings.search(start_datetime=q.between(start, end, max_inclusive=False))
    return {
        'booking_count': len(made),
        'meetings_attended': sum(1 for b in on_day if b['status'] == 'completed'),
        'meetings_no_show': sum(1 for b in on_day if b['status'] == 'no_show')
    }

# f-005 writes the returned columns
@tables.in_transaction
def write_daily_summary(day, figures):
    now = datetime.now(timezone.utc)
    row = app_tables.daily_summary.get(date=day)
    if row:
        row.update(updated_at=now, **figures)
    else:
        app_tables.daily_summary.add_row(date=day, created_at=now, updated_at=now, **figures)
""")
i = s.index('# Server module\ndef get_contacts_page'); j = s.index('```', i)
e(p, s[i:j], """# Server module
def get_contacts_page(start=0, page_size=50):
    rows = app_tables.contacts.search(tables.order_by('last_name'))
    return rows[start:start + page_size]
""")
e(CS + 'docs-local/mb-3-cs-architecture-reference.md', "without `.search()` or `.limit_to()`", "without `.search()` or a slice")

# never multi-tenant: scope and example code
p = A + 'adr-dependency-based-not-multi-tenant.md'
e(p, "**No Mybizz application is multi-tenant. Every one is a dependency-based SaaS platform.**", "**No Mybizz application is multi-tenant. Every one is a dependency-based SaaS platform.** This record governs the client applications. `mb-5-mgmt` keeps Mybizz's client registry, so its tables link to `clients`.")
s = open(p, encoding='utf-8').read()
for o, n in [
    ("`app_tables.invoices` refers to **that specific client instance's own `invoices` table**", "`app_tables.invoice` refers to **that specific client instance's own `invoice` table**"),
    ("return app_tables.invoices.search(client_id=client_id)", "return app_tables.invoice.search(client_id=client_id)"),
    ("def get_invoices():\n    return app_tables.invoices.search()", "def get_invoices():\n    return app_tables.invoice.search()"),
    ("tables.order_by('start_time', ascending=True)", "tables.order_by('start_datetime', ascending=True)"),
    ("def get_active_contacts():\n    return app_tables.contacts.search(is_active=True)", "def get_active_services():\n    return app_tables.services.search(is_active=True)"),
    ("return app_tables.invoices.add_row(**data)", "return app_tables.invoice.add_row(**data)"),
    ("def get_invoices_for_current_user():", "def get_bookings_for_current_user():"),
    ("        return app_tables.invoices.search()\n    elif user['role'] == 'Staff':\n        return app_tables.invoices.search(assigned_to=user)", "        return app_tables.bookings.search()\n    elif user['role'] == 'Staff':\n        return app_tables.bookings.search(practitioner_id=user)"),
]:
    e(p, o, n)

# common part and trade part, against the register and decision 17
p = A + 'adr-common-and-trade-modules.md'
e(p, "sign-in and roles, settings, the dashboard, customers, invoicing, accounts reports, the customer portal, email, help and the management connection. The rest belongs to one kind of client only.", "sign-in and roles, settings, the dashboard, customers, email, help and the management connection. Invoicing, accounts reports and the customer portal are the same in the platform applications (Mybizz-Subs, Mybizz-CS, Mybizz-Ecom). The front desk features (f-043 to f-049) are in every application. The rest belongs to one kind of client only.")

p = A + 'adr-observability-architecture.md'
e(p, "- Subscription and billing status\n", "- Subscription and billing status, from Paddle\n")
e(p, "- Database size, and AI and voice spend for the month, from each heartbeat", "- Database size from each heartbeat; AI and voice spend for the month, counted by Mybizz's AI and voice gateway")

p = A + 'adr-anvil-platform-constraints.md'
e(p, "shared-f-002/specification.md) section 4.", "shared-f-002/specification.md) section 1.4.")
e(p, "The Vault holds every secret except `encryption_key`", "The Vault holds the client's keys; platform credentials are held in the instance's settings file")
e(S + 'spec-anvil-platform-standards.md', "never in `constants.py`. Anvil Secrets holds exactly one item, `encryption_key`.", "never in `constants.py`. The Vault holds the client's keys; the encryption key and the platform credentials are held in the instance's settings file (that specification, section 1.1) and read only by the vault service.")
e(G + 'test-suite/ts-conformance-checks.md', "Anvil Secrets holds only `encryption_key`, read in one module; every other secret is in the Vault", "Anvil Secrets holds only the encryption key and the platform credentials, read in one module; the client's keys are in the Vault")
e(CS + 'policy-local/pol-development.md', "Anvil Secrets holds only `encryption_key`", "Anvil Secrets holds only the instance's encryption key and platform credentials")

# Stripe and tax onboarding does not apply to Mybizz-FDA
PA = "Mybizz-Subs, Mybizz-CS and Mybizz-Ecom"
p = A + 'adr-onboarding-finality.md'
s = open(p, encoding='utf-8').read()
old = re.search(r'A `Client` exits onboarding strictly upon .*?active Stripe Tax\)\.', s).group(0)
e(p, old, f"A `Client` exits onboarding when the `Owner` has completed every step that shared-f-003 marks required for the application. In {PA} these include `tax_country`, `system_currency`, `rate_source`, `rate_timing`, a connected Stripe account with `settlement_currency == system_currency` and active Stripe Tax. Mybizz-FDA takes no payments and has none of these.")
e(p, "are mandatory and non-substitutable across all `App4` instances.", f"are mandatory and non-substitutable across all `App4` instances of {PA}.")
e(A + 'adr-onboarding-vs-settings-boundary.md', "inside every `App4` Client Instance.", f"inside every `App4` Client Instance of {PA}.")
p = A + 'adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md'
e(p, "the sole online payment gateway across all `App4` instances;", f"the sole online payment gateway across all `App4` instances of {PA};")
e(p, "Every `Client` must connect its own Stripe account", f"Every `Client` of {PA} must connect its own Stripe account")

# Mybizz-Subs takes payments too
p = A + 'adr-shared-selling-module.md'
e(p, "the same in Mybizz-CS and Mybizz-Ecom:**", "the same in Mybizz-Subs, Mybizz-CS and Mybizz-Ecom:**")
e(p, "**Online:** Stripe Checkout, hosted by Stripe.", f"**Online:** Stripe Checkout, embedded in the instance's own page ({L('docs-platform/stripe-reference')} section 3.3).")
e(p, "Every sale is recorded in Stripe Tax exactly once, by Stripe Checkout for an online or QR payment, and by the Stripe Tax API for a sale paid by cash or bank transfer", "Every sale is recorded in Stripe Tax exactly once: by Stripe Checkout with automatic tax when it is paid online or by QR code with no invoice issued first, and by the Stripe Tax API when the invoice is issued before payment, however it is paid")
e(P + 'pol-stripe-payments-and-tax.md', "Mybizz-CS and Mybizz-Ecom conform.", "Mybizz-Subs, Mybizz-CS and Mybizz-Ecom conform.")
e(S + 'spec-stripe-payments-and-tax.md', "**Scope:** Mybizz-CS and Mybizz-Ecom.", "**Scope:** Mybizz-Subs, Mybizz-CS and Mybizz-Ecom.")

# accounting export columns, against f-035
p = A + 'adr-structured-b2b-e-invoicing-and-canonical-accounting-exports.md'
s = open(p, encoding='utf-8').read()
old = re.search(r'\*\*Xero\*\* \(carrying invoice.*?\*\*Canonical CSV\*\* \(complete double-entry ledger extract\)', s).group(0)
e(p, old, "**Xero**, **QuickBooks Online** and **Wave** (the columns each importer takes, f-035 specification 1.4), and **Canonical CSV** (complete double-entry ledger extract, carrying invoice `exchange_rate` and payment `actual_rate`)")

# background tasks: schedules, Timer, webhook reference
p = A + 'adr-real-time-and-background-tasks.md'
s = open(p, encoding='utf-8').read()
i = s.index('# In DashboardForm'); j = s.index('```', i)
e(p, s[i:j], """# In DashboardForm: `poll_timer` is a Timer component on the form
import anvil.server

class DashboardForm(DashboardFormTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)
        self.last_check = None

    def form_show(self, **event_args):
        self.poll_timer.interval = 30

    def form_hide(self, **event_args):
        self.poll_timer.interval = 0  # stops the Timer

    def poll_timer_tick(self, **event_args):
        result = anvil.server.call('get_dashboard_updates', self.last_check)
        if result['has_updates']:
            self.update_display(result['data'])
            self.last_check = result['timestamp']
""")
e(p, "| Booking list (active) | 15 seconds | Higher frequency during active use |", "| Booking calendar (open) | 60 seconds | f-031 specification 1.11 |")
e(p, "| Campaign enrollment | Hourly |", "| Campaign enrollment | Every 15 minutes |")
e(p, "| Appointment reminders (24h) | Hourly check |", "| Appointment reminders (24h) | Every 15 minutes |")
e(p, "| Appointment reminders (1h) | Hourly check |", "| Appointment reminders (1h) | Every 15 minutes |")
e(p, "| Lifecycle stage updates | Daily 02:00 |", "| Lifecycle stage updates | Hourly; acts once per local date, at local 02:00 or later |")
e(p, "Log to `error_log`, send on next hourly run if missed", "Log to `error_log`, send on the next run if missed")
s2 = re.search(r'\| Lifecycle stage updates \| Retry full batch \|[^\n]*', s).group(0)
e(p, s2, s2.replace("run on next daily cycle", "run at the next hourly run"))
e(p, "the hourly reconciliation task (Webhook Architecture)", f"the 5-minute reconciliation task ({L('specifications-global/spec-api-specification')} section 2.4)")
e(P + 'pol-common-aspects-for-mybizz-anvil-applications.md', "never charges or fulfils twice. Webhook Architecture.", f"never charges or fulfils twice ({L('specifications-global/spec-api-specification')} section 2.4).")

# smaller ones
p = A + 'adr-responsive-behaviour-mechanism.md'
e(p, "`wrap_on` is available on ColumnPanel, FlowPanel, and DataGrid.", "`wrap_on` is available on ColumnPanel and DataGrid; FlowPanel wraps by itself and has no `wrap_on`.")
e(p, "content containers (ColumnPanel, FlowPanel, DataGrid)", "content containers (ColumnPanel, DataGrid)")
p = A + 'adr-strict-one-way-schema-dependency.md'
e(p, "(`work_orders`, `customer_packages`, memberships) link to its order and line.", "(`work_orders`, `customer_packages`) link to its order and line; `membership_charges` link to their order.")
e(p, "`tax_code`, `tax_rate`, `tax_amount`, and `discount_amount`.", "`tax_code`, `tax_rate` and `tax_amount`; `invoice_items` also stores `discount_amount`.")
e(A + 'adr-single-contacts-table.md', "`client_notes.contact_id`", "`contact_events.contact_id`")
e(A + 'adr-payment-security-boundary-vault.md', "The same rule applies to `get_email_config()` for SMTP credentials.", "`email_config` holds no credential; the SMTP password is a platform credential ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1).")
e(A + 'adr-tiers-model.md', "Mybizz prices are set in pounds sterling (GBP) only, before tax.", "Mybizz prices are stated in pounds sterling (GBP), before tax; each other market currency has its own fixed price in Paddle (Client Billing section 1.1).")
e(MG + 'planned-work/paddle-account-and-product.md', "in pounds with the other market currencies as price overrides (Client Billing section 1.1)", "in pounds with the other market currencies as price overrides (Client Billing section 1.1), the amounts in US dollars, Canadian dollars and euros agreed with David before the prices are created")

ed.apply(E)
