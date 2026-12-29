---
title: "stripe-config"
updated: "2026-12-28"
doc-id: "mb-8c705cc6"
type: specification
tags: ["payments", "security"]
aliases: ["mb-8c705cc6"]
---

# Stripe Config

The single home of every Stripe setting, value and control in Mybizz-Subs, Mybizz-CS and Mybizz-Ecom. Every other document refers here for a value and never restates it. Mybizz Front Desk Assistant takes no payments and has no Stripe configuration.

## 1. Fixed platform settings

| Setting | Value | Authority |
|---|---|---|
| Online payment provider | Stripe, nothing else | [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) |
| Stripe account model | The `Client`'s own direct Stripe account; no Stripe Connect, no OAuth, no platform account | [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) |
| Integration library | Official `stripe` Python package, `stripe.StripeClient` per request; Anvil's Stripe service never used | [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) |
| Stripe API version | The Stripe API version current when App 2's Stripe integration is first built, pinned in code and on the webhook endpoint; changed only by the developer's decision | This document |
| `stripe` package version | The version current at the same first build, pinned in the server environment; changed only by the developer's decision | This document |
| Stripe Tax | Mandatory for every sale, online and offline | [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) |
| Stripe Tax plan | Stripe Tax Basic only; Mybizz does not offer, set up or rely on Stripe Tax Complete | [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) |
| Ways to pay | Online by Stripe Checkout; counter by QR code to Stripe Checkout; cash and bank transfer recorded by hand; Mybizz-Subs memberships also by Stripe Direct Debit through Stripe Billing | [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) |
| Not offered | Card readers (Stripe Terminal), Tap to Pay, Stripe bank transfers (customer balance), Payment Links, Stripe Adaptive Pricing; Stripe Billing outside Mybizz-Subs | [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md), [[[default:shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization]]](C:/dev/project-library-global/shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md) |

## 2. Client establishment zones

| Zone | Countries (ISO 3166-1 alpha-2) |
|---|---|
| United Kingdom | `GB` |
| European Union | `AT`, `BE`, `BG`, `HR`, `CY`, `CZ`, `DK`, `EE`, `FI`, `FR`, `DE`, `GR`, `HU`, `IE`, `IT`, `LV`, `LT`, `LU`, `MT`, `NL`, `PL`, `PT`, `RO`, `SK`, `SI`, `ES`, `SE` |
| United States | `US` |
| Canada | `CA` |

- A `Client`'s `tax_country` is one of these countries. The Stripe account `country` equals `tax_country`.

## 3. Credentials

### 3.1 Vault entries

| Vault name | Holds | Entered by |
|---|---|---|
| `stripe_secret_key_live` | Live restricted key, prefix `rk_live_` | `Owner`, fresh second factor |
| `stripe_secret_key_test` | Test restricted key, prefix `rk_test_` | `Owner`, fresh second factor |
| `stripe_webhook_secret_live` | Live webhook signing secret, prefix `whsec_` | `App4`, on live endpoint creation |
| `stripe_webhook_secret_test` | Test webhook signing secret, prefix `whsec_` | `App4`, on test endpoint creation |

- A key whose prefix is `sk_` is refused with notice N-03 ([[[default:docs-platform/stripe-client-notices]]](C:/dev/project-library-global/docs-platform/stripe-client-notices.md)).
- A key whose mode prefix does not match the entry (`rk_test_` in a live entry) is refused.

### 3.2 `payment_config` (non-secret)

| Column | Holds |
|---|---|
| `stripe_publishable_key` | Publishable key of the current mode |
| `test_mode` | True: test mode; False: live mode |

### 3.3 Restricted key permissions

The `Owner` creates the key in the Stripe Dashboard with exactly these permissions. Every other resource stays None.

