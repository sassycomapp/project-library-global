from ed import *
G_=G; S=PL('mb-2-subs'); F=PL('mb-1-fda'); B='/mnt/c/data-mybizz-mgt/business/'
def g(n,f='specification'): return SF+f'f-0{n}/{f}.md'
def line(p,prefix):
    m=[l for l in open(p,encoding='utf-8',newline='').read().split('\n') if l.startswith(prefix)]
    assert len(m)==1,(p,prefix,len(m)); return m[0]
def append(p,prefix,text): l=line(p,prefix); return (p,l+'\n',l+text+'\n')
def newtest(p,fid,row):
    s=open(p,encoding='utf-8',newline='').read()
    n=max(map(int,re.findall(rf'^\| {fid}-AT-(\d+)',s,re.M)))+1
    last=[l for l in s.split('\n') if l.startswith(f'| {fid}-AT-')][-1]
    return (p,last+'\n',last+f'\n| {fid}-AT-{n:02d} | {row} |\n')
E=[
# Q1 one confirmation; Q2 five languages
(F+'docs-local/mb-1-fda-concept.md','stops at once and the customer receives nothing further.','stops at once; the customer receives one confirmation and nothing further.'),
(F+'docs-local/mb-1-fda-architecture-explainer.md','is marked "do not contact" at once, and nothing else happens.','is marked "do not contact" at once. One message confirms this, and nothing else happens.'),
(B+'mybizz-fda/mb-1-fda-feature-list.md','screens in English, with French, German, Spanish and Italian to follow.','screens in English, French, German, Spanish and Italian.'),
# Q3 data governance acknowledgement
(g('26','scope'),'the business alone is responsible for its policies and its legal obligations. The acknowledgement','the business alone is responsible for its policies and its legal obligations, on a screen that also states what Mybizz holds about the business in its management application (f-012) and that the business\'s operational data stays in its own instance. The acknowledgement'),
(g('26'),'shows the acknowledgement text and one switch. `acknowledge_legal()` (Owner) sets `business_profile.legal_ack_accepted` and `legal_ack_accepted_at` (f-004) once,','shows the acknowledgement text, the data governance statement (what Mybizz holds about the business in its management application, f-012, and that the business\'s operational data stays in its own instance) and one switch. `acknowledge_legal()` (Owner) sets `business_profile.legal_ack_accepted`, `legal_ack_accepted_at`, `data_governance_ack_accepted` and `data_governance_ack_accepted_at` (f-004) once,'),
(g('26'),'| `business_profile.legal_ack_*` (f-004) |','| `business_profile.legal_ack_*`, `data_governance_ack_*` (f-004) |'),
(g('26','tests'),'Recorded once with the time, audited and pushed to Mgmt;','Both acknowledgements recorded once with the time, audited and pushed to Mgmt;'),
# Q6 Subs payment at booking, in full
(G+'docs-platform/project-suite-scope/mybizz-feature-register.md','| f-031.5 | Payment at booking: in full, by deposit or on the day                                                              | `shared-f-031` |          |           | ✔       |','| f-031.5 | Payment at booking: in full, by deposit or on the day                                                              | `shared-f-031` |          | ✔         | ✔       |'),
(g('31','scope'),'or by invoice | mb-3-cs |','or by invoice | mb-2-subs (in full only), mb-3-cs |'),
(g('31'),'1. `full`: the price is paid at Checkout;','Mybizz-Subs offers `full` only: a member beyond the allowance, or a non-member, pays the whole price at Checkout.\n\n1. `full`: the price is paid at Checkout;'),
append(g('31','scope'),'6. A booking with nothing to pay now',' In Mybizz-Subs a booking that has a price to pay is paid in full online.'),
newtest(g('31','tests'),'f-031','A Mybizz-Subs service; a non-member | Book it | The full price is charged at Checkout; no deposit, pay-on-the-day or invoice option | 6 | BR'),
(S+'docs-local/mb-2-subs-architecture-reference.md','parts f-031.1 to f-031.4,','parts f-031.1 to f-031.5 (payment in full only),'),
# Q7 Memberships tab
(g('04'),'| `memberships` | Memberships | f-050, f-051 | Owner |','| `memberships` | Memberships | f-050, f-051 | Owner, Manager |'),
# Q9 segments by membership status
(g('16','scope'),'the number of bookings or orders and the last booking or order date, combined','the number of bookings or orders, the last booking or order date and, in Mybizz-Subs, membership status, combined'),
(g('16','scope'),'and High value (the top tenth by total spent).','and High value (the top tenth by total spent); Mybizz-Subs adds four more: Active, Paused, Overdue and Former members.'),
(g('16'),'are created at first start with `segment_type` `prebuilt` and cannot be edited or deleted.','are created at first start with `segment_type` `prebuilt` and cannot be edited or deleted. A product feature adds a rule with `register_segment_rule(key, match_fn)` and a built-in segment with `register_prebuilt_segment(name, rules)`; `match_fn(contact, value)` returns True when the contact meets the rule.'),
(g('16'),'| `segment_contact_ids` | f-019 and product features | 1.7 |','| `segment_contact_ids` | f-019 and product features | 1.7 |\n| `register_segment_rule`, `register_prebuilt_segment` | Product features, at start-up | 1.7 |'),
newtest(g('16','tests'),'f-016','Mybizz-Subs: one member each active, paused at their own request, past due and ended | Open the four member segments | Each holds only its own member | 13 | LG'),
append(S+'features/mb-2-subs-f-051/specification.md','11. At start-up f-051 registers','\n12. f-051 registers the segment rule `membership_status` with f-016 `register_segment_rule` and the built-in segments Active members (`active`, `cancelling`), Paused members (`paused`, `pause_reason` `requested`), Overdue members (`past_due`, or `paused` for `non_payment`) and Former members (`ended`) with `register_prebuilt_segment`; the names exist in the five languages.'),
# Q10 early fraud warnings
(G+'docs-platform/stripe-config.md','| `payout.paid`, `payout.failed` |','| `radar.early_fraud_warning.created` | Record the warning (f-036); email the `Owner` and `Manager`s and raise the alert; no money moves |\n| `payout.paid`, `payout.failed` |'),
(g('36'),'`charge.dispute.updated` and `charge.dispute.closed` to `apply_dispute_event(event)`,','`charge.dispute.updated`, `charge.dispute.closed` and `radar.early_fraud_warning.created` to `apply_dispute_event(event)`,'),
append(g('36'),'1. f-032\'s webhook passes',' An early fraud warning is not a dispute: it makes its own row with `gateway_dispute_ref` the warning\'s id, `status` `early_warning`, `is_inquiry` True, `reason` its `fraud_type`, the payment\'s amount and no deadline. It cannot be answered or accepted (`not_open`); the team may refund the payment (f-032). The alert shows it for 30 days.'),
(g('36','schema'),'`warning_closed` / `needs_response`','`warning_closed` / `early_warning` / `needs_response`'),
(g('36','schema'),"Stripe's dispute id (`dp_…`); unique","Stripe's dispute id (`dp_…`), or the early fraud warning's (`issfr_…`); unique"),
(g('36','schema'),"| Stripe's reason code |","| Stripe's reason code, or an early warning's fraud type |"),
(g('36','tests'),'Row with `is_inquiry`; alert sent; no chargeback','Row with `is_inquiry` (a warning with status `early_warning`); alert sent; no chargeback'),
# R3 removal, approved
(SF+'f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md',', `customer_packages`, and unpaid `expenses` convert',' and `customer_packages` convert'),
(G+'docs-platform/statutory-justification-register.md',', `customer_packages`, unpaid `expenses`)',', `customer_packages`)'),
]
apply(E)
