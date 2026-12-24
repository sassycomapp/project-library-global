"""Reader r (interface and platform specifications), 2026-12-24. Run once from tools/."""
import ed
G = ed.G; SF = ed.SF
S = G + 'specifications-global/'
E = []
def e(p, o, n): E.append((p, o, n))

p = S + 'spec-anvil-spec-table.md'
e(p, "| Navigation action | `open_form(string)` via lambda click handler |", "| Navigation action | `open_form(FormClass())`, the class imported, via lambda click handler |")
e(p, "lambda fn=form_name, a=attr_name, **event_args: self._nav_click(fn, a)` |", "lambda fn=form_class, a=attr_name, **event_args: self._nav_click(fn, a)` |")
e(p, "for attr_name, label, icon, form_name in _NAV_STRUCTURE:", "for attr_name, label, icon, form_class in _NAV_STRUCTURE:")
e(p, "                lambda fn=form_name, a=attr_name, **event_args: self._nav_click(fn, a),", "                lambda fn=form_class, a=attr_name, **event_args: self._nav_click(fn, a),")
e(p, "| Detail form from row click | `open_form('ContactDetailForm', contact_id=self.item['id'])` |", "| Detail form from row click | `open_form(ContactViewerForm(contact_id=self.item.get_id()))` |")
e(p, "# From content forms (row clicks, detail views)\nopen_form('ContactDetailForm', contact_id=self.item['id'])", "# From content forms (row clicks, detail views)\nopen_form(ContactViewerForm(contact_id=self.item.get_id()))")
e(p, "| Auth pages | Custom Form | No layout shell required |", "| Auth pages | Blank layout from `layouts` | |")
e(p, "| Error pages | Custom Form | Minimal chrome |", "| Error pages | Error layout from `layouts` | |")
e(p, "| Buttons | IconButton | `btn_` |", "| Buttons | IconButton | `ibtn_` |")
e(p, "| Buttons | ToggleIconButton | `btn_` or `toggle_` |", "| Buttons | ToggleIconButton | `tib_` |")
e(p, "| Display | CardContentContainer | `col_` |", "| Display | CardContentContainer | `cc_` |")
e(p, "| Display | SidesheetContent | `col_` |", "| Display | SidesheetContent | `side_` |")
e(p, "| Menus | ButtonMenu / IconButtonMenu / AvatarMenu | `menu_` |", "| Menus | ButtonMenu / IconButtonMenu / AvatarMenu | `bmenu_` / `ibm_` / `avm_` |")
e(p, "| Feedback | LinearProgressIndicator / CircularProgressIndicator | semantic name | Usually single-use |", "| Feedback | LinearProgressIndicator / CircularProgressIndicator | `lpi_` / `cpi_` | Usually single-use |")
e(p, "Wrapper around HTML/CSS/JavaScript using the HTML panel; only for", "A custom component (ui-standards section 3 rule 7); only for")
e(p, "| Field label | Text | label/medium equivalent |", "| Field label | The input's own `label` | |")
e(p, "| Validation failure | Use `role='outlined-error'` with error in placeholder |", "| Validation failure | Set `error = True`, with the message in `supporting_text` |")
e(p, "| FlowPanel | Frequently used; orientation set in code |", "| FlowPanel | Frequently used for horizontal rows |")
e(p, "| Writeback | Must be enabled in Designer using W toggle |", "| Writeback | Set with the Designer's W toggle, or as `writeback:<property>` in the form template (spec-component-properties section 2) |")
e(p, "| Code control | Writeback cannot be enabled in code |", "| Python code | No Python code enables writeback |")
e(p, "Write Back must be enabled in the Designer Data Bindings panel (W toggle). Cannot be set in code.", "Write Back is set in the form template (`writeback:<property>`), which the Designer's W toggle writes. No Python code sets it.")
e(p, "booking = app_tables.bookings.add_row(contact=contact)", "booking = app_tables.bookings.add_row(contact_id=contact)")
e(p, "@anvil.server.callable\ndef get_all_contacts():", "@anvil.server.callable\n@require_role('owner', 'manager', 'admin')\ndef get_all_contacts():")
e(p, "| Startup mechanism | Anvil starts with a Startup Form, not a Startup Module |", "| Startup mechanism | A client instance starts with App 3's startup module, which opens App 2's startup form (spec-client-app-and-deploy section 2.3) |")
e(p, "| Authenticated staff roles | `open_form('dashboard.DashboardForm')` then `return` |", "| Authenticated staff roles | `open_form(DashboardForm())` then `return` |")
e(p, "| Authenticated customer roles | `open_form('customers.ClientPortalForm')` then `return` |", "| Authenticated customer roles | `open_form(ClientPortalForm())` then `return` |")
e(p, "                open_form('dashboard.DashboardForm')\n", "                open_form(DashboardForm())\n")
e(p, "                open_form('customers.ClientPortalForm')\n", "                open_form(ClientPortalForm())\n")
e(p, "        result = anvil.server.call('save_contact', self.item)\n        if result['success']:\n            open_form('ContactListForm')", "        anvil.server.call('save_contact', self.item)  # raises on failure\n        open_form(ContactListForm())")
e(p, "| `FlowPanel.orientation` | Cannot be set in Designer; must be set in code with explanatory comment |", "| `FlowPanel` direction | `FlowPanel` has no `orientation` property; it lays its components out in a row |")
e(p, "Set `hide_text = True` in Designer. There is no `type` property. |", "Set `hide_text = True` in Designer |")
e(p, "| Write Back | Enable W toggle in Designer Data Bindings panel |", "| Write Back | The Designer's W toggle, or `writeback:<property>` in `form_template.html` |")
e(p, "`form_template.yaml` is source of truth", "`form_template.html` is source of truth")
e(p, "def calculate_order_total(price: float, tax_rate: float, max_total: float) -> dict:", "def calculate_order_total(price: int, tax_rate: float, max_total: int) -> dict:")
e(p, "    tax = subtotal * tax_rate\n", "    tax = round(subtotal * tax_rate)\n")
e(p, "def create_order(customer_email: str, price: float):", "def create_order(customer_email: str, price: int):")
e(p, "    order = app_tables.orders.add_row(\n        total=order_calc[\"total\"], status=\"pending\"\n", "    order = app_tables.sales_orders.add_row(\n        total=order_calc[\"total\"], status=\"draft\"\n")
e(p, "| Uplink type | Always use Server Uplink (not Client Uplink) for server-side work |", "| Uplink type | Server Uplink to set up and inspect data; Client Uplink signed in as a `TEST_` user to test access rules (platform standards section 6) |")
e(p, "| Platform focus | Consulting & Services only |\n| Removed | E-commerce, Hospitality, Membership |", "| Platform focus | The four Mybizz applications of the feature register |\n| Removed | Hospitality |")
e(p, "| Designer | `FlowPanel.orientation` in code; TextBox appearance/hide_text in Designer |", "| Designer | TextBox appearance/hide_text in Designer |")
e(p, "| `col_` | ColumnPanel, CardContentContainer, SidesheetContent |", "| `col_` | ColumnPanel |\n| `cc_` | CardContentContainer |\n| `side_` | SidesheetContent |")
e(p, "| `btn_` | Button, IconButton, Outlined Button |", "| `btn_` | Button, Outlined Button |\n| `ibtn_` | IconButton |\n| `tib_` | ToggleIconButton |")
e(p, "| `card_` | Card, InteractiveCard |", "| `card_` | Card |\n| `icard_` | InteractiveCard |")
e(p, "| `link_` | Link |", "| `lnk_` | Link |")
e(p, "| `nav_` | Sidebar Link components |", "| `nav_` | NavigationLink |")
e(p, "| `menu_` | ButtonMenu, IconButtonMenu, AvatarMenu |", "| `bmenu_` / `ibm_` / `avm_` | ButtonMenu, IconButtonMenu, AvatarMenu |\n| `lpi_` / `cpi_` | LinearProgressIndicator, CircularProgressIndicator |")
e(p, "| Sidebar component? | Plain `Link` |", "| Sidebar component? | `NavigationLink` |")

