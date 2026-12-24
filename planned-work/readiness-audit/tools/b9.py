from ed import *
apply([
(SF+'f-016/scope.md','number of bookings or orders and the last booking or order date, combined','number of bookings or orders, the last booking or order date and, in Mybizz-Subs, membership status, combined'),
(SF+'f-036/specification.md','to `apply_dispute_event(event)`, which upserts','to `apply_dispute_event(event)`. An early fraud warning is not a dispute: it makes its own row with `gateway_dispute_ref` the warning\'s id, `status` `early_warning`, `is_inquiry` True, `reason` its `fraud_type`, the payment\'s amount and no deadline; it cannot be answered or accepted (`not_open`), the team may refund the payment (f-032), and the alert shows it for 30 days. For a dispute it upserts'),
])
