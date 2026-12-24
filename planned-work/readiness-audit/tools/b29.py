"""Reader p (Stripe, money and integration documents), 2026-12-24. Run once from tools/."""
import re
import ed
G = ed.G; SF = ed.SF
S = G + 'specifications-global/'; D = G + 'docs-platform/'; A = G + 'adr-global/'
def L(p, t=None): return f'[[[default:{p}' + (f'|{t}' if t else '') + f']]](C:/dev/project-library-global/{p}.md)'
F = lambda n, f='specification': L(f'shared-features/shared-f-{n}/{f}')
E = []
def e(p, o, n): E.append((p, o, n))

p = S + 'spec-accounting-implementation.md'
e(p, "4. Handle these events:\n", "4. Handle every event of " + L('docs-platform/stripe-config') + " section 4.1. Those that write the books:\n")
e(p, "| `checkout.session.completed`, `checkout.session.async_payment_succeeded` | Finalise the order or booking, issue the Paid Invoice |\n",
     "| `checkout.session.completed`, `checkout.session.async_payment_succeeded` | Finalise the order, booking or package, issue the Paid Invoice |\n| `invoice.paid` (Mybizz-Subs) | Record the period's charge and its payment |\n")
e(p, "| `charge.dispute.created` | Record the chargeback row and dispute fee |\n",
     "| `charge.dispute.created`, `charge.dispute.updated` | Keep the dispute row (f-036); record the chargeback row and dispute fee only when Stripe takes the funds |\n")
e(p, "| `kind` | `payment`, `refund` or `chargeback` |", "| `kind` | `payment`, `refund`, `chargeback` or `chargeback_reversal` |")
e(p, "| `method` | `stripe`, `direct_debit`, `bank_transfer` or `cash` |", "| `method` | `stripe`, `direct_debit`, `bank_transfer`, `cash` or `voucher` |")
e(p, "| `original_payment_id` | Set for a refund or chargeback |", "| `original_payment_id` | Set for a refund, chargeback or chargeback reversal |\n| `test_mode` | True when written while Stripe is in test mode (also on `invoice` and `credit_notes`) |")
e(p, "the Owner or Manager opens the issued invoice", "the Owner, Manager or Admin opens the issued invoice")
e(p, "settlement date, reference and actual `system_currency` amount, then", "settlement date, reference and, where known, the actual `system_currency` amount (else `awaiting_conversion`), then")
e(p, "Carry the invoice `exchange_rate` and the payment `actual_rate`. Honour", "Each package file holds the columns of " + F('035') + " section 1.4; the ledger CSV carries the invoice `exchange_rate` and the payment `actual_rate`. Honour")
e(p, "Trade tables (`bookings`, `sales_orders`, `customer_packages`) link up", "Trade tables (`bookings`, `sales_orders`) link up")
e(p, "whose `settlement_currency` equals `system_currency`", "whose `default_currency` equals `system_currency`")

p = S + 'spec-integration.md'
e(p, "3. **Response envelope** — all integration calls return `{'success': bool, 'data': ...}` or `{'success': bool, 'error': ...}`",
     "3. **Errors** — integration functions return the data and raise an exception on failure (" + L('specifications-global/spec-anvil-platform-standards') + " section 2)")
e(p, "- `from_email` — an address on the client's domain\n- `from_name` — sender display name\n",
     "- `default_from` — the sending address on the client's domain\n- `email_addresses.display_name` — sender display name\n")
e(p, "MX record on the client's domain → SES → the client's S3 prefix", "Domain mailboxes: MX record on the client's domain → SES. Forwarding: the client's own mailbox forwards to the inbound address. Then SES → the client's S3 prefix")
e(p, "Written on the client's domain at onboarding: MX `inbound-smtp.eu-west-1.amazonaws.com`; the three DKIM CNAME records; MAIL FROM `mail.{domain}` with MX `feedback-smtp.eu-west-1.amazonses.com`; SPF `v=spf1 include:amazonses.com ~all`; DMARC `v=DMARC1; p=quarantine; adkim=r; aspf=r`.",
     "Written on the client's domain at onboarding, by email mode (" + F('003') + " section 1.5). Both modes: the three DKIM CNAME records; MAIL FROM `mail.{domain}` with MX `feedback-smtp.eu-west-1.amazonses.com`; SPF `v=spf1 include:amazonses.com ~all` on `mail.{domain}` only, never on the root domain; DMARC `v=DMARC1; p=quarantine; adkim=r; aspf=r`, only where the domain has none. Domain mailboxes only, after the Owner's confirmation: MX `inbound-smtp.eu-west-1.amazonaws.com`.")
