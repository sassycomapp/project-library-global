---
title: "p-specs-stripe"
updated: "2026-12-28"
doc-id: "mb-94bd6d4b"
type: record
aliases: ["mb-94bd6d4b"]
---

# Findings: Stripe and integration documents

Paths are under `C:\dev\project-library-global\`. No finding is a question of INTENT; all are technical.

## High

### spec-accounting-implementation: webhook event table is a short, incomplete list
- Kind: missing
- Severity: high
- Evidence: `specifications-global/spec-accounting-implementation.md:228-237` "Handle these events:" lists `checkout.session.completed`, `async_payment_succeeded`, `payment_intent.succeeded`, `charge.refunded`, `charge.dispute.created`, `charge.dispute.closed`, `payout.*`. `docs-platform/stripe-config.md:90-103` also has `async_payment_failed`, `checkout.session.expired`, `payment_intent.payment_failed`, `customer.subscription.*`, `invoice.*`, `charge.dispute.updated`, `radar.early_fraud_warning.created`, `account.updated`, `tax.settings.updated`. `shared-f-036/specification.md:14` and `mb-2-subs-f-051/specification.md:30-33` handle them.
- Which side is right: stripe-config 4.1 (single home; `adr-monetary-precision...` decision 2 names it canonical).
- Smallest correction: replace "4. Handle these events:" and the table with "4. Handle the events of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) section 4.1."

### spec-integration: DNS section writes the MX record for every client
- Kind: contradiction
- Severity: high
- Evidence: `specifications-global/spec-integration.md:83` "Written on the client's domain at onboarding: MX `inbound-smtp.eu-west-1.amazonaws.com`; ... SPF ...; DMARC ..." and `:57` "MX record on the client's domain → SES". `shared-f-003/specification.md:69` "Forwarding: the sending records ... MX is not touched ... SPF goes on the MAIL FROM domain `mail.{domain}` only ... DMARC is written only where the domain has no DMARC record".
- Which side is right: f-003 (and f-018 1.1 step 3, decision 16). Following the spec moves all of a forwarding client's email away from its mailbox.
- Smallest correction: replace the text of 2.7 with "Written at onboarding by email mode, as [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) section 1.5 step 2 sets out; MX to Amazon SES only for domain mailboxes, after the Owner's confirmation." In 2.3 "MX record on the client's domain → SES" → "Domain mailboxes: MX record on the client's domain → SES; forwarding mode: the client's mailbox forwards to the inbound address; then SES".

### stripe-reference 3.5 and spec-stripe T-24: wrong moment a Direct Debit member becomes active
- Kind: contradiction
- Severity: high
- Evidence: `docs-platform/stripe-reference.md:97` "`customer.subscription.created` and `invoice.paid`: the membership becomes `active`". `specifications-global/spec-stripe-payments-and-tax.md:74` "Membership `pending` until the mandate is confirmed, then `active`". `mb-2-subs-f-051/specification.md:21-23`: on `checkout.session.completed`, Direct Debit is `active` at once with `first_payment_clearing` (default `at_once`), or stays `pending` until the payment clears (`on_clearing`).
- Which side is right: f-051 (decision 37).
- Smallest correction: reference: "3. `customer.subscription.created` and `invoice.paid`: the membership becomes `active`; the charge is written" → "3. `checkout.session.completed` sets the membership's status (mb-2-subs-f-051 specification 1.1 step 4); on `invoice.paid` the charge is written". T-24 pass text → "`membership_dd_access` `at_once`: `active` at once with `first_payment_clearing`; `on_clearing`: `pending` until the first payment clears, then `active`".

### stripe-reference 3.8: the switch to Live can never pass
- Kind: contradiction
- Severity: high
- Evidence: `docs-platform/stripe-reference.md:118-119` "2. Live key present and A-1 to A-7 pass in live mode; otherwise the switch is refused ... 3. Live webhook endpoint created if absent." `stripe-config.md` A-6 (section 6): "The webhook endpoint of the current mode exists and is enabled". `stripe-config.md:186` creates an endpoint only for the "current mode" key entry, so no live endpoint exists at step 2. Also `stripe-config.md` 3.2 and `shared-f-032/schema.md:16` hold one publishable key "of the current mode", and 3.8 never asks for the live one (embedded Checkout would use the test key).
- Which side is right: A-6; the order of 3.8 is wrong.
- Smallest correction: "2. Live key present and A-1 to A-7 pass ... 3. Live webhook endpoint created if absent." → "2. The live publishable key is entered and the live webhook endpoint is created if absent. 3. A-1 to A-7 pass in live mode; otherwise the switch is refused with the notice. Test records stay marked test and never enter live accounting."

## Medium

### stripe-config 4.1: membership actions on Checkout events missing
- Kind: missing
- Severity: medium
- Evidence: `stripe-config.md:90-91` "Finalise the booking, order or package"; "Release held stock; mark the payment failed or the session expired". `mb-2-subs-f-051/specification.md:21-25`: `checkout.session.completed` activates the membership; `async_payment_succeeded` clears `first_payment_clearing`; `async_payment_failed` makes it `past_due`.
- Which side is right: f-051.
- Smallest correction: row 90 add "; Mybizz-Subs: set the membership's status (f-051 specification 1.1)"; row 91 add "; Mybizz-Subs: a failed Direct Debit first payment makes the membership `past_due`".

### stripe-config 4.1 (and spec-accounting 8): dispute.created books a chargeback even for an inquiry
- Kind: contradiction
- Severity: medium
- Evidence: `stripe-config.md:97` "Record the chargeback and dispute fee; alert the `Owner`"; `spec-accounting-implementation.md:235` same. `shared-f-036/specification.md:28` the chargeback is recorded "When Stripe takes the funds"; `:15` "the Owner and Managers are emailed"; scope rule 2: an inquiry takes no money.
- Which side is right: f-036.
- Smallest correction: "Record the chargeback and dispute fee; alert the `Owner` with the evidence deadline" → "Create the dispute row and alert the `Owner` and `Manager`s with the deadline (f-036); record the chargeback and fee only when Stripe takes the funds".

### stripe-config and stripe-client-notices: scope leaves out Mybizz-Subs
- Kind: wrong
- Severity: medium
- Evidence: `stripe-config.md:9` "every Stripe setting, value and control in Mybizz-CS and Mybizz-Ecom"; `stripe-client-notices.md:9` "every Stripe notice a `Client` sees in Mybizz-CS and Mybizz-Ecom". Register: f-032, f-033, f-036 are used by mb-2-subs; `spec-stripe-payments-and-tax.md:9` includes Mybizz-Subs.
- Which side is right: the register.
- Smallest correction: both: "Mybizz-CS and Mybizz-Ecom" → "Mybizz-Subs, Mybizz-CS and Mybizz-Ecom".

### stripe-explainer 6 and stripe-config 7.2: shipping shown as Mybizz-Ecom only; selling module without Mybizz-Subs
- Kind: wrong
- Severity: medium
- Evidence: `stripe-explainer.md:45-46` "Mybizz-CS and Mybizz-Ecom share one selling module"; "Posting goods to `Customers` is a Mybizz-Ecom feature." `stripe-config.md:146` "`physical`, shipped (Mybizz-Ecom)". Register f-038 to f-041 and f-042.1/.2 include mb-2-subs; `adr-shared-selling-module` decision 2; decision 8.
- Which side is right: register and decision 8.
- Smallest correction: ":45 "Mybizz-CS and Mybizz-Ecom share" → "Mybizz-Subs, Mybizz-CS and Mybizz-Ecom share"; :46 "is a Mybizz-Ecom feature" → "belongs to Mybizz-Ecom and Mybizz-Subs (subscription boxes)"; config "(Mybizz-Ecom)" → "(Mybizz-Ecom, Mybizz-Subs)".

### spec-stripe T-15: test cannot be performed
- Kind: wrong
- Severity: medium
- Evidence: `spec-stripe-payments-and-tax.md:65` "Pay online for a booking plus a `physical` and a `digital` product | One Checkout Session". A booking has its own Checkout Session (`shared-f-031/specification.md:30`); Buy now sells one product variant (`shared-f-040/specification.md:22-23`); only Mybizz-Ecom has a cart and it has no bookings. A team counter order can hold a service beside products (`shared-f-040` 1.1 step 2, 1.3 step 2).
- Which side is right: the features.
- Smallest correction: "Pay online for a booking plus a `physical` and a `digital` product" → "Counter order with a `service`, a `physical` and a `digital` line, paid by QR code".

### spec-integration: email_config columns that do not exist
- Kind: wrong
- Severity: medium
- Evidence: `spec-integration.md:38-40` "(in `email_config` table): `from_email` ... `from_name`"; `:154` "`payment_config` holds only publishable keys; `email_config` holds only sender names and addresses." `email_config` has `default_from`, `reply_to`, mode and DNS check columns; sender names are `email_addresses.display_name`; `payment_config` also holds status and `bank_details` (`shared-f-032/schema.md:13-35`).
- Which side is right: the schema.
- Smallest correction: the two bullets → "- `default_from`: the sending address on the client's domain (team sends use the chosen `email_addresses` row, f-018 1.3 step 3)". Line 154 second sentence → "Neither `payment_config` nor `email_config` holds a secret."

### spec-integration 5: service functions that no feature has
- Kind: contradiction
- Severity: medium
- Evidence: `spec-integration.md:133-139` "Every online payment goes through one service interface": `create_payment(amount, ...)`, `verify_payment(payment_id)`, `refund_payment(payment_id, amount=None)`. `shared-f-032/specification.md:39,55,85`: `start_checkout(record_type, record, lines, currency, expires_at)`, `refund_payment(payment, amount, reason)`; no create or verify function.
- Which side is right: f-032.
- Smallest correction: replace the code block with "The interface is f-032's `start_checkout` and `refund_payment` ([[[default:shared-features/shared-f-032/specification]]](C:/dev/project-library-global/shared-features/shared-f-032/specification.md) sections 1.3 and 1.5)."

### spec-integration 1: response envelope contradicts the server function standard
- Kind: contradiction
- Severity: medium
- Evidence: `spec-integration.md:18` "all integration calls return `{'success': bool, ...}`". `spec-anvil-platform-standards.md:23` and `spec-api-specification.md:83` "return the data itself and raise an exception on failure".
- Which side is right: the platform standard.
- Smallest correction: line 18 → "3. **Errors**: integration functions return the data and raise on failure ([[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) section 2)".

### spec-integration 3.4: bad-signature logging and retry count
- Kind: contradiction
- Severity: medium
- Evidence: `spec-integration.md:121` "Webhook signature failure | Return HTTP 400, log to `webhook_log`" against `spec-api-specification.md:68` "no `webhook_log` row and an `error_log` entry" (also reference section 4, test T-11). `spec-integration.md:119` "Retry once" against `stripe-reference.md:134` "at most 3 tries (spec-integration)".
- Which side is right: spec-api and T-11; the reference's 3 tries matches the other integration retry rule (2.2).
- Smallest correction: "log to `webhook_log`" → "log to `error_log`, no `webhook_log` row"; "Retry once, then fail booking gracefully" → "At most 3 tries with exponential backoff, then fail gracefully".

### spec-accounting 7.3 and spec-integration 5: who records an offline payment
- Kind: contradiction
- Severity: medium
- Evidence: `spec-accounting-implementation.md:215` "the Owner or Manager ... records ... actual `system_currency` amount"; `spec-integration.md:144` "the Owner or a Manager records". `shared-f-032/specification.md:48` "(Owner, Manager, Admin)"; the system amount may be left empty (`awaiting_conversion`).
- Which side is right: f-032.
- Smallest correction: "Owner or Manager" → "Owner, Manager or Admin" in both; in 7.3 "and actual `system_currency` amount" → "and, where known, the `system_currency` amount (else `awaiting_conversion`)".

### spec-accounting 2.2: payment kinds, methods and test flag missing
- Kind: missing
- Severity: medium
- Evidence: `spec-accounting-implementation.md:118-119` kind "`payment`, `refund` or `chargeback`"; method without `voucher`. `shared-f-032/schema.md:146,149` adds `chargeback_reversal` and `voucher`; `:46,109,161` `test_mode` on invoice, credit note and payment is absent from 2.2.
- Which side is right: the f-032 schema.
- Smallest correction: add `chargeback_reversal` to `kind`, `voucher` to `method`; add under 2.2 "All columns are those of [[[default:shared-features/shared-f-032/shared-f-032-schema]]](C:/dev/project-library-global/shared-features/shared-f-032/shared-f-032-schema.md); this section states rules only."

### spec-api 6: wrong status code for a bad management token
- Kind: contradiction
- Severity: medium
- Evidence: `spec-api-specification.md:103` "403 | Authentication failed (invalid Bearer token)". `shared-f-012/specification.md:14-15` returns 401; also 404 (unknown action) and 409 (refused).
- Which side is right: f-012.
- Smallest correction: the 403 row → "401 | Authentication failed (missing or wrong Bearer token)", "404 | Unknown action", "409 | Action refused".

### spec-api 1 and 2.4: claims all endpoints but omits several
- Kind: missing
- Severity: medium
- Evidence: `spec-api-specification.md:8` "Covers all HTTP endpoints"; `:18` webhooks are "Stripe, Amazon SES through SNS"; `:66` "Reject invalid signatures with HTTP 400". Missing: `/_/api/webhooks/easyship` (`shared-f-042/specification.md:29`, rejects with 401), `/_/api/sms` (`shared-f-047/specification.md:25`, 401), the Google watch endpoint (`shared-f-031/specification.md:118`).
- Which side is right: the feature folders.
- Smallest correction: line 8 "Covers all HTTP endpoints exposed by client instances" → "Covers the Stripe, SES and management endpoints; every other endpoint is in its own feature's specification (f-031, f-042, f-047)"; line 66 add "(Easyship and SMSGate: 401, f-042, f-047)".

### spec-api 2.4: reconciliation task that no feature builds
- Kind: missing
- Severity: medium
- Evidence: `spec-api-specification.md:71` "A background task every 5 minutes retries orphaned (unprocessed) webhook rows". `shared-f-032/specification.md:85` lists its tasks as `mark_overdue_invoices` and `refresh_stripe_status` only; f-018, f-042 and f-047 name none either.
- Which side is right: the spec's need is real (Stripe does not resend an event already answered 200); the task has no owner or name.
- Smallest correction: in f-032 specification line 85 add "`retry_webhooks` (every 5 minutes, spec-api-specification 2.4)".

### mybizz-stripe-research: claims to be authoritative
- Kind: contradiction
- Severity: medium
- Evidence: `docs-platform/mybizz-stripe-research.md:15` "Research foundation — authoritative for subsequent ADRs, specifications and policies". It states for example `:232` webhook path `/_/api/stripe/webhook`, `:1113` payment methods "Can enable/disable in app", `:1245` Anvil's native payment integration is useful. `stripe-config.md` sections 4 and 9.4 and `adr-stripe-official-python-library...` say otherwise; `stripe-learnings` section 2 covers only some points.
- Which side is right: stripe-config and the ADRs.
- Smallest correction: line 15 value → "Dated research; not authoritative. stripe-config, the ADRs and the feature folders govern."

## Low

### spec-accounting 14.1: customer_packages does not link to the ledger
- Kind: wrong
- Severity: low
- Evidence: `spec-accounting-implementation.md:280` "Trade tables (`bookings`, `sales_orders`, `customer_packages`) link up to `invoice`, `payments` and `credit_notes`". `customer_packages` has only `order_id` and `order_item_id`.
- Which side is right: the schema (and section 2.1 of the same document).
- Smallest correction: "(`bookings`, `sales_orders`, `customer_packages`)" → "(`bookings`, `sales_orders`)".

### spec-accounting 10.2: field that does not exist
- Kind: wrong
- Severity: low
- Evidence: `spec-accounting-implementation.md:252` "whose `settlement_currency` equals `system_currency`". `stripe-config.md` A-4 and `payment_config.stripe_default_currency` use `default_currency`.
- Which side is right: stripe-config.
- Smallest correction: "`settlement_currency`" → "`default_currency`".

### spec-accounting 11.2: export contents differ from f-035
- Kind: contradiction
- Severity: low
- Evidence: `spec-accounting-implementation.md:261` "Carry the invoice `exchange_rate` and the payment `actual_rate`. Honour Wave's native invoice conversion convention". `shared-f-035/specification.md:37-38,82`: package files fill only the listed columns, money is written in the system currency; rates are in the ledger CSV only.
- Which side is right: f-035.
- Smallest correction: replace those two sentences with "Columns and rates are as [[[default:shared-features/shared-f-035/specification]]](C:/dev/project-library-global/shared-features/shared-f-035/specification.md) section 1.4."

### stripe-config 4.1: charge.refunded can issue a second Credit Note
- Kind: contradiction
- Severity: low
- Evidence: `stripe-config.md:96` "Record the refund, issue a Credit Note". `shared-f-032/specification.md:55` `refund_payment` issues the Credit Note first; "`charge.refunded` completes the Stripe side".
- Which side is right: f-032.
- Smallest correction: "issue a Credit Note" → "issue a Credit Note only for a refund made outside Mybizz".

### stripe-config 7.1 and 7.3: package default and voucher route missing
- Kind: missing
- Severity: low
- Evidence: `stripe-config.md:132-137` no `package` row; `shared-f-032/schema.md:88` "`package` taking the `service` code". `stripe-config.md:157` says Checkout records online sales; `shared-f-032/specification.md:39` a sale part-paid by a voucher has automatic tax off and is recorded by the instance.
- Which side is right: f-032.
- Smallest correction: row 134 "`service`" → "`service`, `package`"; add to 7.3 "Sale part-paid by a gift card | `App4`: Tax Calculation and Tax Transaction; Checkout automatic tax off".

### stripe-reference 2.2: points to the wrong schema home
- Kind: broken-reference
- Severity: low
- Evidence: `stripe-reference.md:42` "These columns join the authoritative schema". `authoritative-schema.md:10` holds only tables no feature owns; these columns are in f-032 and f-004 `schema.md`.
- Which side is right: authoritative-schema.
- Smallest correction: the sentence → "These columns are defined in the `schema.md` of f-032 (`payment_config`, `payments`) and f-004 (`business_profile`)."

### stripe-reference 7: wrong test numbers in traceability
- Kind: wrong
- Severity: low
- Evidence: `stripe-reference.md:179` tax location "T-20, T-22" (T-22 is a membership join; T-17 tests performance location); `:182` bank transfers "T-19" (the hand-recorded payment test is T-18).
- Which side is right: the test table in spec-stripe.
- Smallest correction: "T-20, T-22" → "T-17, T-20"; "T-19" → "T-18".

### spec-integration 10: two cut-off links
- Kind: broken-reference
- Severity: low
- Evidence: `spec-integration.md:205-206` both rows end "[[[default:specifications-global/spec-client-instance-hosting\ |".
- Which side is right: technical; the target file is `specifications-global/spec-client-instance-hosting.md`.
- Smallest correction: both cells → "[[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)".

## Documents read in full

| Document | Findings |
|---|---|
| [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) | 6 (some shared) |
| [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) | 4 |
| [[[default:docs-platform/stripe-explainer]]](C:/dev/project-library-global/docs-platform/stripe-explainer.md) | 1 |
| [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md) | clean |
| [[[default:docs-platform/stripe-client-notices]]](C:/dev/project-library-global/docs-platform/stripe-client-notices.md) | 1 (shared) |
| [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md) | 2 |
| [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md) | 7 (some shared) |
| [[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md) | 7 (some shared) |
| [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) | 3 |
| [[[default:docs-platform/mybizz-stripe-research]]](C:/dev/project-library-global/docs-platform/mybizz-stripe-research.md) | 1 |

Not verified: Stripe's own behaviour (for example which restricted-key permissions a call needs); no outside lookup was made.
