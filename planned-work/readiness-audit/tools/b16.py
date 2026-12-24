from ed import *
M=PL('mb-5-mgmt')+'features/'
ST=G+'docs-platform/'
def g(n,f='specification'): return SF+f'f-{n}/{f}.md'
def rd(p): return open(p,encoding='utf-8',newline='').read()
def line(p,prefix):
    m=[l for l in rd(p).split('\n') if l.startswith(prefix)]
    assert len(m)==1,(p,prefix,len(m)); return m[0]
E={}
def one(p,o,n):
    E.setdefault(p,[]).append((o,n))
def after(p,prefix,text): l=line(p,prefix); one(p,l+'\n',l+'\n'+text+'\n')
def before_heading(p,head,text): one(p,'\n'+head+'\n','\n'+text+'\n\n'+head+'\n')

# f-031
one(g('031','schema'),"| `manage_token_hash` | string | Hash of the manage link's token (specification 1.6) |","| `manage_token` | string | The manage link's random token (specification 1.6) |")
one(g('031'),'a random token stored only as `manage_token_hash`;','a random token kept in `bookings.manage_token`, so that every email can carry the link;')
one(g('031'),'Manage tokens are random, stored only as a hash, valid until the start,','Manage tokens are random, valid until the start,')
one(g('031'),'4. The business cancels or reschedules from the booking at any time, with a full refund of anything paid.','4. The business cancels or reschedules from the booking at any time. `cancel_booking` takes `requested_by`: `business` refunds anything paid in full; `customer` (the customer asked the business to cancel) refunds by rule 9.')
one(g('031'),'| Booking | Booking | `invalid_status`, `slot_taken` |','| Booking; `cancel_booking` also `requested_by` | Booking | `invalid_status`, `slot_taken` |')
one(g('031'),'(f-016 `register_contact_link`, `add_contact_event`)','(f-016 `find_or_create_contact`, `add_contact_event`)')
one(g('031'),'with f-009 `bookings` (found through the contact;','with f-016 `register_contact_link` for `bookings` and `recurring_series`; with f-003 `register_step` the check of the setup step `team` (at least one practitioner has weekly hours); with f-009 `bookings` (found through the contact;')
one(g('031'),'`save_resource`, `save_group_session` |','`save_resource`, `save_group_session`, `save_intake_form` |')
one(g('031'),'`resources`, `group_sessions` | Free times,','`resources`, `group_sessions`, `booking_metadata_schemas` | Free times,')
one(g('031'),'revenue is filled only where the product takes payments.','revenue is filled only where the product takes payments. A second `register_summary("f-031", summarise_booking_day, "daily_summary")` writes `booking_count`, `meetings_attended` and `meetings_no_show`.')
one(g('031'),'| `service_performance`, `practitioner_performance` | f-005 | f-005 summary task |','| `service_performance`, `practitioner_performance`, `daily_summary` (booking columns) | f-005 | f-005 summary task |')
one(g('031','tests'),'the calendar and dashboard show the sample bookings | 5 | BR |','the calendar and dashboard show the sample bookings | 7 | BR |')