e(p, "| API timeout | Retry once, then fail booking gracefully |", "| API timeout | Retry with exponential backoff, at most 3 tries, then fail gracefully |")
e(p, "| Webhook signature failure | Return HTTP 400, log to `webhook_log` |", "| Webhook signature failure | Return HTTP 400, write `error_log`, no `webhook_log` row |")
e(p, "def create_payment(amount, currency, description, metadata) -> dict\ndef verify_payment(payment_id) -> dict\ndef refund_payment(payment_id, amount=None) -> dict\n```",
     "def start_checkout(record_type, record, lines, currency, expires_at)\ndef refund_payment(payment, amount, reason)\n```\n\nBoth are f-032's (" + F('032') + " sections 1.3 and 1.5); a payment is confirmed by the webhook.")
e(p, "the Owner or a Manager records a `bank_transfer`", "the Owner, a Manager or an Admin records a `bank_transfer`")
e(p, "`payment_config` holds only publishable keys; `email_config` holds only sender names and addresses.",
     "Neither `payment_config` (publishable key, Stripe status, bank details) nor `email_config` (mail settings) holds a secret.")

p = D + 'stripe-reference.md'
e(p, "3. `customer.subscription.created` and `invoice.paid`: the membership becomes `active`; the charge is written",
     "3. `checkout.session.completed` sets the membership's status ([[[mb-2-subs-project-library:features/mb-2-subs-f-051/specification]]](C:/dev/dev-mb-2-subs/mb-2-subs-project-library/features/mb-2-subs-f-051/specification.md) section 1.1 step 4). On `invoice.paid` the charge is written")
e(p, "2. Live key present and A-1 to A-7 pass in live mode; otherwise the switch is refused with the notice.\n3. Live webhook endpoint created if absent. Test records stay marked test and never enter live accounting.",
     "2. `Owner` enters the live restricted key and the live publishable key; the key is checked as 3.1 steps 2 and 3, and the live webhook endpoint is created if absent.\n3. A-1 to A-7 pass in live mode; otherwise the switch is refused with the notice. Test records stay marked test and never enter live accounting.\n4. A switch from Live to Test follows the same steps with the test keys.")
e(p, "These columns join the authoritative schema (" + L('docs-platform/authoritative-schema') + ").",
     "These columns are defined in the `schema.md` of f-032 (" + F('032', 'schema') + ") and f-004 (" + F('004', 'schema') + ").")
e(p, "| — | T-20, T-22 |", "| — | T-17, T-20 |")
e(p, "| FR-11 | 1 | R-10 | — | T-19 |", "| FR-11 | 1 | R-10 | — | T-18 |")

p = S + 'spec-stripe-payments-and-tax.md'
e(p, "| T-15 | Pay online for a booking plus a `physical` and a `digital` product |", "| T-15 | Counter order with a `service`, a `physical` and a `digital` line, paid by QR code |")
e(p, "| Membership `pending` until the mandate is confirmed, then `active` |",
     "| `config.membership_dd_access` `at_once`: membership `active` at once with `first_payment_clearing`; `on_clearing`: `pending` until the first payment clears, then `active` |")

p = D + 'stripe-config.md'
e(p, "value and control in Mybizz-CS and Mybizz-Ecom.", "value and control in Mybizz-Subs, Mybizz-CS and Mybizz-Ecom.")
e(p, "issue the Paid Invoice; mark a paid invoice paid |", "issue the Paid Invoice; mark a paid invoice paid; Mybizz-Subs: set the membership's status (f-051 specification 1.1) |")
e(p, "mark the payment failed or the session expired |", "mark the payment failed or the session expired; Mybizz-Subs: a failed Direct Debit first payment makes the membership `past_due` |")
e(p, "| Record the refund, issue a Credit Note, reverse the tax", "| Record the refund, issue a Credit Note only for a refund made outside Mybizz, reverse the tax")
e(p, "| Record the chargeback and dispute fee; alert the `Owner` with the evidence deadline |",
     "| Create the dispute row and alert the `Owner` and `Manager`s with the evidence deadline (f-036); record the chargeback and dispute fee only when Stripe takes the funds |")