| Stripe resource | Permission | Used for |
|---|---|---|
| Account (own account) | Read | Account status (section 5) |
| Checkout Sessions | Write | Online and QR payments |
| Charges | Read | Charge and fee details |
| Balance transactions | Read | Amount received, fee, actual rate |
| Refunds | Write | Refunds |
| Disputes | Write | Dispute evidence |
| Files | Write | Dispute evidence uploads (f-036) |
| Customers | Write | Customer on Checkout Sessions |
| Payouts | Read | Payout stamping |
| Webhook Endpoints | Write | Endpoint creation and removal |
| Tax Calculations and Tax Transactions | Write | Tax for offline sales; reversals |
| Tax Settings | Read | Stripe Tax status |
| Tax Registrations | Read | Registrations list |
| Products and Prices | Write | Mybizz-Subs only: membership plans |
| Subscriptions | Write | Mybizz-Subs only: memberships, with their subscription schedules for reduced first periods |
| Invoices | Read | Mybizz-Subs only: Stripe Billing invoices |
| Customer portal | Write | Mybizz-Subs only: card and Direct Debit updates, invoice history |

## 4. Webhooks

- **Endpoint path:** `[base_url]/_/api/webhooks/stripe`, one endpoint per mode, created by `App4` through the Stripe API.
- **Signature tolerance:** the Stripe library default of 5 minutes.

### 4.1 Events and actions

| Event | Action |
|---|---|
| `checkout.session.completed`, `checkout.session.async_payment_succeeded` | Finalise the booking, order or package; issue the Paid Invoice; mark a paid invoice paid; Mybizz-Subs: set the membership's status (f-051 specification 1.1) |
| `checkout.session.async_payment_failed`, `checkout.session.expired` | Release held stock; mark the payment failed or the session expired; Mybizz-Subs: a failed Direct Debit first payment makes the membership `past_due` |
| `payment_intent.succeeded` | Expand `latest_charge.balance_transaction`; record `system_amount`, `fee`, `actual_rate`; status `awaiting_conversion` when the balance is not in the system currency; where the charge has no balance transaction yet, `charge.updated` records them |
| `charge.updated` | Record `system_amount`, `fee`, `actual_rate` from the balance transaction where the payment does not yet hold them |
| `payment_intent.payment_failed` | Record the failure |
| `customer.subscription.created`, `customer.subscription.updated`, `customer.subscription.deleted` | Mybizz-Subs: update the membership's status and period; write a `membership_events` row |
| `invoice.paid`, `invoice.payment_failed`, `invoice.payment_action_required` | Mybizz-Subs: record the period's charge in `membership_charges` and the payment in the books; on failure, mark the membership `past_due` and send the card-update link; on action required, send the link to complete the payment |
| `charge.refunded` | Record the refund, issue a Credit Note only for a refund made outside Mybizz, reverse the tax where the sale was recorded by the Stripe Tax API |
| `charge.dispute.created` | Create the dispute row and alert the `Owner` and `Manager`s with the evidence deadline (f-036); record the chargeback, dispute fee and any response fee only when Stripe takes them |
| `charge.dispute.updated` | Refresh the dispute's status and deadline (f-036) |
| `charge.dispute.closed` | Won: record the reinstated funds. Lost: finalise the chargeback, issue a Credit Note, reverse the tax |
| `radar.early_fraud_warning.created` | Record the warning (f-036); email the `Owner` and `Manager`s and raise the alert; no money moves |
| `payout.paid`, `payout.failed` | Stamp `payout_id` on the settled payments |
| `account.updated` | Refresh account status (section 5) |
| `tax.settings.updated` | Refresh Stripe Tax status (section 5) |

## 5. Status derived from Stripe

| Status field | Source | Refreshed |
|---|---|---|
| `charges_enabled`, `payouts_enabled`, `details_submitted`, `country`, `default_currency`, `requirements.currently_due`, `requirements.disabled_reason` | Stripe account object | On key entry, on `account.updated`, on Settings open, daily |
| Stripe Tax status (`active` / `pending`), head office address | `GET /v1/tax/settings` | On key entry, on `tax.settings.updated`, on Settings open, daily |
| Registrations (`country`, state, `status`, `active_from`, `expires_at`) | `GET /v1/tax/registrations` | On Settings open, daily |
| Webhook endpoint status | `GET /v1/webhook_endpoints/{id}` | On Settings open, daily |

