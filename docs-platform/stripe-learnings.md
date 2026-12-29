---
title: "stripe-learnings"
updated: "2026-12-28"
doc-id: "mb-6bc3fcf3"
type: specification
tags: ["payments", "outside services"]
aliases: ["mb-6bc3fcf3"]
---

# Stripe Learnings

Verified knowledge about the Stripe implementation in Mybizz `App4` instances. Each entry states its evidence. Section 3 holds items not yet verified; an item moves to section 1 only when tested.

## 1. Verified learnings

### 1.1 Anvil

1. **Anvil's built-in Stripe service is Stripe Connect.** The App Server runtime (`anvil/dispatcher/native_rpc_handlers/stripe.clj`) sets `StripeAccount` to the `stripe_user_id` stored in `anvil.yaml` and authenticates with Anvil's platform secret key from runtime configuration. Anvil's public documentation does not state this. The service is not used ([[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md)).
2. **Anvil's built-in service has no tax, refund or webhook features.** It offers charges (`stripe.checkout.charge`), customers and subscriptions only.
3. **Official `stripe` package.** Anvil documents the official package for the Python 3.10 server environment. Anvil's examples store the secret key in App Secrets. Mybizz stores it in the Vault instead ([[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md)).
4. **Raw webhook body.** In an HTTP endpoint, `anvil.server.request.body` is an `anvil.Media` object. `get_bytes()` returns the unmodified body needed for signature verification. `body_json` is a parsed copy and must not be used for verification.

### 1.2 Stripe accounts and keys

1. **Restricted keys.** Restricted keys start with `rk_`. Permissions are set per resource as None, Read or Write, and Write includes Read. A full-access key (`sk_`) cannot be scoped down later. Stripe recommends the fewest permissions an integration needs and one key per use.
2. **Live keys are shown once.** A live-mode secret or restricted key cannot be viewed again in the Dashboard without rotating it.
3. **Account status fields.** The account object includes `charges_enabled`, `payouts_enabled`, `details_submitted`, `country`, `default_currency` and `requirements` (`currently_due`, `past_due`, `disabled_reason`).
4. **Webhook endpoints by API.** `POST /v1/webhook_endpoints` takes `url` and `enabled_events` and returns the endpoint with its `secret` (`whsec_`).
5. **Signature verification.** Verification needs the raw body and the `Stripe-Signature` header (`t=` timestamp, `v1=` signatures). Official libraries apply a default tolerance of 5 minutes.
6. **OAuth account linking is Stripe Connect.** Stripe's OAuth flow needs a Connect platform `client_id`. Stripe no longer recommends it even for new Connect platforms. The only non-Connect route to another account's data is a Stripe App, which gives read-only access. No application can create or link a `Client`'s Stripe account without Connect.

### 1.3 Stripe Tax