# f-032
one(g('032','schema'),'| `configured_at` | datetime | |','| `configured_at` | datetime | |\n| `bank_details` | string | The client\'s bank details for transfers, shown on invoices and the pay page |')
TM='| `test_mode` | bool | Written while Stripe was connected in test mode; left out of figures, reports and exports in live mode |'
one(g('032','schema'),'| `pay_token_hash` | string |','| `test_mode` | bool | Written while Stripe was connected in test mode; left out of figures, reports and exports in live mode |\n| `pay_token_hash` | string |')
one(g('032','schema'),'| `original_invoice_id` | link → invoice |  |\n','| `original_invoice_id` | link → invoice |  |\n'+TM+'\n')
one(g('032','schema'),'| `original_payment_id` | link → payments | For a refund or chargeback |\n','| `original_payment_id` | link → payments | For a refund or chargeback |\n'+TM+'\n')
one(g('032','schema'),'sets the default Stripe tax code of the line (','sets the default Stripe tax code of the line, `package` taking the `service` code (')
one(g('032'),'### 1.2 Invoices\n','4. Settings → Invoicing takes the client\'s bank details (Owner, fresh second factor), saved to `payment_config.bank_details` with `save_bank_details`, printed on every invoice and the pay page, and written to the audit trail.\n\n### 1.2 Invoices\n')
one(g('032'),'| `sent`, `overdue` | `partially_paid` | Part of the total recorded (an overdue invoice stays `overdue` until paid) |','| `sent` | `partially_paid` | Part of the total recorded |')
one(g('032'),'| `sent`, `partially_paid`, `overdue` | `paid` | The total recorded |','| `sent`, `partially_paid`, `overdue` | `paid` | The amount due reaches zero (1.5 step 2). An overdue invoice part-paid stays `overdue` until then |')
one(g('032'),'corrects an issued invoice without money moving (a post-issue discount or error).','corrects an issued invoice without money moving (a post-issue discount or error), up to the invoice total less its earlier credit notes, whether or not anything is paid. An invoice\'s amount due is `total_amount` less all its credit notes less `amount_paid`, never below zero. The pay page, Checkout, reminders, `record_manual_payment` and f-035 use the amount due.')
one(g('032'),'### 1.7 Figures and registrations\n','### 1.7 Figures and registrations\n\nEach invoice, credit note and payment written while Stripe is connected in test mode has `test_mode` True; in live mode, figures, f-035 reports and exports leave those rows out.\n')
one(g('032'),'| `connect_stripe`, `refresh_stripe_status`, `switch_mode`, `disconnect_stripe` | Owner (fresh second factor) |','| `save_bank_details` | Owner (fresh second factor) | Bank details | — | `invalid`, `fresh_second_factor_needed` |\n| `connect_stripe`, `refresh_stripe_status`, `switch_mode`, `disconnect_stripe` | Owner (fresh second factor, except `refresh_stripe_status`) |')
after(g('032','tests'),'| f-032-AT-28 ','| f-032-AT-29 | Owner saves the bank details | Issue an invoice and open its pay page; an Admin calls `save_bank_details` | Both show the details; the Admin is refused | 1 | SC |\n| f-032-AT-30 | An unpaid £100 invoice | Issue a £40 credit note, open the pay page; then credit the remaining £60 | £60 is asked; the invoice becomes `paid` and no reminder is sent | 4 | BR |')
R=ST+'stripe-reference.md'
one(R,'`success_url` and `cancel_url`.','`return_url`.')
one(R,'as 3.3 with every physical line handed over at the counter','as 3.3 but hosted (no `ui_mode=embedded`; `success_url` and `cancel_url` in place of `return_url`), with every physical line handed over at the counter')
F61=PL('mb-4-ecom')+'features/mb-4-ecom-f-061/specification.md'
one(F61,"Cancel on Stripe's page returns to `/checkout` with the cart.","Going back from the payment form returns to `/checkout` with the cart.")

# f-033
TC="| `tax_country_mismatch` | bool | Billing or shipping country differs from the confirmed one after payment (f-033) |"
one(g('031','schema'),'| `booking_number` | string | `BK-{year}-{sequence}` |\n','| `booking_number` | string | `BK-{year}-{sequence}` |\n'+TC+'\n')
one(g('032','schema'),'| `reverse_charge` | bool |  |\n','| `reverse_charge` | bool |  |\n'+TC+'\n')
one(g('017','schema'),'| `amount` | number | `quantity` × `unit_price` |\n','| `amount` | number | `quantity` × `unit_price` |\n| `tax_code` | string | Stripe tax code (f-033) |\n| `tax_rate` | string | From the calculation at sending |\n| `tax_amount` | number | From the calculation at sending |\n')
one(g('033'),'status comes from f-032\'s Stripe status refresh.','status comes from f-032\'s Stripe status refresh. The `payment_gateway` step asks it; `set_home_tax_registered(answer)` (Owner) saves it, with the acknowledgement of notice N-10 for `no` written to the audit trail.')
one(g('033'),'| `set_visit_country` | Anyone | Country | Country | `invalid` |','| `set_visit_country` | Anyone | Country | Country | `invalid` |\n| `set_home_tax_registered` | Owner | `answer`, N-10 acknowledgement | — | `invalid`, `demo_read_only` |')
one(g('033','tests'),'A new calculation is made or acceptance is refused per f-017 rule 6; no expired calculation is used','Acceptance is refused as `expired` (f-017 rules 6 and 10); no expired calculation is used')
# credit note sequence
p=g('004','schema')
one(p,line(p,'| `invoice_sequence` |')+'\n',line(p,'| `invoice_sequence` |')+'\n| `credit_note_sequence` | sequence | As above, for `CN-` numbers | f-032 |\n')
# f-027, f-028
one(g('027'),"`set_menu_order` and `delete_page` manage","`save_page` (the name, menu name, SEO title and description), `set_menu_order` and `delete_page` manage")
one(g('027'),'`set_page_published`, `set_menu_order`, `delete_page` | Owner, Manager |','`set_page_published`, `set_menu_order`, `delete_page`, `save_page` | Owner, Manager |')
before_heading(g('027'),'### 1.3 Editing in place','5. f-027 registers `register_image_place("f-027", "pages", "components")` (f-029).')
before_heading(g('028'),'### 1.3 Sources and campaign links','6. f-028 registers `register_image_place("f-028", "landing_pages", "config")` (f-029).')