## 6. Online payment availability

Online and counter card payment is available only while every condition holds. Any failed condition stops card payment at once and shows its notice; cash and bank transfer stay available.

| # | Condition | Notice when failed |
|---|---|---|
| A-1 | A valid restricted key of the current mode is in the Vault | N-02 |
| A-2 | `charges_enabled` is true | N-04 |
| A-3 | Stripe account `country` equals `tax_country` | N-05 |
| A-4 | Stripe account `default_currency` equals `system_currency` | N-06 |
| A-5 | Stripe Tax status is `active` | N-07 |
| A-6 | The webhook endpoint of the current mode exists and is enabled | N-08 |
| A-7 | When onboarding recorded the business as tax-registered in `tax_country`, an `active` registration for `tax_country` exists | N-09 |

## 7. Tax

### 7.1 Default tax codes

| Item type | Default code | Stripe name |
|---|---|---|
| `service`, `package` | `txcd_20030000` | General - Services |
| `physical` | `txcd_99999999` | General - Tangible Goods |
| `digital` | `txcd_10000000` | General - Electronically Supplied Services |
| `shipping` | `txcd_92010001` | Shipping (f-042) |

The `Client` may set a more specific Stripe code per item ([[[default:shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item.md)).

### 7.2 Tax location per line

| Line | Tax location |
|---|---|
| `physical`, handed over at the counter or collected | Performance location: the `Client` address where the goods are taken |
| `physical`, shipped (Mybizz-Ecom, Mybizz-Subs) | `Customer` ship-to address |
| `service`, meeting type `at_business` | Performance location: the `Client`'s business address |
| `service`, other meeting types or no appointment | `Customer` billing address |
| `digital` | `Customer` billing address |

A performance location is passed only where the line's tax code permits one.

### 7.3 Recording in Stripe Tax

| Sale | Recorded by |
|---|---|
| Paid online or by QR code, with automatic tax | Stripe Checkout itself |
| Mybizz-Subs membership charge by Stripe Billing | Stripe Billing itself, with automatic tax |
| Invoice issued before payment (cash, bank transfer, later card) | `App4`: Tax Calculation and Tax Transaction at invoice issue; a later Checkout payment of that invoice has automatic tax off |
| Credit Note against an `App4`-recorded sale | `App4`: Tax Transaction reversal |
| Sale part-paid by a gift card | `App4`: Tax Calculation and Tax Transaction; Checkout automatic tax off |

### 7.4 Onboarding tax question

| Field | Values | Rule |
|---|---|---|
| `home_tax_registered` | `yes` / `no` | Asked once at onboarding. `yes`: onboarding finishes only when an `active` registration for `tax_country` exists in Stripe Tax. `no`: the `Owner` acknowledges notice N-10 and onboarding finishes; no tax is charged until a registration is added in Stripe |

## 8. Counter payments

| Setting | Value |
|---|---|
| QR code payment | Always available while section 6 holds |
| QR Checkout Session expiry | 31 minutes |
| Card readers | Not used |

## 9. Settings page controls (Payment Gateway tab)

Role: `Owner` only. Every action marked with a second factor asks for a fresh authenticator code.

### 9.1 Stripe account

| Control | Type | Source | Default | Enabled when | Result |
|---|---|---|---|---|---|
| Connection status | Read-only status | Section 6 | Not connected | Always shown | Shows Ready, Action needed or Not connected, with the failed condition's notice |
| Account details | Read-only list | Section 5 | Empty | Key entered | Shows account ID, country, default currency, charges and payouts enabled, outstanding requirements |
| Enter or replace key | Action button | `Owner` input in the Vault | None | Always | Opens the Vault at the Stripe entry of the current mode, or at a mode switch of the mode switched to (authenticator code on every Vault open); on return, checks prefix and mode, creates the webhook endpoint and refreshes status |
| Publishable key | Text field | `Owner` input | Empty | Always | Saved to `payment_config` |
| Re-check now | Action button | Stripe API | None | Key entered | Refreshes section 5 |
| Open Stripe Dashboard | Link | Fixed `https://dashboard.stripe.com` | None | Always | Opens Stripe in a new tab |
| Create a Stripe account | Link | Fixed `https://dashboard.stripe.com/register` | None | No key entered | Opens Stripe sign-up |
| Disconnect | Action button, second factor, confirmation | `Owner` | None | Key entered | Deletes the webhook endpoint, removes keys and secrets from the Vault, stops card payment, shows N-11 |

### 9.2 Payments

| Control | Type | Source | Default | Enabled when | Result |
|---|---|---|---|---|---|
| Mode | Switch: Test / Live, second factor | `payment_config.test_mode` | Test | Live allowed only when a live key passes section 6 | Shows N-15, then switches every Stripe call and webhook to that mode |
| Card payment status | Read-only status | Section 6 | Unavailable | Always shown | Available or Unavailable with the notice |

### 9.3 Tax

| Control | Type | Source | Default | Enabled when | Result |
|---|---|---|---|---|---|
| Stripe Tax status | Read-only status | Section 5 | Pending | Key entered | Shows Active or Pending with N-07 |
| Head office address | Read-only text | Section 5 | Empty | Key entered | Shown as Stripe holds it |
| Registrations | Read-only list | Section 5 | Empty | Key entered | Country, state, status, start and end dates |
| Home registration answer | Read-only text | `home_tax_registered` | From onboarding | Always | Shows the onboarding answer |
| Coverage warnings | Informational notice | Section 7 and Stripe Tax coverage | None | Always | N-12 for each item type sold where Stripe Tax calculates no tax, and for each zone with no active registration |
| Manage tax in Stripe | Link | Fixed `https://dashboard.stripe.com/tax` | None | Always | Opens Stripe Tax settings and registrations |
| Tax responsibility | Informational notice | Fixed text N-13 | Shown | Always | States that Mybizz works only with Stripe Tax Basic and that registration, returns and payment of tax are the `Client`'s own responsibility |

### 9.4 Selling destinations

| Control | Type | Source | Default | Enabled when | Result |
|---|---|---|---|---|---|
| Customer countries | Informational notice | Fixed rule | No country blocked | Always | States that every country may buy |
| Shipping countries (Mybizz-Ecom) | Existing zone settings | `sales_zones` | Home zone | Mybizz-Ecom | Physical goods ship only to active zones |
| Collection points | Existing location settings | `stock_locations.is_pickup_point` | None | Selling module applied | Addresses offered for collection |

No other Stripe control exists in Mybizz. Payment methods shown in Checkout are set by the `Client` in the Stripe Dashboard.

## 10. Environments

| Environment | Mode | Keys |
|---|---|---|
| App 1 (development) | Test | Mybizz's own test Stripe account |
| Demo apps | Test | Mybizz's own test Stripe account; live mode disabled |
| App 4 (client instance) | Test until the `Owner` switches to Live | The `Client`'s own keys |

## 11. Security values

| Rule | Value |
|---|---|
| Who sees and changes Stripe settings | `Owner` only |
| Fresh second factor | Key entry, key replacement, mode switch, disconnect |
| Logging | Keys and secrets never logged; every Stripe settings change written to `activity_log` with the `Owner` and time |
| Masking | A stored key shows as `***` and is never sent to the browser |
| Card data | Never handled by Mybizz; Stripe-hosted Checkout and the Stripe customer portal only |

## Links

- **Governs:** [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (Stripe only with Stripe Tax); [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) (the client's own account); [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) (which library); [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) (three ways to pay).
- **Uses:** [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (how the settings are used); [[[default:docs-platform/stripe-client-notices]]](C:/dev/project-library-global/docs-platform/stripe-client-notices.md) (notice texts); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (Vault entries); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the webhook endpoint).
- **Topics:** payments; security.
