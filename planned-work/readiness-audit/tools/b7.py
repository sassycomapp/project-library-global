from ed import *
S=PL('mb-2-subs'); C=PL('mb-3-cs')
def f2(n,f='specification'): return S+f'features/mb-2-subs-f-0{n}/{f}.md'
def f3(n,f='specification'): return C+f'features/mb-3-cs-f-0{n}/{f}.md'
def g(n,f='specification'): return SF+f'f-0{n}/{f}.md'
def line(p,prefix):
    m=[l for l in open(p,encoding='utf-8',newline='').read().split('\n') if l.startswith(prefix)]
    assert len(m)==1,(p,prefix,len(m)); return m[0]
def append(p,prefix,text): l=line(p,prefix); return (p,l+'\n',l+text+'\n')
E=[
# price rule gets the booking time
(g('31'),'`fn(contact, service, places)` runs inside','`fn(contact, service, places, start_datetime)` runs inside'),
(f3('56'),"`fn(contact, service, places)` finds","`fn(contact, service, places, start_datetime)` finds"),
(f3('56'),"`expires_at` is after the booking's end","`expires_at` is after `start_datetime`"),
(f2('50'),'`fn(contact, service, places)` finds',"`fn(contact, service, places, start_datetime)` finds"),
# work order exists before payment
(f3('55'),'`on_placed(line)` creates the `work_orders` row;','`on_placed(line)` sets the line\'s `work_orders` row `ordered`, creating it when a team member added the line by hand;'),
(f3('55'),'creates the `draft` f-040 order with one `delivered_work` line,','creates the `draft` f-040 order with one `delivered_work` line and its `work_orders` row, `draft`, holding the brief,'),
(f3('55','schema'),'| `ordered` / `in_progress` /','| `draft` / `ordered` / `in_progress` /'),
(f3('55'),"A team member cancels a work order before delivery through f-040's cancellation of the order or line","The Owner or a Manager cancels a work order before delivery by cancelling its order (f-040 `cancel_order`)"),
(f3('55'),'keeping the `files` rows marked removed','keeping the `files` rows with `removed_at` set'),
(f3('55','tests'),'11 orders from one address','10 orders from one address'),
(f3('55'),'and goes to f-040 `start_order_checkout`. A team member','and goes to f-040 `start_order_checkout`. The final button reads f-037\'s `order_and_pay` (f-037 specification 1.2 step 9). A team member'),
(f3('56'),'with the f-026 acceptance box.',"with the f-026 acceptance box. The order page's final button reads f-037's `buy_and_pay` (f-037 specification 1.2 step 9)."),
# amounts
(f3('57'),'amount = `billed_minutes` ÷ 60 × `hourly_rate`','amount = `billed_minutes` ÷ 60, rounded to two decimals, × `hourly_rate`'),
(f3('57','schema'),'`billed_minutes` ÷ 60 × `hourly_rate`, computed on save','`billed_minutes` ÷ 60, rounded to two decimals, × `hourly_rate`, computed on save'),
# contact links and personal data
append(f2('52'),'1. f-052 registers `lesson_progress`',' It registers `lesson_progress`.`contact_id` and `member_checkins`.`contact_id` with f-016 `register_contact_link`.'),
append(f3('55'),'2. f-055 registers `work_orders`',' It registers `work_orders`.`contact_id` with f-016 `register_contact_link`.'),
(f3('56'),'Personal data is found through the contact (f-009); the rows are kept','f-056 registers `customer_packages` with f-009 `register_personal_data`, found through the contact, erase mode `keep`, and `customer_packages`.`contact_id` with f-016 `register_contact_link`; the rows are kept'),
append(f3('57'),'2. f-057 registers `time_entries`',' It registers `time_entries`.`contact_id` with f-016 `register_contact_link`.'),
append(f2('51'),'8. At start-up f-051 registers','\n9. f-051 registers `memberships` with f-009 `register_personal_data`, found through the contact; erase mode `anonymise` (`delivery_address` cleared; the row kept with its charges for the accounts, decision 34). It registers `memberships`.`contact_id` with f-016 `register_contact_link`.\n10. Every `membership_events` row also calls f-016 `add_contact_event(contact, "membership", membership, {event}, actor)`.\n11. At start-up f-051 registers the review triggers `membership_joined`, 30 days, `membership`, and `booking_completed` for group services, 0 days, `booking` (f-024 `register_review_trigger`); the cards `members`, `recurring_revenue` and `member_payments` (f-005 `register_card`); and the alert `failed_member_payments` (f-005 `register_alert`).'),
(f2('51'),'`on_cancelled` cancels the subscriptio','`on_cancelled` cancels the subscriptio') if False else (f2('51'),'`place_order`; `on_cancelled` cancels the subscription','`place_order`; `on_cancelled` cancels the subscription and, on a consumer\'s withdrawal, refunds the line as in 1.3 step 4'),
(f2('51'),"Stripe's pages in the browser's language.","Stripe Checkout in the language of the screen that opens it (f-006)."),
(f2('51'),'| `payments`, `invoices` (f-032) |','| `payments`, `invoice` (f-032) |'),
(g('05'),'| `members` | Active, new, paused and ended members | f-050 |','| `members` | Active, new, paused and ended members | f-051 |'),
(g('05','scope'),'membership figures by `mb-2-subs-f-050`','membership figures by `mb-2-subs-f-051`'),
(g('24'),'mb-3-cs `booking_completed`, 0 days, `booking`;','mb-3-cs `booking_completed`, 0 days, `booking`, and `work_delivered`, 3 days, `work_order`;'),
(g('24','scope'),'Mybizz-CS a completed booking;','Mybizz-CS a completed booking, and delivered work 3 days after delivery;'),
(g('31'),'| Owner, Manager, Admin; Staff for their own | Booking |','| Owner, Manager, Admin; Staff for their own (`complete_booking`: also from a member check-in, f-052) | Booking |'),
(g('01','scope'),'`mb-2-subs` f-050','`mb-2-subs` f-051'),
(g('01'),'or f-025 or `mb-2-subs` f-050 through','or f-025 or `mb-2-subs` f-051 through'),
(g('01'),'| f-025, `mb-2-subs` f-050 |','| f-025, `mb-2-subs` f-051 |'),
(f2('52'),'1. `can_access(contact, item)` returns','1. `can_access(contact, item_type, item)` returns'),
(f2('53'),'`invalid_layout`','`invalid`'),
(f3('58'),'`invalid_layout`','`invalid`'),
# decision 26: public website in the business language
(f2('50'),"the renewal consent and the pre-contract information in the visitor's language","the renewal consent and the pre-contract information in the business language"),
(f2('50','tests'),'cancellation right, in French','cancellation right, in the business language'),
(f2('52'),"Teasers, the check-in results and the card in the viewer's language (f-006); content","Teasers in the business language; the check-in results and the card in the viewer's language (f-006); content"),
(f2('53'),"the timetable's fixed words in the visitor's language","the timetable's fixed words in the business language"),
(f2('53','tests'),'| Visitor language French | View the homepage defaults | Default texts in French |','| Business language French | View the homepage defaults | Default texts in French |'),
(f3('54'),"fixed words and actions in the visitor's language","fixed words and actions in the business language"),
(f3('58'),"Default section texts in the visitor's language","Default section texts in the business language"),
(f3('58','tests'),'| Visitor language German | View the homepage defaults | Default texts in German |','| Business language German | View the homepage defaults | Default texts in German |'),
# Subs documents
(S+'docs-local/mb-2-subs-architecture-reference.md','Member content                   (always)','Member content                   (always; Owner, Manager)'),
(S+'docs-local/mb-2-subs-architecture-reference.md','Courses                          (always)','Courses                          (always; Owner, Manager)'),
(S+'docs-local/mb-2-subs-architecture-explainer.md',"ticks the box accepting the client's Terms and Privacy Policy.","ticks two boxes: the client's Terms and Privacy Policy, and the renewal consent."),
(S+'docs-local/mb-2-subs-architecture-explainer.md','The copy creates the member, starts the membership,','The copy starts the membership,'),
(D+'../data-mybizz-mgt/business/mybizz-subs/mb-2-subs-feature-list.md','Both apps reset every night','The demo app resets every night'),
]
apply(E)