1. **No registration means zero tax, not an error.** Stripe calculates tax only where the account has an active registration. Elsewhere the calculation returns zero tax and the payment proceeds.
2. **Creating a registration object does not register with the authority.** A Stripe Tax registration records an existing registration only.
3. **Registration status values:** `active`, `scheduled`, `expired`. Listed by `GET /v1/tax/registrations`.
4. **Tax settings status values:** `active` (ready for calculation) and `pending` (a required setting such as head office address is missing, and calculations fail). Read by `GET /v1/tax/settings`. The settings also hold `defaults.tax_code`, `defaults.tax_behavior` and `head_office`. An `active` status does not mean registrations exist.
5. **Head office address** defaults to the Stripe account's business address.
6. **Tax codes (verbatim from Stripe's list):**
   - `txcd_20030000` "General - Services".
   - `txcd_99999999` "General - Tangible Goods".
   - `txcd_10000000` "General - Electronically Supplied Services" (category: digital products).
   - `txcd_00000000` "Nontaxable".
7. **Preset tax code.** When no tax code is passed, Stripe uses the account's preset code ([[[default:shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item.md)).
8. **Tax behaviour.** A price's `tax_behavior` (`inclusive` or `exclusive`) cannot be changed once set.
9. **Goods collected in person and in-person services.** The tax location is a performance location (a tax location of type `performance`) passed per line item, where the tax code permits one. Digital product codes cannot carry a performance location. A card payment taken in person does not by itself make the store the tax location.
10. **Digital-only countries.** In countries marked "Digital products", Stripe calculates tax only for digital product codes.

### 1.4 Stripe Tax plans (United Kingdom pricing page)

Mybizz works only with Stripe Tax Basic. The Tax Complete and partner facts below are kept as research; Mybizz does not offer, set up or rely on them.

1. **Tax Basic:**
   - No-code use (Checkout, Billing, Invoicing, Payment Links): 0.5% per transaction where the account is registered to collect tax.
   - API use: 40p per transaction including 10 calculation calls, then 4p per further calculation call.
   - No recurring fee.
2. **Tax Complete:**
   - From £70 per month. Tiers: £70, £340, £800 and £1,200 per month, each a 1-year contract.
   - The £70 tier allows 2 registrations a year, 200 transactions a month, 2,000 calculation calls a month and 4 filings a year.
   - Extra fees apply for registrations and filings outside the US and above plan limits.
3. **Filing by Stripe itself:** United States, Ireland (non-Union OSS) and Canada (simplified federal GST/HST).
4. **Filing partners:**
   - Taxually, Marosa and Hands-off Sales Tax.
   - Tax Complete includes filing credits towards TaxJar and Taxually. Marosa and Hands-off Sales Tax are priced separately.
   - "Register for me" does not prepare returns or remit tax.
5. **Taxually:**
   - Taxually is a separate Stripe app. The `Client` installs it, accepts Taxually's terms, creates a Taxually account and supplies business documents.
   - In some regions, Taxually registrations require a Stripe Tax subscription.
   - Approved registrations sync to Stripe Tax automatically.

## 2. Research document points that do not apply to Mybizz

These points in [[[default:docs-platform/mybizz-stripe-research]]](C:/dev/project-library-global/docs-platform/mybizz-stripe-research.md) do not apply to Mybizz.

1. **Sections 8.1, 8.3, 9.1 and 9.4 (Anvil Stripe service settings page as the connection method):** that method is Stripe Connect through Anvil's platform and is not used.
2. **Sections 8.3, 9.3 and 17.1 (secret key in Anvil App Secrets or an instance secrets manager):** the key is held in the Vault.
3. **Sections 6.4 and 10.3 (no calculation without registration):** Stripe returns zero tax without an error, so the gap is silent unless Settings warns the `Client`.
4. **Stripe Tax Complete, partner filing services and Stripe Terminal card readers:** Mybizz works only with Stripe Tax Basic and uses no card readers.

## 3. Unverified items

1. **Retrieving the account's own object.** The documented endpoint is `GET /v1/accounts/{id}`. Retrieving the account's own object with its own restricted key (`GET /v1/account`) is to be confirmed in Stripe test mode, together with the restricted-key permission it needs.
2. **Webhook secret after creation.** Stripe's webhooks page shows the signing secret can be revealed later in the Dashboard. `App4` stores it at creation regardless.
3. **Other general digital codes.** Stripe's tax code list was read verbatim only in part. More specific digital codes (downloadable goods, software) exist and are chosen by the `Client` per item.

## 4. Sources

All sources were read on 10 December 2026.

| Source | Use |
|---|---|
| Anvil App Server runtime `stripe.clj` (local copy in `anvil-docs/integrations/stripe`) | Connect behaviour of the built-in service |
| https://anvil.works/docs/integrations/stripe/raw-api-tokens | Official package, key storage example |
| Anvil documentation, Creating HTTP endpoints (local copy in `anvil-docs`) | `request.body` as Media |
| https://docs.stripe.com/keys | Restricted keys |
| https://docs.stripe.com/api/accounts/retrieve | Account status fields |
| https://docs.stripe.com/api/webhook_endpoints/create | Endpoint creation, secret |
| https://docs.stripe.com/webhooks | Signature verification |
| https://docs.stripe.com/connect/oauth-reference | OAuth linking is Connect |
| https://docs.stripe.com/connect/oauth-standard-accounts | OAuth not recommended for new platforms |
| https://docs.stripe.com/tax/set-up | Tax settings, head office |
| https://docs.stripe.com/api/tax/settings | Settings status and fields |
| https://docs.stripe.com/api/tax/registrations | Registration status and fields |
| https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior | Zero tax without registration, tax behaviour |
| https://docs.stripe.com/tax/tax-codes | Tax code names |
| https://docs.stripe.com/tax/calculating | Performance locations |
| https://docs.stripe.com/tax/optional-tax-location/integration-guide | Collection and in-person rules |
| https://stripe.com/gb/tax/pricing | Tax Basic and Tax Complete prices |
| https://docs.stripe.com/tax/use-taxually-to-register | Taxually onboarding |
| https://docs.stripe.com/tax/filing | Filing by Stripe and partners |

## Links

- **Governs:** [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) (which library); [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (where keys live).
- **Uses:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (current settings); [[[default:docs-platform/mybizz-stripe-research]]](C:/dev/project-library-global/docs-platform/mybizz-stripe-research.md) (the research these entries test); [[[default:anvil-docs/integrations/stripe/_index]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/_index.md) (Anvil's Stripe integration); [[[default:anvil-docs/server/custom-packages/packages]]](C:/dev/project-library-global/anvil-docs/server/custom-packages/packages.md) (installing the stripe package).
- **Topics:** payments; outside services.