p = S + 'spec-mastertemplate-notification-system.md'
e(p, "inherited by every `[client-name]-cs` instance", "inherited by every client instance")
e(p, "email: calls anvil.email or external provider", "email: calls send_email (f-018)         ")
e(p, "| `notification` | Link to `notifications` row | |", "| `notification_id` | Link to `notifications` row | |")
e(p, "| `freq_cap` | Number | Max sends/day for this channel+type; `None` = unlimited |\n", "| `freq_cap` | Number | Max sends/day for this channel+type; `None` = unlimited |\n| `created_at` | Date/Time | Default now |\n| `updated_at` | Date/Time | When the row was last changed |\n")
e(p, "| `idempotency_key` | Text, indexed | See §5.5 |\n", "| `idempotency_key` | Text, indexed | See §5.5 |\n| `updated_at` | Date/Time | When the row was last changed |\n")
e(p, "| `error` | Text | Nullable |\n| `created_at` | Date/Time | Default now |\n", "| `error` | Text | Nullable |\n| `created_at` | Date/Time | Default now |\n| `updated_at` | Date/Time | When the row was last changed |\n")
e(p, "compute `idempotency_key = sha256(user_id + type + data.get('event_id', ''))`.", "compute `idempotency_key = sha256(user_id + type + data['event_id'])` when `data` holds an `event_id`; a notification without one has an empty key and is never treated as a duplicate.")
e(p, "## 6. Server API (`master_template` server modules)\n\n", "## 6. Server API (`master_template` server modules)\n\nEvery callable carries `@require_role` for the five roles and acts only on the signed-in user's own rows.\n\n")
ROLE = "@anvil.server.callable\n@require_role('owner', 'manager', 'admin', 'staff', 'customer')\n"
e(p, "@anvil.server.callable\ndef send_notification(", "# server-only: never callable from the browser\ndef send_notification(")
e(p, "def receive_platform_notification(data):", "def receive_platform_notification(id, texts, audience, link, expires_at):")
e(p, "bearer token. data holds id, texts", "bearer token. The arguments are id, texts")
e(p, "has that email). event_id is the message id,", "has that email). event_id is `id`,")
e(p, "@anvil.server.callable\ndef get_notifications(", ROLE + "def get_notifications(")
e(p, "@anvil.server.callable\ndef get_unread_count(user_id):", ROLE + "def get_unread_count():")
e(p, "@anvil.server.callable\ndef mark_read(", ROLE + "def mark_read(")
e(p, "@anvil.server.callable\ndef mark_all_read(user_id): ...", ROLE + "def mark_all_read(): ...")
e(p, "@anvil.server.callable\ndef update_preferences(user_id, channel,", ROLE + "def update_preferences(channel,")
e(p, "- A `Link` or `Button` component styled as an icon, with a `Label` overlay bound to `get_unread_count()`.", "- An `IconButton` with a `Badge` showing `get_unread_count()`.")
e(p, "`anvil.Notification(title, message, style=...).show()`. No custom component needed — this is a direct, better-than-source-design fit, since Anvil's built-in `Notification` already handles stacking and auto-dismiss.",
     "the theme's Snackbar, `m3.Snackbar(message).show()`. No custom component is needed.")
