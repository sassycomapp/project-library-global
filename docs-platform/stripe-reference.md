---
title: "stripe-reference"
updated: "2026-12-28"
doc-id: "mb-29eb542f"
type: specification
tags: ["payments", "security"]
aliases: ["mb-29eb542f"]
---

# Stripe Reference

How, where and when the Stripe implementation works in Mybizz-CS, Mybizz-Subs and Mybizz-Ecom. Values come from [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md); requirements and tests from [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md); verified behaviour from [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md).

## 1. Architecture

- Each `App4` instance is a separate Stripe API client of the `Client`'s own Stripe account. No Mybizz component holds a Stripe account, key or webhook shared between `Clients`.
- All Stripe code is server code in App 2, in the payments service package. Client code never calls Stripe and never receives a key.
- Card and bank details are entered only on Stripe-hosted Checkout pages and the Stripe customer portal.

| Capability | Provided by | Status |
|---|---|---|
| HTTP endpoint for webhooks, raw body as `anvil.Media` | Anvil (`@anvil.server.http_endpoint`, `anvil.server.request.body`) | Confirmed in Anvil documentation |
| Background tasks for webhook processing and daily refresh | Anvil | Confirmed; used under [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) |
| Official `stripe` package in the server environment | Anvil App Server Python environment | Confirmed in Anvil documentation |
| Encrypted credential storage | Mybizz Vault | Built by Mybizz ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md)) |
| Stripe Checkout, Tax, Billing (Mybizz-Subs), Refunds, Webhook Endpoints | Stripe API through the `stripe` package | Built by Mybizz |
| Anvil Stripe service (`anvil.stripe`, `stripe.checkout`) | Not used | Uses Stripe Connect ([[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md)) |

## 2. Data

### 2.1 Ownership

| Data | Owner | Mybizz holds |
|---|---|---|
| Stripe account, verification, payout bank account | Stripe and the `Client` | Derived status only |
| Payment methods offered in Checkout | `Client` in the Stripe Dashboard | Nothing |
| Stripe Tax settings and registrations | `Client` in Stripe | Derived status only |
| Restricted keys, webhook secrets | `Client` | Encrypted in the Vault |
| Catalogue, tax codes, item types, prices | Mybizz (`Client`'s instance) | Authoritative |
| Orders, invoices, payments, Credit Notes | Mybizz | Authoritative, with Stripe ids for reconciliation |
| Charges, refunds, disputes, payouts | Stripe | Ids and recorded amounts |

### 2.2 Schema additions required

These columns are defined in the `{folder}-schema.md` of f-032 ([[[default:shared-features/shared-f-032/shared-f-032-schema]]](C:/dev/project-library-global/shared-features/shared-f-032/shared-f-032-schema.md)) and f-004 ([[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md)). Each is derived from Stripe unless marked.

| Table | Column | Type | Notes |
|---|---|---|---|
| `payment_config` | `stripe_account_id` | string | `acct_…` |
| `payment_config` | `stripe_account_country` | string | ISO 3166-1 alpha-2 |
| `payment_config` | `stripe_default_currency` | string | ISO 4217, lower case as Stripe returns it |
| `payment_config` | `stripe_charges_enabled` | bool | |
| `payment_config` | `stripe_payouts_enabled` | bool | |
| `payment_config` | `stripe_requirements_due` | simpleObject | List of requirement codes |
| `payment_config` | `stripe_tax_status` | string | `active` / `pending` |
| `payment_config` | `stripe_tax_registrations` | simpleObject | List of `{country, state, status, active_from, expires_at}` |
| `payment_config` | `stripe_webhook_endpoint_id` | string | Of the current mode |
| `payment_config` | `card_payment_available` | bool | Result of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) section 6 |
| `payment_config` | `card_payment_failed_condition` | string | First failed condition, `A-1` to `A-7` |
| `payment_config` | `stripe_status_checked_at` | datetime | |
| `payment_config` | `stripe_status_error` | string | Last Stripe API error |
| `business_profile` | `home_tax_registered` | string | `yes` / `no`; set at onboarding (Mybizz-owned) |
| `vault` | names | — | `stripe_secret_key_live`, `stripe_secret_key_test`, `stripe_webhook_secret_live`, `stripe_webhook_secret_test` replace `stripe_secret_key` and `stripe_webhook_secret` |
| `payments` | `method` | string | `stripe` for Checkout; adds `direct_debit` for Mybizz-Subs memberships |

## 3. Sequences

### 3.1 Connect

1. `Owner` opens Settings → Payment Gateway, enters a restricted key with a fresh second factor.
2. Server checks the prefix and mode ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 3.1) and saves the key to the Vault.
3. Server retrieves the account object; a permission error is shown as N-02 with the missing resource.
4. Server creates the webhook endpoint (`POST /v1/webhook_endpoints`, `url`, `enabled_events` from [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 4.1, `api_version` pinned) and saves the returned `secret` to the Vault.
5. Server reads Tax settings and registrations, stores section 2.2 status, evaluates availability conditions A-1 to A-7, and writes `activity_log`.

### 3.2 Status refresh

- Triggers: `account.updated`, `tax.settings.updated`, Settings opened, Re-check now, daily background task.
- Each refresh re-evaluates A-1 to A-7. A change from available to unavailable sends the `Owner` a notification with the failed condition's notice.

### 3.3 Online payment (Checkout)

1. The booking, order, package or invoice exists in Mybizz with its lines, item types and tax codes.
2. Customer country is confirmed and locked ([[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md)).
3. Server creates a Checkout Session (`ui_mode=embedded_page`, mounted on the instance's own page, [[[default:shared-features/shared-f-032/specification]]](C:/dev/project-library-global/shared-features/shared-f-032/specification.md) 1.3): `mode=payment`, `line_items[].price_data` with `currency`, `unit_amount` in minor units (a line with a discount share is sent at its amount after the discount: `unit_amount` = the line total after its discount share (in the line's own tax behaviour, f-033) ÷ quantity where that divides exactly, otherwise one item named "{name} × {quantity}" at the line total after its discount share (in the line's own tax behaviour, f-033), so Stripe Tax works on the amounts Mybizz invoices), `product_data.name`, `product_data.tax_code`, `tax_behavior`; `automatic_tax[enabled]=true`; performance location per [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.2; `billing_address_collection=required`; `customer_email` or `customer`; `metadata` holding the Mybizz record id; `return_url`.
4. Stock for physical lines is held (`stock_reservations` `held`, `expires_at` = session expiry).
5. `checkout.session.completed` finalises the record and issues the Paid Invoice ([[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md)).

### 3.4 Counter sale by QR code

1. Team member builds the order at the counter screen and chooses Card by QR.
2. Server creates a Checkout Session as 3.3 but hosted (no `ui_mode=embedded_page`; `success_url` and `cancel_url` in place of `return_url`), with every physical line handed over at the counter, `expires_at` 31 minutes, and returns the session `url`.
3. The screen shows the `url` as a QR code. The `Customer` pays on the `Customer`'s own phone.
4. `checkout.session.completed` marks the order paid, lines `handed_over`, stock `handed_over` movements, and issues the Paid Invoice. The counter screen polls the order status and shows Paid.

### 3.5 Mybizz-Subs membership by Stripe Billing

1. Plan on sale: server creates the plan's Product and Price in Stripe (`POST /v1/products`, `POST /v1/prices` with the plan's interval, `tax_behavior` and tax code); a price change creates a new Price.
2. Joining: server creates a Checkout Session in subscription mode with automatic tax on, card and, where the plan allows it, the Direct Debit method of the `Client`'s country (Bacs, SEPA, ACH or pre-authorised debit); a free first period is `trial_end`, and a reduced first period is a Subscription Schedule created after Checkout.
3. `checkout.session.completed` sets the membership's status ([[[mb-2-subs-project-library:features/mb-2-subs-f-051/specification]]](C:/dev/dev-mb-2-subs/mb-2-subs-project-library/features/mb-2-subs-f-051/specification.md) section 1.1 step 4). On `invoice.paid` the charge is written to `membership_charges` with Stripe's invoice number, and the payment to `payments`. Stripe Billing has recorded the tax.
4. `invoice.payment_failed`: the membership becomes `past_due` and the member receives the card-update link; Stripe retries the payment.
5. Card updates and Direct Debit changes: the member uses the Stripe customer portal, opened from the Mybizz customer portal (`POST /v1/billing_portal/sessions`), configured for payment methods and invoice history only. Cancellation and plan changes are made in the Mybizz customer portal, which sets the subscription's `cancel_at` from the plan's notice and minimum term.
6. `customer.subscription.updated` and `customer.subscription.deleted`: the membership's plan, period or status follows, with a `membership_events` row.

### 3.6 Invoice issued before payment

1. At issue: server creates a Tax Calculation for the invoice lines and the `Customer` address, then a Tax Transaction (`reference` = invoice number).
2. The invoice shows the `Client`'s bank details for transfer and a Pay by card link.
3. Pay by card: Checkout Session with `automatic_tax[enabled]=false` and the invoice total, so the tax is not recorded twice.
4. Cash or bank transfer: a team member records the payment (`payments.method` `cash` / `bank_transfer`).

### 3.7 Refund

1. Team member issues a Credit Note and refund.
2. Stripe payment: `POST /v1/refunds` against the PaymentIntent. Manual payment: recorded by hand.
3. Sale recorded by Checkout with automatic tax: Stripe records the refund in Stripe Tax. Sale recorded by `App4`: server creates a Tax Transaction reversal (`mode=full` or `mode=partial`).

### 3.8 Mode switch

1. `Owner` switches Test → Live with a fresh second factor.
2. `Owner` enters the live restricted key and the live publishable key; the key is checked as 3.1 steps 2 and 3, and the live webhook endpoint is created if absent.
3. A-1 to A-7 pass in live mode; otherwise the switch is refused with the notice. Test records stay marked test and never enter live accounting.
4. A switch from Live to Test follows the same steps with the test keys.

### 3.9 Key rotation and disconnect

- Rotation: `Owner` enters a new key; server verifies it (3.1 steps 2–3) before replacing the Vault entry; the old key is revoked by the `Owner` in Stripe.
- Disconnect: server deletes the webhook endpoints with the current key, removes Vault entries, sets `card_payment_available` false and writes `activity_log`; records are kept.

## 4. Error handling

| Error | Handling |
|---|---|
| Stripe `AuthenticationError` | A-1 fails; N-02; `error_log`; `Owner` notified |
| Stripe `PermissionError` | N-02 naming the resource; `error_log` |
| Card declined (Checkout) | Shown by Stripe Checkout; `Customer` retries |
| Membership payment failed | `past_due`; card-update link sent to the member |
| API timeout or rate limit | Retry with exponential backoff, at most 3 tries ([[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md)); then the action fails with a message |
| Webhook signature invalid | HTTP 400, no `webhook_log` row, `error_log` entry ([[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md)) |
| Tax Calculation fails (Stripe Tax `pending`) | Sale blocked by A-5 |
| Checkout Session expired | Stock released; order stays unpaid |

## 5. Security

- Keys and secrets only in the Vault ([[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md)), read at call time, never logged, never sent to the browser.
- Restricted keys only, with the permissions of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 3.3.
- Webhooks verified before any write, deduplicated by `event.id` ([[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md)).
- Amounts always computed on the server from Mybizz records ([[[default:security-global/threat-models/sec-payment-manipulation]]](C:/dev/project-library-global/security-global/threat-models/sec-payment-manipulation.md)).
- Stripe settings `Owner` only, fresh second factor for changes, every change in `activity_log`.
- Payment card scope stays SAQ A: card data never reaches `App4` ([[[default:security-global/cloud/sec-payment-gateway-trust-boundary]]](C:/dev/project-library-global/security-global/cloud/sec-payment-gateway-trust-boundary.md)).

## 6. Implementation order

| Phase | Work | Needs | Done when |
|---|---|---|---|
| 1 | Schema additions (2.2) in the schema | This document | Schema committed |
| 2 | Vault entries, connect sequence 3.1, status refresh 3.2 | Phase 1 | T-01 to T-06 pass in test mode |
| 3 | Settings Payment Gateway tab ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 9) | Phase 2 | T-07 to T-10 pass |
| 4 | Webhook endpoint, verification, event handlers | Phase 2 | T-11 to T-14 pass |
| 5 | Online Checkout 3.3 and invoice payment 3.6 | Phases 3–4 | T-15 to T-19 pass |
| 6 | Counter sale by QR 3.4 | Phase 5 and the selling module | T-20 to T-21 pass |
| 7 | Mybizz-Subs membership by Stripe Billing 3.5 | Phase 5 | T-22 to T-24 pass in test mode |
| 8 | Refunds and disputes 3.7 | Phase 5 | T-25 to T-27 pass |
| 9 | Onboarding tax question ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.4) | Phase 2 | T-28 to T-29 pass |
| 10 | Mode switch, rotation, disconnect 3.8–3.9 | Phases 2–4 | T-30 to T-32 pass |
| 11 | Notices in the five languages through the phrase files ([[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md)) | Phases 3–10 | Every notice key has five translations |
| 12 | Unverified items of [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md) section 3 checked in test mode | Phase 2 | Each item moved to verified or the design adjusted |

Each application that takes payments builds this in its own App 1, from this design.

## 7. Traceability

| Finding | Decision | Requirement | Config | Policy | Notice | Test |
|---|---|---|---|---|---|---|
| Anvil Stripe service is Connect | [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) | FR-01 | 1 | R-01 | — | T-01 |
| OAuth linking is Connect | [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) | FR-02 | 3 | R-02 | N-01 | T-02 |
| Restricted keys | [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) | FR-03 | 3.1, 3.3 | R-03 | N-03 | T-03 |
| Account status via API | [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) | FR-04 | 5, 6 | R-04 | N-04, N-05, N-06 | T-04 to T-06 |
| Zero tax without registration | Onboarding tax rule | FR-05 | 6 A-7, 7.4 | R-06 | N-09, N-10 | T-28, T-29 |
| Tax settings must be active | [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) | FR-04 | 6 A-5 | R-05 | N-07 | T-06 |
| Webhooks per instance | [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) | FR-06 | 4 | R-07 | N-08 | T-11 to T-14 |
| Services are not digital | [[[default:shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item.md) | FR-07 | 7.1 | R-08 | N-12 | T-15, T-16 |
| Tax location of goods taken in person | [[[default:shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item.md) | FR-08 | 7.2 | R-08 | — | T-17, T-20 |
| Offline sales in Stripe Tax | [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) | FR-09 | 7.3 | R-09 | — | T-18, T-19 |
| Tap to Pay needs a native app | [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) | FR-10 | 8 | R-10 | — | T-20 to T-24 |
| Stripe bank transfers differ by zone | [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) | FR-11 | 1 | R-10 | — | T-18 |
| Tax Basic does not register or file | [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) | FR-12 | 9.3 | R-11 | N-13 | T-10 |
| Payment coverage is not tax coverage | [[[default:shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item.md) | FR-13 | 9.3, 9.4 | R-12 | N-12 | T-10 |

## Links

- **Governs:** [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md) (requirements and tests); [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (keys only in the Vault); [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (amounts and repeat events); [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) (which library).
- **Uses:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (values); [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md) (verified behaviour); [[[default:shared-features/shared-f-032/shared-f-032-schema]]](C:/dev/project-library-global/shared-features/shared-f-032/shared-f-032-schema.md) (payment columns); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (settings columns); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (webhook endpoint); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (processing events); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (daily status refresh); [[[default:anvil-docs/server/custom-packages/packages]]](C:/dev/project-library-global/anvil-docs/server/custom-packages/packages.md) (the stripe package).
- **Topics:** payments; security.
