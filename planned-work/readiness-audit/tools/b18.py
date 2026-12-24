# David's answers, 2026-12-24: Q14 financial audit log kept forever (in the client's bucket); Q15 and R5 repeated bookings
from ed import *
def g(n,f='specification'): return SF+f'f-{n}/{f}.md'
def line(p,prefix):
    m=[l for l in open(p,encoding='utf-8',newline='').read().split('\n') if l.startswith(prefix)]
    assert len(m)==1,(p,prefix,len(m)); return m[0]
apply([
(g('008'),'| `financial_audit_log` | 30 days | `financial-audit/` | `move` | 10 years (decision 34) | f-035 |','| `financial_audit_log` | 30 days | `financial-audit/` | `move` | Never deleted while the instance exists (Baseline) | f-035 |'),
(g('035'),'"financial-audit/", "move")`, kept 10 years (decision 34).','"financial-audit/", "move")`; the rows are never deleted while the instance exists (Baseline).'),
(g('035'),'so the full 10 years show in one view.','so the whole trail shows in one view.'),
(g('035','scope'),'12. Financial records are kept 10 years (decision 34).','12. Financial records are kept 10 years (decision 34). The financial audit trail is never deleted while the instance exists: after 30 days it is held in the client\'s bucket (f-008).'),
(g('035','tests'),line(g('035','tests'),'| f-035-AT-22 |'),'| f-035-AT-22 | An expense with its receipt, 9 years 11 months old; archived audit rows over 10 years old | Run the nightly run | The expense and its receipt are kept and open; every audit row, however old, is still in the bucket and opens in the audit trail | 12 | DM |'),
(g('031','scope'),'until an end date or until cancelled; each occurrence','until an end date at most 12 months ahead; each occurrence'),
(g('031','scope'),'occurrences that clash are listed for the customer to move.','occurrences that clash are listed for the customer to move. A repeat is never paid up front: where it has a price to pay, it is paid on the day or by invoice.'),
(g('031'),'monthly until a date or for up to 12 months ahead;','monthly until a date at most 12 months ahead;'),
(g('031'),'Cancelling the series cancels its future occurrences.','Cancelling the series cancels its future occurrences. Nothing is charged at Checkout or invoiced when the series is made: an occurrence with a price to pay takes `payment_option` `on_the_day`, is invoiced when completed with the service\'s payment terms, and is paid on the day or against that invoice.'),
(g('031','schema'),'| `end_date` | date | Empty = until cancelled |','| `end_date` | date | The last date of the series, at most 12 months ahead |'),
(g('031','tests'),line(g('031','tests'),'| f-031-AT-34 |')+'\n',line(g('031','tests'),'| f-031-AT-34 |')+'\n| f-031-AT-35 | A confirmed appointment of a service paid in full at booking | Repeat it weekly; complete the first repeat | Nothing is charged when the series is made; the repeat is invoiced when completed | 14 | BR |\n| f-031-AT-36 | A confirmed appointment | Repeat it with an end date 13 months ahead | Refused `invalid` | 14 | BR |\n'),
])
