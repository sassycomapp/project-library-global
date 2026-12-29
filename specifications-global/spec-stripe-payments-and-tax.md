---
title: "spec-stripe-payments-and-tax"
updated: "2026-12-28"
doc-id: "mb-6169d3d2"
type: specification
tags: ["payments", "testing"]
aliases: ["mb-6169d3d2"]
---

# Mybizz — Stripe Payments and Tax Specification

**Scope:** Mybizz-Subs, Mybizz-CS and Mybizz-Ecom. Mybizz Front Desk Assistant takes no payments.

**Authority:** values in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md); sequences in [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md); rules in [[[default:policy-global/pol-stripe-payments-and-tax]]](C:/dev/project-library-global/policy-global/pol-stripe-payments-and-tax.md).

---

## 1. Functional requirements

| Id | Requirement |
|---|---|
| FR-01 | All Stripe calls use the official `stripe` Python package with the restricted key from the Vault. Anvil's Stripe service is absent from `anvil.yaml`. |
| FR-02 | The `Client` connects its own Stripe account by entering a restricted key. No OAuth, Connect or in-app Stripe sign-up exists; Settings links to Stripe sign-up. |
| FR-03 | Key entry accepts only restricted keys whose mode matches the entry, with a fresh second factor, and stores them only in the Vault. |
| FR-04 | Account, Stripe Tax and webhook status are read from Stripe and shown read-only. Card payment is available only while conditions A-1 to A-7 hold. |
| FR-05 | Onboarding asks whether the business is tax-registered in `tax_country` and applies the onboarding tax rule. |
| FR-06 | Each instance creates, verifies and uses its own webhook endpoint per mode; events and actions follow [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 4.1. |
| FR-07 | Every service, package, product and line carries an item type and a tax code; the default code follows the item type. |
| FR-08 | Each Stripe line and Tax Calculation carries the tax location of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.2. |
| FR-09 | Every sale is recorded in Stripe Tax exactly once, by the route of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.3; refunds and Credit Notes reverse it. |
| FR-10 | Counter card payment is offered by QR code to Stripe Checkout. Card readers are not used. |
| FR-11 | Cash and bank transfer are recorded by team members; the invoice shows the `Client`'s own bank details. |
| FR-12 | Settings states that Mybizz works only with Stripe Tax Basic, and that tax registration, returns and payment are the `Client`'s own responsibility. |
| FR-13 | Settings warns where Stripe Tax calculates no tax for an item type the `Client` sells, or where the `Client` has no registration. No `Customer` country is blocked. |
| FR-14 | Test and live modes are fully separate; switching to live needs a fresh second factor and passing A-1 to A-7 in live mode. |
| FR-15 | Disconnect removes the webhook endpoints and Vault entries and stops card payment, keeping all records. |

## 2. Non-functional requirements

| Id | Requirement |
|---|---|
| NFR-01 | Keys and secrets are never logged, returned to the browser or held in module state. |
| NFR-02 | Webhook handlers return within 5 seconds and process in a background task ([[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md)). |
| NFR-03 | Stripe status refreshes at least daily. |
| NFR-04 | Every Stripe settings change is in `activity_log`. |
| NFR-05 | Every notice exists in the five languages. |

## 3. Acceptance tests

All run in Stripe test mode with a Mybizz test account.

| Id | Test | Pass when |
|---|---|---|
| T-01 | Search App 2 for `anvil.stripe` and `stripe.checkout` imports and the Stripe service in `anvil.yaml` | None found |
| T-02 | Open Payment Gateway with no key | N-01 and the Stripe sign-up link show; no Connect button exists |
| T-03 | Enter an `sk_test_` key, then an `rk_live_` key into the test entry | Both refused with N-03 and the mode message |
| T-04 | Enter a valid restricted test key | Account details show; webhook endpoint created; status Ready |
| T-05 | Use a key missing Checkout Sessions permission | N-02 names the resource |
| T-06 | Use an account whose Stripe Tax head office is missing | A-5 fails; N-07; Checkout refused |
| T-07 | Open Payment Gateway as a Manager | Tab not available |
| T-08 | Replace the key without a fresh second factor | Refused |
| T-09 | Inspect the browser data of Payment Gateway | No key or secret present |
| T-10 | Sell a `service` item to a digital-only country | N-12 shows for that item type |
| T-11 | Send a webhook with a wrong signature | HTTP 400, no `webhook_log` row, `error_log` entry |
| T-12 | Send the same valid event twice | Processed once |
| T-13 | Trigger `account.updated` with `charges_enabled` false | Card payment Unavailable; `Owner` notified |
| T-14 | Trigger `tax.settings.updated` | Tax status refreshed |
| T-15 | Counter order with a `service`, a `physical` and a `digital` line, paid by QR code | One Checkout Session, three tax codes, tax per line |
| T-16 | Check the Stripe Tax transaction of T-15 | One transaction; codes `txcd_20030000`, `txcd_99999999`, `txcd_10000000` or the item's own |
| T-17 | Pay for an `at_business` service | Performance location is the business address |
| T-18 | Issue an invoice paid later in cash | Tax transaction created at issue; payment recorded by hand |
| T-19 | Pay the T-18-type invoice by card instead | Checkout automatic tax off; no second tax transaction |
| T-20 | Counter sale by QR code | QR shows; payment on a phone completes the order; lines and stock `handed_over` |
| T-21 | Let a QR session expire | Stock released; order unpaid |
| T-22 | Mybizz-Subs: join a plan on Stripe Checkout in subscription mode | Membership `active`; tax recorded once by Stripe Billing; the charge in `membership_charges` and the books |
| T-23 | Mybizz-Subs: a renewal payment fails | Membership `past_due`; card-update link sent; access paused after the grace period |
| T-24 | Mybizz-Subs: join with Bacs Direct Debit in test mode | `config.membership_dd_access` `at_once`: membership `active` at once with `first_payment_clearing`; `on_clearing`: `pending` until the first payment clears, then `active` |
| T-25 | Refund a Checkout sale | Credit Note issued; Stripe records the tax refund |
| T-26 | Refund an invoice sale | Credit Note; Tax Transaction reversal created |
| T-27 | Create a test dispute | Chargeback recorded; `Owner` alerted with the deadline |
| T-28 | Onboarding answer `yes` with no registration in Stripe | Onboarding cannot finish; N-09 |
| T-29 | Onboarding answer `no` | N-10 acknowledged and recorded; onboarding finishes |
| T-30 | Switch to Live with failing live conditions | Refused with the failing notice |
| T-31 | Rotate the key | New key verified before the old one is replaced |
| T-32 | Disconnect | Endpoints deleted, Vault entries removed, card payment off, records kept, N-11 |

## Links

- **Governs:** [[[default:policy-global/pol-stripe-payments-and-tax]]](C:/dev/project-library-global/policy-global/pol-stripe-payments-and-tax.md) (rules).
- **Uses:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (values); [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (sequences); [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) (webhook endpoints).
- **Topics:** payments; testing.
