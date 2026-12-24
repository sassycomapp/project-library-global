from ed import *
s=lambda f:SF+f
def E(f,o,n): return (s(f),o,n)
apply([
# f-035
E('f-035/specification.md','invoices issued in the period that are not draft or cancelled, one row per line; succeeded payments and refunds received in the period;','invoices issued in the period that are not draft or cancelled, and credit notes issued in the period with negative amounts, one row per line; succeeded payments, refunds, chargebacks and chargeback reversals settled in the period;'),
E('f-035/specification.md','else the refund\'s id |\n','else the refund\'s id |\n| Chargeback; chargeback reversal | `system_amount`, negative; positive | Contact\'s full name | `Chargeback {invoice_number}`; `Chargeback reversed {invoice_number}` | `gateway_reference`, else the row\'s id |\n'),
E('f-035/specification.md','`save_expense` records date, supplier, category, amount paid','`save_expense` records date, supplier, category, description, amount paid'),
E('f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md','`quotes`, `orders`, `bookings`, `customer_packages`, and unpaid `expenses` convert','`quotes`, `sales_orders`, `bookings`, `customer_packages`, and unpaid `expenses` convert'),
(G+'docs-platform/statutory-justification-register.md','`quotes`, `orders`, `bookings`, `customer_packages`, unpaid `expenses`)','`quotes`, `sales_orders`, `bookings`, `customer_packages`, unpaid `expenses`)'),
# f-037 / f-031
E('f-031/specification.md','follow f-037 specification 1.4 step 1.\n','follow f-037 specification 1.4 step 1. f-031 registers `register_withdrawal_handler("booking", on_booking_withdrawn)`: a withdrawal cancels the booking and refunds by f-037 specification 1.4 step 1.\n'),
E('f-037/specification.md',"sent by f-021's scheduler","sent by the task `send_subscription_notices` (1.5 step 2)"),
E('f-037/specification.md','f-021 alerts the Owner on the 10th day if it is unpaid','the Owner is alerted on the 10th day if it is unpaid (f-005 `register_alert("consumer_refund_due", "f-037", …)`)'),
E('f-037/specification.md','| `not_found`, `period_ended`, `rate_limited` |','| `rate_limited`; in the portal also `not_found`, `period_ended` |'),
E('f-037/scope.md','a company with a verified tax number, f-033','a company whose tax number is verified, or is of a kind Stripe cannot check, f-033'),
E('f-037/scope.md','- f-003 `sells_to`; f-004','- f-003 `sells_to`; f-005 alerts; f-004'),
E('f-037/schema.md','| link → consents | The f-026 acceptance, when given |','| string | The `consent_id` of the f-026 acceptance, when given; the row moves to the bucket after 30 days |'),
# retention of f-037 acceptances
E('f-026/schema.md','`privacy` / `terms` / another key','`privacy` / `terms` / `renewal_terms`, `early_start`, `early_access` (f-037; `policy_version` 0) / another key'),
E('f-026/specification.md','7 years under every other folder.','10 years under the folders of f-037\'s keys (`renewal_terms`, `early_start`, `early_access`), 7 years under every other folder.'),
E('f-026/specification.md','`keep_for` 7 years, since','`keep_for` 7 years (10 years for the rows of f-037\'s keys), since'),
E('f-008/specification.md','7 years for acceptance of the Terms and Conditions and the Privacy Policy | f-026 |','7 years for acceptance of the Terms and Conditions and the Privacy Policy, 10 years for the acceptances of f-037\'s keys | f-026 |'),
# f-040
E('f-040/specification.md','a cash, bank-transfer or pay-on-invoice order has its invoice built','a cash, bank-transfer, payment-link or pay-on-invoice order has its invoice built'),
E('f-040/specification.md','creates a `draft` order of channel `online`,','finds or creates the contact (f-016 `find_or_create_contact`, source `order`), creates a `draft` order of channel `online` (or takes the draft a product feature has made with its registered lines),'),
E('f-040/specification.md','matches the customer to a contact by email or creates one (source `order`) and','matches the customer to a contact by email or creates one (source `order`) when the draft has none, and'),
E('f-040/specification.md','| Variant, quantity, delivery, customer, country |','| Variant and quantity, or a draft order; delivery, customer, country |'),
E('f-040/specification.md','| `refund_order`, `cancel_order` | Owner, Manager |','| `refund_order`, `cancel_order` | Owner, Manager; `cancel_order` on a draft or unpaid order: team members |'),
E('f-040/specification.md','are set at onboarding (f-003); the rest take their defaults.','`sells_to` is set at onboarding in Mybizz-Ecom (f-003) and starts as `both` elsewhere; `governing_law_country` starts as `business_profile.country`, `guest_checkout` as True and `default_stock_location_id` as the first location (f-039); the rest take their defaults.') if False else
E('f-040/specification.md','`sells_to`, `governing_law_country`, `guest_checkout` and `default_stock_location_id` are set at onboarding (f-003); the rest take their defaults.','`sells_to` is set at onboarding in Mybizz-Ecom (f-003) and starts as `both` elsewhere; `governing_law_country` starts as `business_profile.country`, `guest_checkout` as True and `default_stock_location_id` as the first location (f-039); the rest take their defaults.'),
E('f-040/schema.md','/ `replacement` (specification 1.4 step 7) |','/ `replacement` (specification 1.4 step 7) / `membership` (a box order, `mb-2-subs` f-051) |'),
E('f-040/schema.md','`not_required` (a replacement) |','`not_required` (a replacement, or a box paid within the membership charge) |'),
E('f-040/schema.md','| `shipping_name` | string | Snapshot of the option\'s name |\n','| `shipping_name` | string | Snapshot of the option\'s name |\n| `courier_service` | string | For a live-rate choice: Easyship\'s courier service, used by Buy label (f-042 specification 1.4 step 2) |\n'),
E('f-040/schema.md','| `tax_rate` | number | Snapshot |','| `tax_rate` | string | Snapshot |'),
E('f-040/scope.md','an online draft holds its stock only while its checkout is open','a draft being paid online or by QR code holds its stock only while its checkout is open'),
# f-041
E('f-041/specification.md','gets its token when the period ends.','gets its token when the period ends, from the hourly task `release_downloads`, which emails the link and sets `download_expires_at` from that time.'),
E('f-041/specification.md','and in My Orders.','; My Orders downloads by order line after the Customer ownership check, with the same checks as step 3; resending the confirmation gives each digital line a new token, which replaces the old one.') if False else
E('f-041/specification.md','(f-040 specification 1.5 step 2) and in My Orders.','(f-040 specification 1.5 step 2). My Orders downloads by order line after the Customer ownership check, with the same checks as step 3. Resending the confirmation gives each digital line a new token, which replaces the old one.'),
E('f-041/specification.md','(the order is not `paid` or is `refunded`)','(the order\'s `payment_status` is neither `paid` nor `partially_refunded`, or the line itself has been refunded in full)'),
E('f-041/specification.md','| `download` | Anyone with the link | Token |','| `download` | Anyone with the link; a Customer for their own order line | Token or order line |'),
E('f-041/specification.md','`download` counts against f-009','Server-only: the hourly task `release_downloads` (1.3 step 1).\n\n`download` counts against f-009'),
# f-032
E('f-032/schema.md','| `service` / `physical` / `digital`; sets','| `service` / `physical` / `digital` / `package` / `shipping` (f-042) / `gift_card` (Mybizz-Ecom); sets'),
E('f-032/schema.md','`package` / `time` / `manual` |','`package` / `time` / `membership` / `manual` |'),
# f-036
E('f-036/scope.md','a team member reviews it','the Owner or a Manager reviews it'),
# f-042
E('f-042/scope.md','The Owner and Managers connect Easyship and set delivery options','The Owner connects Easyship; the Owner and Managers set delivery options'),
E('f-038/specification.md','change the catalogue (f-019)','change the catalogue (f-001)'),
]+[E(f'f-0{n}/scope.md','f-019 roles','f-001 roles') for n in (38,39,40,41,42)]+[
# schema rule for absent link targets; files.removed_at
(G+'docs-platform/authoritative-schema.md','| `bytes` | number | |\n| `uploaded_by` | link → users | |\n','| `bytes` | number | |\n| `removed_at` | datetime | When the content was deleted from storage; empty while it exists |\n| `uploaded_by` | link → users | |\n'),
(G+'docs-platform/authoritative-schema.md','- **Allowed values** are lowercase','- **Links to a table the product does not apply.** The column is left out of that product\'s table; it is the only exception to applying a table whole.\n- **Allowed values** are lowercase'),
(G+'docs-standard-global/docstd-feature-organisation.md','whole, with all of its columns.','whole, with all of its columns, except a link column whose target table the project does not apply (`authoritative-schema`, Rules).'),
])
L=open(s('f-036/tests.md'),encoding='utf-8').read().split('\n')
r=[l for l in L if 'Staff' in l and '`not_allowed`' in l and '| 8 |' in l]
if len(r)==1: apply([(s('f-036/tests.md'),r[0],r[0].replace('| 8 |','| 4 |'))])
else: print('CHECK f-036 tests',r)