# f-004
p=g('004')
def row(k,n,f,fda,s,c,e): 
    t=lambda b:' ✔ ' if b else ' '
    return f'| `{k}` | {n} | {f} | Owner, Manager |{t(fda)}|{t(s)}|{t(c)}|{t(e)}|'
after(p,'| `palette` |',row('hours','Hours','f-031',1,1,1,0))
l=line(p,'| `shipping` |')
one(p,l+'\n','\n'.join([row('stock_locations','Stock locations','f-039',0,1,1,1),row('selling','Selling','f-040',0,1,1,1),row('gift_cards','Gift cards','`mb-4-ecom` f-067',0,0,0,1),l])+'\n')
one(p,'| The three switches |','| The switches of 1.4 |')
one(g('004','scope'),'- Settings is not part of Mgmt: Mgmt keeps its own settings (`mb-5-mgmt`).','- Settings is not part of Mgmt: Mgmt keeps its own settings (`mb-5-mgmt`).\n- In a demo app the business profile is read-only (f-014 rule 7).')
one(g('031'),"1. Settings → My calendar connects","1. My calendar, in the team member's own account settings, connects")

# f-001, f-025
p=g('001')
one(p,'when `last_login` is earlier than `sessions_valid_after`',"when this session's sign-in time, kept in `anvil.server.session` at sign-in, is earlier than `sessions_valid_after`")
one(p,'is refused unless `last_login` is within the last 5 minutes',"is refused unless this session's sign-in time is within the last 5 minutes")
one(p,'and ends every other session of the user.','and ends every other session of the user; where the confirming session is the user\'s own, it takes a new sign-in time.')
one(p,'`create_customer_account(contact_id)`','`create_customer_account(contact_id, browser_language)`')
before_heading(p,'## 4. Integrations','f-001 registers `users` with f-009 `register_personal_data`, found by `email`, erase mode `anonymise`: email, full name, phone and photo are emptied and the account is deactivated. An account that rule 17 does not allow to be deactivated is not erased while it is active.')
one(g('001','schema'),'Screen language code, default `en` (f-006)','Screen language code, set when the account is created: the business language; for a Customer, the browser\'s language when offered (f-006 rule 3)')
one(g('025'),"`create_customer_account(contact_id)`","`create_customer_account(contact_id, browser_language)`")
one(g('025'),'| `request_portal_access` | Anyone | `email` |','| `request_portal_access` | Anyone | `email`, `browser_language` |')

# f-003 and Mgmt: trade and language reach the instance
one(g('003','schema'),"| `trade` | string | One of the product's trade groups (f-015 rule 1) |","| `trade` | string | One of the product's trade groups (f-015 rule 1); empty for `mb-1-fda` |")
one(g('003','scope'),'The page asks for the business name, trade, country,','The page asks for the business name, trade (not for `mb-1-fda`), country,')
one(g('003'),'| `create_wizard_steps(product)` | New client, through the management endpoint (f-012) | 1.2 step 1 |','| `create_wizard_steps(product, trade, language)` | New client, through the management endpoint (f-012) | 1.2 step 1; writes `business_profile.trade` and `app_language` from the registration |')
one(g('003'),"| `business_profile` (f-004): `onboarding_status`, `onboarding_completed_at` | `is_live`, sign-in | `create_wizard_steps`, `complete_step` |","| `business_profile` (f-004): `onboarding_status`, `onboarding_completed_at`, `trade`, `app_language` | `is_live`, sign-in | `create_wizard_steps` (`trade` and `app_language` from the registration), `complete_step` |")
one(g('003','scope'),"- The Owner's account, password and second factor are f-001.","- The Owner's account, password and second factor are f-001.\n- In a demo app the setup wizard is read-only (f-014 rule 7).")
p=SF+'f-003/decisions/adr-onboarding-data-schema-alignment.md'
one(p,"the application's authoritative schema (in its own project library).","the authoritative schema (`docs-platform/authoritative-schema` and the owning features' `schema.md` files).")
one(p,"- The application's authoritative schema, in its own project library — the","- The authoritative schema (`docs-platform/authoritative-schema` and the owning features' `schema.md` files) — the")
p=M+'mb-5-mgmt-f-070/schema.md'
one(p,"| `language` | string | f-070 | The language of Mgmt's emails to the Owners |","| `language` | string | f-070 | The language chosen at registration: Mgmt's emails to the Owners, and the instance's first business language |\n| `trade` | string | f-070 | From registration (f-003), passed to the instance at New client; empty for `mb-1-fda` |")
one(M+'mb-5-mgmt-f-071/specification.md','creates the wizard steps (`create_wizard_steps`);',"creates the wizard steps (`create_wizard_steps`, with the client's `trade` and `language`);")