e(p, "as a `CheckBox`, plus", "as a `Checkbox`, plus")
e(p, "show an error `Notification` on failure", "show an error Snackbar on failure")

e(S + 'spec-ui-standards.md', "named exactly so. An application creates only the packages it uses.",
  "named exactly so; a feature no row covers has a package of its own, named for the feature in lowercase. An application creates only the packages it uses; the feature register, not the \"Used by\" column, sets which application has which feature.")
e(S + 'spec-translation.md', "Scanner over every form's YAML", "Scanner over every `form_template.html`")
e(S + 'spec-nomenclature.md', "\"Project\" is the one term used for these four in every design, build and architecture document and discussion; \"product\" is not used for them. |",
  "\"Project\" is the term used for these four in design, build and architecture work; the feature register, the feature folders and the business documents call the applications products. |")

p = S + 'GLOSSARY.md'
e(p, "The client's business tax settings — a rate, a label such as VAT, GST or Sales Tax, and an optional registration number — fixed onto each invoice and quote at issue.",
     "The client's business tax settings — the tax country, whether the business is registered, a label such as VAT, GST or Sales Tax, and an optional registration number. Stripe Tax gives each rate, fixed onto the invoice or quote at issue.")
e(p, "A message sent through the client's contact form — name, email, phone and a message of at most 1,000 characters; new, responded or archived; an automatic reply sent once. An enquiry is not a lead: it is the message; a lead is captured from a capture form.",
     "A message a visitor sends through the client's enquiry form — name, email, phone and a message of at most 1,000 characters. Each enquiry becomes a contact, a lead and a front-desk message (f-020.1), which the front desk answers (f-048).")