e(p, "| `service` | `txcd_20030000` |", "| `service`, `package` | `txcd_20030000` |")
e(p, "| `physical`, shipped (Mybizz-Ecom) |", "| `physical`, shipped (Mybizz-Ecom, Mybizz-Subs) |")
e(p, "| Credit Note against an `App4`-recorded sale | `App4`: Tax Transaction reversal |",
     "| Credit Note against an `App4`-recorded sale | `App4`: Tax Transaction reversal |\n| Sale part-paid by a gift card | `App4`: Tax Calculation and Tax Transaction; Checkout automatic tax off |")
e(p, "Opens the Vault at the Stripe entry of the current mode (authenticator code on every Vault open)",
     "Opens the Vault at the Stripe entry of the current mode, or at a mode switch of the mode switched to (authenticator code on every Vault open)")

e(D + 'stripe-client-notices.md', "a `Client` sees in Mybizz-CS and Mybizz-Ecom.", "a `Client` sees in Mybizz-Subs, Mybizz-CS and Mybizz-Ecom.")
p = D + 'stripe-explainer.md'
e(p, "- Mybizz-CS and Mybizz-Ecom share one selling module", "- Mybizz-Subs, Mybizz-CS and Mybizz-Ecom share one selling module")
e(p, "- Posting goods to `Customers` is a Mybizz-Ecom feature.", "- Posting goods to `Customers` belongs to Mybizz-Ecom and Mybizz-Subs (subscription boxes).")
e(D + 'mybizz-stripe-research.md', "| Status | Research foundation — authoritative for subsequent ADRs, specifications and policies |",
     "| Status | Dated research foundation; where it differs from stripe-config, the decision records or the feature folders, those govern |")

p = S + 'spec-api-specification.md'
e(p, "Covers all HTTP endpoints exposed by client instances — webhook handlers and management endpoints.",
     "The rules for the HTTP endpoints exposed by client instances — webhook handlers and management endpoints. Each endpoint is designed in its own feature's specification.")
e(p, "(Stripe, Amazon SES through SNS)", "(Stripe f-032, Amazon SES through SNS f-018, Easyship f-042, SMSGate f-047)")
e(p, "| Signature validation | Reject invalid signatures with HTTP 400 |", "| Signature validation | Reject invalid signatures with HTTP 400 (Easyship and SMSGate: 401, f-042, f-047) |")
e(p, "| Reconciliation | A background task every 5 minutes retries orphaned (unprocessed) webhook rows |",
     "| Reconciliation | Every 5 minutes, unprocessed `webhook_log` rows are retried by their feature's task: `retry_stripe_events` (f-032), `retry_ses_events` (f-018), `retry_easyship_events` (f-042) |")
e(p, "| 403 | Authentication failed (invalid Bearer token) |", "| 401 | Authentication failed (missing or wrong Bearer token) |\n| 404 | Unknown management action |\n| 409 | Management action refused |")

e(SF + 'f-032/specification.md', "the tasks `mark_overdue_invoices` (hourly, once per local date) and `refresh_stripe_status` (daily).",
     "the tasks `mark_overdue_invoices` (hourly, once per local date), `refresh_stripe_status` (daily) and `retry_stripe_events` (every 5 minutes: processes unprocessed Stripe rows of `webhook_log`).")
e(SF + 'f-018/specification.md', "| `purge_trash_and_spam`, nightly | Scheduled task | 1.5 step 4 |",
     "| `purge_trash_and_spam`, nightly | Scheduled task | 1.5 step 4 |\n| `retry_ses_events`, every 5 minutes | Scheduled task | Processes unprocessed SES rows of `webhook_log` |")
e(SF + 'f-042/specification.md', "the task `check_tracking` (daily, 05:30 UTC).",
     "the tasks `check_tracking` (daily, 05:30 UTC) and `retry_easyship_events` (every 5 minutes: processes unprocessed Easyship rows of `webhook_log`).")

for name in ('adr-onboarding-finality', 'adr-onboarding-vs-settings-boundary', 'adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic'):
    q = A + name + '.md'
    s = open(q, encoding='utf-8').read()
    for m in re.finditer(r'`settlement_currency( == system_currency)?`', s):
        line = s[s.rfind('\n', 0, m.start()) + 1:s.find('\n', m.start())]
        e(q, line, line.replace('`settlement_currency', '`default_currency'))

ed.apply(E)

# two cut-off links in spec-integration section 10
q = S + 'spec-integration.md'
s = open(q, encoding='utf-8', newline='').read()
s, n = re.subn(r'\[\[\[default:specifications-global/spec-client-instance-hosting\\ \|$', L('specifications-global/spec-client-instance-hosting').replace('\\', '') + ' |', s, flags=re.M)
open(q, 'w', encoding='utf-8', newline='').write(s); print('links', n)