# step checks
before_heading(g('043'),'### 1.2 FAQs','f-043 registers with f-003 `register_step` the checks of the setup steps `tone` (a tone and a signature are saved) and `services` (at least one service has its "from" price).')
before_heading(g('018'),'### 1.2 Receiving','f-018 registers with f-003 `register_step` the check of the setup step `channels` (at least one channel is connected).')
before_heading(g('021'),'### 1.2 Tasks (f-021.2)','f-021 registers with f-003 `register_step` the check of the setup step `follow_up` (the delay and the maximum attempts are saved).')

# f-005
p=g('005')
after(p,'| `tasks` |','| `comments` | Comments awaiting approval | f-030 | Owner, Manager | | ✔ | ✔ | ✔ |')
P3='mb-2-subs, mb-3-cs, mb-4-ecom'
after(p,'| `reviews_awaiting` |','\n'.join(f'| `{k}` | {a} | {f} | {act} | {pr} |' for k,a,f,act,pr in [
 ('image_limit',"Images at 80% of the plan's limit",'f-029','Open the media library',P3),
 ('exchange_rates_stale','No new exchange rate for 3 days','f-034','Open the currency settings',P3),
 ('dispute_open','A Stripe dispute awaiting a response','f-036','Open the dispute',P3),
 ('low_stock','Variants at or below their low-stock threshold','f-039','Open the stock list',P3),
 ('uncollected','Collections ready longer than the collection days','f-041','Open the orders concerned',P3),
 ('easyship_webhook',"Easyship's webhook may be switched off",'f-042','Open the shipping settings','mb-2-subs, mb-4-ecom'),
 ('consumer_refund_due','A consumer refund still unpaid','f-037','Open the orders concerned',P3),
 ('refund_due','A cancellation refund due within 4 days','`mb-4-ecom` f-063','Open the returns','mb-4-ecom')]))
before_heading(p,'## 3. Data flow',"The activity feed shows: an Owner every entry; a Manager every entry except those on the Vault, the payment gateway and financial settings; an Admin the entries on contacts and bookings; Staff the entries on their own bookings and the records assigned to them.")
one(g('005','tests'),'then a refund of 50.00 |','then a refund of 60.00, of which 10.00 is tax |')

# f-008
p=g('008')
one(p,'| The nightly run; the pre-release copy |','| The nightly run |\n| `backups/daily/{date}-release-{HHMMSS}/` | A pre-release copy (rule 4), under the same 7-day lock | `pre_release_backup` |')
one(p,'it writes a copy as 1.2 step 2 and returns its manifest.','it writes a copy as 1.2 step 2 into its own folder, `backups/daily/{date}-release-{HHMMSS}/`, and returns its manifest. Pre-release copies are not counted among the last 7 daily copies and are deleted once their lock has ended.')
one(p,'5. The run writes one `storage_runs` row per step','5. **Table retention:** data requests closed for 2 years are deleted, and rows f-009 marked with an end date that has passed are deleted or anonymised (f-009 specification 1.3 step 4).\n6. The run writes one `storage_runs` row per step')
p=SF+'f-008/decisions/adr-client-r2-storage-and-exit-handover.md'
one(p,'Index rows older than the retention period are pruned; the item itself stays in R2.','Rows moved out of the tables are deleted, or emptied where the feature keeps an index row; the nightly run deletes bucket history past its retention period (f-008 scope rule 7).')

# f-002
p=g('002')
after(p,'| App Server `encryption-key` option, name `encryption_key` |','| App Server `secret` option `encryption_key_value` | The same value as `encryption_key`, for keyed hashes and the exit export | Mgmt at New client, in the client\'s settings file | `vault_service` only |')
after(p,'| `get_platform_secret(name)` |','| `keyed_hash(value)` | f-009, f-018, f-020, f-044 | HMAC-SHA-256 of the value with `encryption_key_value` |\n| `get_encryption_key_for_exit()` | f-008 `exit_export` only | Returns `encryption_key_value` for the exit export |')
one(G+'specifications-global/spec-client-instance-hosting.md','`encryption_key` and the platform credentials, named in','`encryption_key`, its copy `encryption_key_value` and the platform credentials, named in')

apply_all=[(p,o,n) for p,l in E.items() for o,n in l]
import collections
bad=[(p.replace(D,''),rd(p).count(o),o[:80]) for p,o,n in apply_all if rd(p).count(o)!=1]
if bad:
    print('NOTHING APPLIED; anchors not unique:'); [print(b) for b in bad]
else:
    apply(apply_all)