e(p, "enrolled, completed or paused, with the day it reached.", "enrolled, completed or exited, with the day it reached.")
e(p, "draft, scheduled, active, paused or completed; sent to", "draft, scheduled, sending, active, paused or completed; sent to")
e(p, "One of the four ready-made shapes of the public home page: classic, services, booking or minimalist.", "One of the ready-made shapes of the public home page, set by the product's layouts feature.")
e(p, "does not ask again until a new version is published.", "does not ask again until 12 months pass or a new version is published.")
e(p, "the monthly plan or the annual plan; chosen", "the monthly or annual plan (Mybizz Front Desk Assistant: monthly only), or on a platform application the monthly or annual Enterprise plan; chosen")
e(p, "One of the two public applications where", "One of the three public applications, one per platform application, where")
e(p, "— status, release, schema fingerprint, task status, error count, queued retries — carrying no personal data, and degrading to every 30 minutes rather than skipping.",
     "— release, schema fingerprint, error and task-failure counts, running tasks, database size, last team sign-in, waiting and dropped events, account state — carrying no personal data; one that cannot be sent is not queued.")

p = S + 'spec-anvil-platform-standards.md'
e(p, "shows a raised error plainly. HTTP endpoints return HTTP status codes.", "logs a raised error and shows a plain translated message. A refusal for a missing sign-in, role or permission raises `not_allowed` (f-001 specification 1.5). HTTP endpoints return HTTP status codes.")
e(p, "alert(\"An unexpected error occurred. Please try again.\", title=\"System Error\")", "alert(t(\"error.unexpected\"), title=t(\"error.title\"))")
e(p, "| Folders | PascalCase | `ServerAuth`, `ContactListForm` |", "| Form folders | PascalCase | `ContactListForm` |\n| Package folders | lowercase; server packages `server_` | `bookings`, `server_bookings` |")
e(p, "| All money display goes through server functions |", "| All money is formatted through `formats.py` (spec-translation section 4) |")
e(p, "never raw datetimes\nto convert.", "never UTC datetimes\nto convert.")
e(p, "**Rule:** store file references (URLs) in Data Tables, not file contents. Use external\nstorage for large media.",
     "**Rule:** website images, order briefs and deliveries, and return photos are held in `files.file`;\ndigital products sold are held in the client's storage and referenced by `files.path`\n(authoritative-schema, `files`).")
e(p, "no native Python libraries | design-rules |", "no native Python libraries | anvil-platform-constraints |")
e(p, "precedes code work for any given form | design-rules |", "precedes code work for any given form | ui-customization-approach |")

e(SF + 'f-001/specification.md', "the call returns `{'success': False, 'error': 'not_allowed'}` and writes nothing (rule 5).", "the call raises `not_allowed` and writes nothing (rule 5).")
ed.apply(E)
