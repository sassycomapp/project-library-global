---
title: "mybizz-stripe-research"
doc-id: "mb-8389f251"
updated: "2026-12-28"
type: specification
tags: ["payments", "outside services"]
aliases: ["mb-8389f251"]
---
# mybizz-stripe-research.md

## 1. Document control and research date

| Item | Detail |
|---|---|
| Document title | Mybizz Stripe Operations Research |
| Document ID | MYBIZZ-RESEARCH-STRIPE-001 |
| Version | 1.0 |
| Status | Dated research foundation; where it differs from stripe-config, the decision records or the feature folders, those govern |
| Research date | 10 December 2026 |
| Research cut-off | Official sources accessed on 10 December 2026 |
| Prepared for | Mybizz Project Development Lifecycle Framework (PDLF) |
| Scope | Stripe Payments, Stripe Tax Basic, Stripe Tax Complete, Anvil.works integration, geographical coverage, pricing, currencies, security and implementation implications |
| Explicit exclusion | Stripe Connect and all connected-account or platform models |

> **Currency of information.** Stripe changes product availability, pricing and documentation frequently. Every material statement below is tied to a source accessed on 10 December 2026. Pricing and country coverage must be re-verified before contracts, client notices or implementation specifications are finalised.

---

## 2. Executive summary

Mybizz is a platform for independent online businesses. Each Client has a separate Mybizz application instance, a separate database, separate Hetzner infrastructure, a separate Stripe account and separate Stripe credentials. Mybizz is not multi-tenant, does not operate a shared Stripe account and does not use Stripe Connect.

The proposed compulsory stack is technically viable in principle:

- **Stripe Payments** can be used by businesses established in the United States, United Kingdom, Canada and every EU member state.
- **Stripe Tax Basic** can calculate and collect sales tax, VAT and GST in more than 100 countries, but only where the Client has an active tax registration in the relevant jurisdiction.
- Each Client's independent Mybizz instance can connect directly to that Client's own Stripe account using the Client's own API keys and webhook endpoint.
- Anvil.works provides a built-in Stripe service for payments and subscriptions, plus access to Stripe's official Python API for capabilities the built-in service does not expose.

The principal architectural findings are:

1. **Tax Basic is not a complete compliance service.** It calculates and collects tax; it does not register the Client, prepare returns, file returns or remit tax. A Client who is not registered with the relevant tax authority cannot have tax calculated or collected there by Stripe.
2. **Stripe Tax Complete is optional and is not available in every region.** It adds registration and filing services, but it is a one-year contract, has tier limits and does not cover every jurisdiction or every obligation.
3. **Anvil's built-in Stripe integration does not provide a full Stripe-hosted onboarding or OAuth account-connection workflow.** Each Mybizz instance must be configured with the Client's own Stripe keys. If Mybizz wants in-app Stripe registration, hosted KYC or automatic account linking, that is custom development or a manual Client process, not native Anvil functionality.
4. **Anvil does not provide a native Tax Basic or Tax Complete configuration layer.** Tax settings, registrations and product tax codes are configured in the Client's Stripe Dashboard or through direct Stripe API calls.
5. **One settlement currency per Client is supported, subject to the Client's Stripe account country and bank account.** Stripe can accept more than 135 presentment currencies and converts incoming funds to the account's default settlement currency unless multi-currency settlement is enabled. Multi-currency settlement is available only in selected countries and requires a matching local bank account.
6. **Services must not be treated as equivalent to digital products.** Stripe Tax supports 700+ product and service tax codes, but country coverage distinguishes "All PTCs" from "Digital products" only. Digital-only jurisdictions restrict calculation to digital product tax codes. Whether a particular service is covered in a particular country requires transaction-level verification.

**Critical flags for Mybizz:**

- Compulsory Tax Basic does not, by itself, make a Client tax-compliant. Registration, filing and remittance remain the Client's responsibility unless the Client independently buys Tax Complete.
- Tax Complete is not universally available, is contractually binding for one year and has registration and filing allowances that can be exceeded.
- Each independent Mybizz instance needs its own Stripe keys, webhook endpoint and webhook secret. There is no shared credential model.
- If a Client is established outside Stripe's supported countries, the compulsory Payments architecture cannot be delivered for that Client.
- If a Client's system currency is not a supported settlement currency for that Client's Stripe account and bank, the one-settlement-currency model cannot be delivered without conversion or a different account arrangement.

None of these findings makes the architecture impossible for Clients in the four target zones. They do impose mandatory Client onboarding, registration and configuration responsibilities.

---

## 3. Mybizz architecture and research scope

### 3.1 Mandatory architecture

Each Client operates a completely separate Mybizz installation:

| Component | Client A | Client B |
|---|---|---|
| Mybizz application | Mybizz App A | Mybizz App B |
| Database | Database A | Database B |
| Hosting | Hetzner environment A | Hetzner environment B |
| Stripe account | Stripe Account A | Stripe Account B |
| Stripe credentials | Client A's credentials | Client B's credentials |
| Transactions | Client A only | Client B only |
| Tax registrations | Client A only | Client B only |

There is no shared application instance, shared database, shared Stripe account, shared credential store or shared transaction data. No Client can access another Client's Stripe account, configuration or tax information.

### 3.2 Consequences of the architecture

- Every Mybizz instance is a separate Stripe API client.
- Every instance has its own publishable key, secret key, webhook endpoint and webhook signing secret.
- Every instance has its own test-mode and live-mode configuration.
- Every instance stores only its own Client's Stripe account identifier and credentials.
- Account disconnection, credential rotation and webhook changes are per-Client operations.
- There is no platform-level Stripe account, no platform liability shift and no connected-account hierarchy.

### 3.3 Explicit exclusion: Stripe Connect

Stripe Connect is outside the scope of this research and the Mybizz solution.

- Mybizz must not use connected accounts.
- Mybizz must not use a platform account to route or control Client funds.
- Mybizz must not introduce Connect onboarding, connected-account dashboards or platform-controlled payouts.
- The intended relationship is direct: Client's Mybizz instance to Client's own Stripe account.

If a future requirement appears to need Connect, it must be documented as a potential architectural incompatibility rather than silently introduced.

---

## 4. Stripe product overview

| Product | Role for Mybizz | Compulsory? | Who holds the account? | Who pays Stripe? |
|---|---|---|---|---|
| Stripe Payments | Card and local payment acceptance, payouts, refunds, disputes | Yes | Each Client | Each Client, from its own Stripe balance |
| Stripe Tax Basic | Tax calculation, collection, monitoring and reports | Yes | Each Client | Each Client, pay-as-you-go |
| Stripe Tax Complete | Tax Basic plus registration and filing services, subject to eligibility | No | Each Client | Each Client, subscription plus overages |
| Stripe Connect | Platform/connected-account model | No — excluded | Not applicable | Not applicable |
| Taxually | International registration and filing partner used through Stripe | Only where Client chooses Tax Complete or a partner service | Client creates a Taxually account when required | Client, through Stripe fees or partner pricing |
| TaxJar | US filing partner used through Stripe | Only where Client chooses Tax Complete or US filing | TaxJar account is created through Stripe for filing | Client, through Stripe Tax Complete entitlements or overages |

Stripe Payments and Stripe Tax are separate products. A Client can accept a payment in a country where Stripe Tax cannot calculate tax. Payment acceptance coverage must never be read as tax coverage.

---

## 5. Stripe Payments

### 5.1 What Stripe Payments provides

Stripe Payments provides:

- Card payments and selected local payment methods.
- Payment authorisation and capture.
- Refunds and partial refunds.
- Dispute and chargeback handling.
- Payouts to the Client's bank account.
- Payment lifecycle events and webhooks.
- APIs, client libraries and hosted payment surfaces such as Checkout and Payment Links.
- Fraud controls through Stripe Radar and related risk features.

### 5.2 Account requirements

A Client must:

1. Create a Stripe account in a supported country.
2. Verify the business and its beneficial owners under Stripe's KYC requirements.
3. Provide business name, address, website, support details and statement descriptor.
4. Add a supported bank account for payouts.
5. Complete any product-specific activation requirements.
6. Accept Stripe's services agreement and applicable product terms.

Stripe states that after a live account is activated, the business origin country cannot be changed. A different country requires a new account.

### 5.3 Supported establishment countries

Stripe is available to businesses in 46 countries and regions. The four Mybizz target zones are supported:

| Zone | Supported? | Detail |
|---|---|---|
| United States | Yes | Direct Stripe availability |
| United Kingdom | Yes | Direct Stripe availability |
| European Union | Yes | All 27 EU member states appear on Stripe's global availability list |
| Canada | Yes | Direct Stripe availability |

EU member states supported for Stripe account establishment: Austria, Belgium, Bulgaria, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain and Sweden.

### 5.4 Payment methods

Stripe supports cards (Visa, Mastercard, American Express, Discover, JCB, Diners Club, China UnionPay and debit cards) and a large range of local payment methods. The exact local methods available depend on:

- The Client's Stripe account country.
- The customer's location.
- The transaction currency.
- The Client's chosen integration and payment method configuration.

Mybizz should not promise a specific local payment method until it has been enabled and tested in the Client's own Stripe account.

### 5.5 Currencies: presentment, settlement and integration

Stripe distinguishes three currency concepts:

| Concept | Meaning |
|---|---|
| Presentment currency | The currency in which the customer is charged |
| Settlement currency | The currency the Client's bank account accepts |
| Integration currency | The currency set on a Stripe Price or PaymentIntent; also the currency Stripe Tax uses in tax reports |

Stripe can charge customers in more than 135 currencies. If the charge currency differs from the settlement currency, Stripe converts the funds to the settlement currency, subject to conversion fees and exchange-rate arrangements.

### 5.6 Settlement and payouts

- Stripe automatically converts incoming funds into the account's default settlement currency.
- Multi-currency settlement lets an account accrue balances and receive payouts in up to 18 supported currencies.
- Multi-currency settlement is available only in AE, AU, CH, EU, GB, HK, LI, NO, SG and US.
- To receive a payout in an additional settlement currency, the Client must add a separate bank account in that currency.
- A Client cannot disable the default settlement currency.
- Payout timing depends on the account's payout schedule and the minimum payout amount for the currency.

### 5.7 Fees

Stripe Payments fees are charged to the Client's own Stripe account. Fees vary by:

- Client country.
- Payment method.
- Domestic versus international card.
- Currency conversion.
- Manually entered card status.
- Premium or commercial card status.

Indicative standard online card pricing verified on 10 December 2026:

| Market | Standard domestic online card fee | Notes |
|---|---|---|
| United States | 2.9% + $0.30 per successful transaction | International cards and currency conversion add extra fees |
| United Kingdom | 1.5% + £0.20 for standard UK cards | Premium UK cards and EU/non-EU cards have higher rates |
| Canada | 2.9% + C$0.30 per successful transaction | USD-presented charges may use US$0.30 |
| EU | Country-specific | Must be checked on the Client's country pricing page |

Anvil does not add a fee on top of Stripe's transaction fee.

### 5.8 Refunds, disputes and chargebacks

- Refunds can be full or partial and are subject to Stripe's refund rules and the original payment method.
- Disputes and chargebacks follow card-network rules.
- The Client is responsible for evidence submission and dispute outcomes.
- Stripe may charge dispute fees depending on the account country and payment method.
- Tax fees are not refunded merely because a payment is refunded or disputed; the initial tax calculation fee can still apply.

### 5.9 Authorisation, capture and failure handling

Stripe supports authorisation and capture workflows through the Payment Intents API and related payment APIs. The Mybizz implementation must decide, per payment flow, whether to:

- Authorise and capture immediately.
- Authorise now and capture later.
- Cancel an uncaptured authorisation.
- Retry a failed payment.
- Handle authentication steps such as 3D Secure.

Failures must be handled explicitly. Anvil's simplified `stripe.checkout.charge` raises an exception when a payment fails or the customer cancels, and Mybizz must catch and record those outcomes.

### 5.10 Webhooks and API capabilities

Stripe sends event notifications through webhooks. For an independent Mybizz instance, the webhook endpoint must be unique to that instance, for example:

`https://client-a.mybizz.example/_/api/stripe/webhook`

The instance must verify the Stripe signature using its own webhook signing secret. Events that matter to Mybizz include payment success, payment failure, refund, dispute, subscription changes and tax-relevant events.

The Stripe API also provides direct access to Payment Intents, Checkout Sessions, Customers, Subscriptions, Invoices, Refunds, Disputes, Tax Calculations, Tax Transactions, Tax Registrations and Reports.

### 5.11 Security requirements

- Secret API keys must never be placed in client-side code.
- Secret keys should be stored in a secrets vault, not in source code.
- Restricted API keys should be used where possible.
- Webhook signatures must be verified.
- Two-factor authentication should be enabled on Stripe accounts.
- Test and live keys must be kept separate.
- Key rotation and revocation must be documented per Client.

### 5.12 Restricted and prohibited businesses

Stripe maintains restricted-business and prohibited-business lists. Mybizz must not assume that a business is eligible merely because it is established in a supported country. Each Client must complete Stripe's onboarding and business verification. Mybizz should include an eligibility checkpoint before a Client is allowed to activate payments.

### 5.13 Geographical limitations

- The Client's establishment country must be on Stripe's supported-country list.
- The customer can generally pay from many countries, but individual payment methods and currencies vary.
- Some countries have foreign-exchange controls and restricted remittance channels.
- Payment acceptance in a country does not imply tax calculation support in that country.

---

## 6. Stripe Tax Basic

### 6.1 Definition

Stripe Tax Basic is the pay-as-you-go tax calculation and collection plan. It is the compulsory tax product for Mybizz Clients.

### 6.2 What Tax Basic includes

- Tax obligation monitoring and alerts.
- Tax calculation on 700+ product and service types.
- Tax collection in more than 100 countries.
- Sales tax, VAT and GST calculation.
- Product tax codes and tax behaviour configuration.
- Customer-location determination using addresses and other transaction data.
- Tax reporting and CSV export.
- Reverse-charge and exempt-customer handling.
- Localised tax details and tax ID format validation.
- Support for advanced calculation features such as override rules, ship-from addresses and zero-tax rates.

### 6.3 What Tax Basic does not include

Tax Basic does **not** include:

- Registering the Client with tax authorities.
- Preparing tax returns.
- Filing tax returns.
- Remitting collected tax to authorities.
- Fiscal representation.
- Tax advice.
- A guarantee that the Client is compliant.

Stripe's own documentation separates the compliance cycle into four steps:

1. Understand where tax must be collected.
2. Register for tax.
3. Calculate and collect tax.
4. File and remit tax.

Tax Basic addresses step 3. It supports monitoring for step 1 and reporting for step 4, but it does not perform steps 2 or 4.

### 6.4 Registration is a precondition

Stripe calculates tax only in jurisdictions where the Client has an active tax registration. The Client must:

- Determine where it has tax obligations.
- Register with the relevant tax authority.
- Add the registration to Stripe Tax in the Dashboard or through the Tax Registrations API.
- Set the correct collection start date.

If the Client has not registered, Stripe cannot calculate or collect tax in that jurisdiction. This is the most important limitation of the compulsory Tax Basic model.

### 6.5 Thresholds and monitoring

Stripe Tax monitors Stripe payment volume against jurisdictional thresholds and alerts the Client when it appears to have crossed a threshold. Monitoring is not a legal determination. The Client remains responsible for confirming nexus, registration obligations and filing frequency with a tax adviser.

### 6.6 Product tax codes

Stripe uses product tax codes (PTCs) to determine tax treatment. The Client must assign an appropriate tax code to each product or service. Incorrect codes produce incorrect tax.

Stripe supports:

- Physical goods codes.
- Digital product codes.
- Service codes.
- Mixed and special categories.

Country coverage is expressed as either "All PTCs" or "Digital products". In a digital-only country, Stripe calculates tax only for products using a digital product tax code and does not calculate tax for other product types.

### 6.7 Reports

Stripe Tax provides transaction and refund reports, including reports formatted for US and Canadian filing requirements. Reports can be exported as CSV and scheduled. Reports are not a filed return.

### 6.8 Pricing

Tax Basic is pay-as-you-go:

| Integration | Price | Basis |
|---|---|---|
| No-code / low-code (Billing, Checkout, Invoicing, Payment Links) | 0.5% of transaction volume | Charged only where the Client is registered to collect tax |
| Tax API | US$0.50 per Tax Transaction API call | Includes 10 calculation calls; US$0.05 per additional calculation call |
| Tax Calculations API only | US$0.05 per calculation call | Charged daily |

Fees are based on the merchant's location, not the customer's location, and are deducted from the Client's Stripe balance.

### 6.9 Limitations and exclusions

- No registration, filing or remittance.
- No tax advice.
- No calculation without an active registration.
- No universal service coverage.
- No guarantee that every product type is supported in every country.
- No substitute for the Client's own tax adviser.
- Tax fees can apply even when payment is not collected, is refunded, is disputed or results in zero tax.

---

## 7. Stripe Tax Complete

### 7.1 Definition

Stripe Tax Complete is an optional subscription that adds registration and filing services to Tax Basic. Each Client decides independently whether to activate it in its own Stripe account.

### 7.2 What Tax Complete includes

- Everything in Tax Basic.
- Tax obligation monitoring and alerts.
- Tax registrations in 90+ countries, subject to eligibility and coverage.
- Tax calculation on 700+ product and service types.
- Tax collection in 100+ countries.
- Tax filings in 90+ countries, subject to coverage.
- Prefilled registration forms using Stripe data.
- Automatic tax collection start after registration.
- Automated registration fee payments to tax authorities.
- Registration confirmation by email and in the Dashboard.
- Automated filing through Stripe in the US, Canada simplified GST/HST and EU non-Union OSS.
- Global filing through partners, including TaxJar and Taxually.
- Filing forms completed with Stripe data.
- OSS, Intrastat and EC Sales List data in European returns, where applicable.
- Filing and remittance through integrated partners; partner pricing can apply.

### 7.3 Registration services

Tax Complete registration services are not universal.

| Registration type | Provider | Eligibility |
|---|---|---|
| US state sales tax for remote sellers | Stripe | Remote out-of-state seller with no physical presence in the state; US bank account where required; no prior notice or online account; no prior business acquisition; EIN and SSN/ITIN requirements for foreign-owned entities |
| Canada federal simplified GST/HST | Stripe | Eligible non-resident businesses |
| EU non-Union OSS through Ireland | Stripe | Eligible businesses not established in the EU |
| Other international registrations | Taxually | Subject to Taxually coverage, Client onboarding and separate Taxually terms |

Stripe's US registration service typically completes in 30 days or less, or 60 days or less during December, January and February. Some states charge registration fees, which are debited from the Client's bank account.

### 7.4 Filing and remittance

Filing is separate from registration.

- **US filing:** Stripe files through TaxJar in all 46 US locations with state-level sales and use tax.
- **Canada:** Stripe files simplified federal GST/HST.
- **EU:** Stripe files non-Union OSS through Ireland.
- **Other countries:** Stripe works with Taxually, Marosa and Hands-off Sales Tax. Taxually and TaxJar filing entitlements are included in Tax Complete; Marosa and HOST have separate pricing.
- **Remittance:** The filing partner remits tax to the authority using the Client's bank account or the partner's process. The Client must keep sufficient funds available.

Tax Complete does not automatically cover every registration, every filing or every remittance obligation. Coverage depends on the country, the registration type, the Client's eligibility and the plan's allowances.

### 7.5 Pricing tiers

Tax Complete is an annual contract paid monthly. Verified tiers on 10 December 2026:

| Monthly price | Transactions/month | Calculation API calls/month | Registrations/year | Filings/year |
|---|---|---|---|---|
| US$90 | 200 | 2,000 | 2 | 4 |
| US$430 | 1,000 | 10,000 | 4 | 12 |
| US$1,000 | 2,500 | 25,000 | 6 | 20 |
| US$1,500 | 5,000 | 50,000 | 10 | 32 |
| Custom | 5,000+ | 50,000+ | 10+ | 32+ |

Overage fees apply:

| Item | Overage |
|---|---|
| Additional transaction, US$90 tier | US$0.50 |
| Additional transaction, US$430 tier | US$0.48 |
| Additional transaction, US$1,000 tier | US$0.46 |
| Additional transaction, US$1,500 tier | US$0.35 |
| Additional calculation call | US$0.05 or US$0.04 depending on tier |
| US registration overage | US$150 |
| Non-US registration overage | US$300 |
| Colombia registration | US$1,050 additional; US$1,200 overage |
| US filing overage | US$55 |
| Canada filing overage | US$55 |
| Europe monthly filing | US$45 additional; US$100 overage |
| Europe quarterly filing | US$145 additional; US$200 overage |
| OSS filing | US$145 additional; US$200 overage |
| Non-EU business requiring fiscal representation, monthly | US$145 additional; US$200 overage |
| Non-EU business requiring fiscal representation, quarterly | US$445 additional; US$500 overage |
| Mexico filing | US$945 additional; US$1,000 overage |
| Japan filing | US$4,745 additional; US$4,800 overage |
| Morocco filing | US$245 additional; US$300 overage |
| Other countries, monthly | US$45 additional; US$100 overage |
| Other countries, quarterly | US$145 additional; US$200 overage |

Prices are charged in the merchant's local currency equivalent. Tax Complete availability depends on the Client's region.

### 7.6 Contract, renewal and cancellation

- Tax Complete is a one-year contract paid monthly.
- The subscription renews unless cancelled according to Stripe's terms.
- The Client can switch to Tax Complete from the Stripe Dashboard if eligible.
- The Client can cancel or change plans subject to Stripe's subscription and cancellation terms.
- Cancellation does not retrospectively remove filing obligations or liabilities.

### 7.7 What the Client must still do

Even with Tax Complete, the Client must:

- Provide accurate business, ownership and tax information.
- Maintain a valid bank account for fees and remittances.
- Review filing summaries before submission.
- Ensure transactions are correctly coded and recorded.
- Handle notices, audits and jurisdiction-specific correspondence.
- Obtain tax advice where needed.
- Understand that registration and filing coverage is limited to supported countries and eligibility conditions.

---

## 8. Stripe account requirements and onboarding

### 8.1 Account creation

Each Client needs its own Stripe account. The Client can:

- Create the account directly on Stripe's website.
- Create it from the Anvil Stripe service settings page, which offers an "I need to create an account" path.
- Connect an existing Stripe account to the Mybizz instance.

### 8.2 Verification and activation

To activate live payments, the Client must complete Stripe's account checklist and business verification. Stripe may request additional information as the Client uses more services. This is a KYC obligation, not a Mybizz-controlled step.

### 8.3 Connecting an existing account to Anvil

Anvil's Stripe service settings page accepts:

- Test publishable key.
- Live publishable key.
- Secret key, stored through Anvil's App Secrets service.

The built-in service is designed for one Stripe account per Anvil app. This aligns with the independent Mybizz architecture: one app instance, one Client, one Stripe account.

### 8.4 Does Anvil provide hosted Stripe onboarding?

No. Anvil provides a settings page that helps a developer connect an existing Stripe account or create a basic account. It does not provide:

- A Stripe-hosted KYC onboarding flow embedded in the Mybizz app.
- OAuth-based account linking.
- A Stripe Connect account onboarding component.
- Automatic retrieval of account capabilities and requirements.
- A platform-controlled account status dashboard.

Any in-app onboarding wizard, account-status display or requirement-collection flow is custom development.

### 8.5 What Mybizz must retain

Per Client instance, Mybizz should retain:

- Stripe account ID.
- Publishable key (test and live).
- Secret key reference in a secrets manager.
- Webhook endpoint URL.
- Webhook signing secret.
- Account country.
- Default settlement currency.
- Onboarding/verification status.
- Payment activation status.
- Tax registration status summary.
- Tax Basic configuration status.
- Tax Complete status, if the Client opts in.
- Last successful API check and error state.

Mybizz should not store raw card data.

### 8.6 Incomplete registrations

If a Client's Stripe account is incomplete:

- Payments must remain disabled in Mybizz.
- The settings page must show the outstanding requirements.
- The Client must complete verification in Stripe.
- Mybizz should re-check account status through the Stripe API before enabling payments.

### 8.7 Account disconnection

On disconnection:

- Revoke or rotate the API keys in Stripe.
- Remove the secret from the instance's secrets store.
- Disable payment initiation.
- Retain historical transaction records for accounting and legal obligations.
- Mark the Stripe connection as inactive in Mybizz.
- Do not delete records that must be retained.

### 8.8 Credential rotation

Each instance must support:

- Rotating publishable and secret keys.
- Rotating webhook signing secrets.
- Re-verifying the connection after rotation.
- Keeping test and live credentials separate.
- Auditing who changed credentials and when.

---

## 9. Anvil.works integration capabilities

### 9.1 Native Anvil Stripe capabilities

| Capability | Native Anvil support | Notes |
|---|---|---|
| One-off card payment with built-in form | Yes | `stripe.checkout.charge` |
| Custom payment form | Yes | Tokenisation and server-side charge |
| Customer records | Yes | `anvil.stripe.new_customer`, `get_customer` |
| Stored payment methods | Yes | `add_token` |
| Recurring subscriptions | Yes | `new_subscription`, plan IDs |
| Subscription cancellation and plan changes | Yes | `cancel`, `set_plan` |
| Test and live modes | Yes | Settings toggle; `is_live_mode()` |
| Publishable key configuration | Yes | Stripe service settings page |
| Secret key storage | Yes | App Secrets service |
| Raw Stripe Python API | Yes | Python 3.10 server environment; install `stripe` package |
| Webhook receipt | Yes, via Anvil HTTP endpoints | Custom handler required |
| Webhook signature verification | Custom | Use Stripe library and signing secret |
| Tax calculation | Custom / Stripe Dashboard | Not a native Anvil Tax UI |
| Tax registration management | Custom / Stripe Dashboard | Not native |
| Tax reporting | Custom / Stripe Dashboard | Not native |
| Account onboarding/KYC | No | Client completes in Stripe |
| OAuth account linking | No | Not native |
| Connect account management | No | Excluded from scope |

### 9.2 Native versus custom development

Native Anvil functionality covers the basic payment and subscription lifecycle. The following require custom development or direct Stripe API use:

- Payment Intents with manual capture.
- Checkout Sessions with custom tax behaviour.
- Webhook event routing and idempotency.
- Tax calculations through the Stripe Tax API.
- Tax registration status synchronisation.
- Tax reporting exports.
- Account capability and requirement checks.
- Client-facing onboarding status.
- Credential rotation workflows.
- Reconciliation between Mybizz orders and Stripe payments.

### 9.3 API key storage

Anvil's documented pattern:

- Publishable keys are entered in the Stripe service settings.
- Secret keys are stored in App Secrets and retrieved server-side with `anvil.secrets.get_secret()`.
- Secret keys must never be exposed to client code.

### 9.4 Test and live modes

Anvil's Stripe service starts in test mode. The developer switches to live mode in the service settings. Mybizz must ensure that:

- Test and live webhook endpoints and secrets are separate.
- Test data never enters live accounting records.
- The Client explicitly confirms when switching to live.
- The live account has completed Stripe verification before live payments are enabled.

### 9.5 Webhooks

Anvil supports HTTP endpoints that can receive Stripe webhooks. A custom handler must:

1. Read the raw request body.
2. Read the `Stripe-Signature` header.
3. Verify the signature with the instance's webhook secret.
4. Parse the event.
5. Handle the event idempotently.
6. Return a 2xx response quickly.
7. Queue slow processing if needed.

Each Client instance needs its own endpoint and secret. A shared webhook endpoint across Clients would violate the independent architecture and create cross-Client data risk.

### 9.6 Integration limitations

- No native hosted onboarding.
- No native Tax Basic or Tax Complete configuration.
- No native tax registration sync.
- No native multi-account management.
- Limited built-in payment lifecycle beyond the simplified API.
- Webhooks require custom code.
- Some Stripe features require the official Stripe Python package rather than Anvil's simplified API.
- Anvil's built-in payment form may not expose every Stripe payment method or tax feature.

---

## 10. Stripe geographical coverage

### 10.1 Client establishment eligibility

| Zone | Stripe Payments | Stripe Tax business location | Key conditions |
|---|---|---|---|
| United States | Yes | Yes | All US states; remote-seller rules apply for registration services |
| United Kingdom | Yes | Yes | VAT registration required before collection |
| European Union | Yes, all 27 member states | Yes, all 27 member states | EU VAT and OSS rules apply; local registrations may be required |
| Canada | Yes | Yes | GST/HST and provincial tax rules apply |

### 10.2 Customer destination coverage

Stripe can accept payments from customers in 195+ countries and regions, but:

- Not every payment method is available in every country.
- Not every currency is available in every country.
- Some countries have foreign-exchange controls.
- Payment acceptance does not imply tax calculation support.

### 10.3 Payments versus tax coverage

| Scenario | Payments | Tax calculation |
|---|---|---|
| Customer in a Stripe-supported payments country with tax coverage | Yes | Yes, if the Client is registered |
| Customer in a payments country without tax coverage | Yes | No |
| Customer in a country where only digital products are supported | Yes | Only for digital product tax codes |
| Customer in a country with no Stripe Tax support | Yes, subject to payment method availability | No |
| Client not registered in the customer's jurisdiction | Yes | No |

### 10.4 Country-specific restrictions

- US: remote-seller registration services require no physical presence in the state; some states charge registration fees.
- Canada: simplified GST/HST registration and filing are available for eligible non-resident businesses.
- EU: non-Union OSS is available for eligible non-EU businesses; Union OSS is available for EU businesses.
- UK: VAT registration is required before tax collection.
- Digital-only countries: Stripe calculates tax only for digital product tax codes.

---

## 11. Tax calculation coverage by country

The table below reflects Stripe's official supported-countries page as accessed on 10 December 2026.

**Key:**

- **All PTCs** — Stripe can use any supported product tax code in that location. This generally covers physical goods, digital products and supported services, subject to correct classification.
- **Digital products** — Stripe calculates tax only for products using a digital product tax code. Physical goods and non-digital services are not supported.
- **Business location** — whether a business established there can use Stripe Tax.
- **Customer location** — whether Stripe Tax can calculate tax for customers there.
- **Collection** — tax collection requires an active registration, even where customer-location support is marked Yes.

| Country | Product type | Tax type | Business location | Customer location |
|---|---|---|---|---|
| Albania (AL) | Digital products | VAT | No | Yes |
| Angola (AO) | Digital products | VAT | No | Yes |
| Armenia (AM) | Digital products | VAT | No | Yes |
| Aruba (AW) | Digital products | Sales tax | No | Yes |
| Australia (AU) | All PTCs | GST | Yes | Yes |
| Austria (AT) | All PTCs | VAT | Yes | Yes |
| Azerbaijan (AZ) | Digital products | VAT | No | Yes |
| Bahamas (BS) | Digital products | VAT | No | Yes |
| Bahrain (BH) | Digital products | VAT | No | Yes |
| Bangladesh (BD) | Digital products | VAT | No | Yes |
| Barbados (BB) | Digital products | VAT | No | Yes |
| Belarus (BY) | Digital products | VAT | No | Yes |
| Belgium (BE) | All PTCs | VAT | Yes | Yes |
| Benin (BJ) | Digital products | VAT | No | Yes |
| Bosnia and Herzegovina (BA) | Digital products | VAT | No | Yes |
| Botswana (BW) | Digital products | VAT | No | Yes |
| Bulgaria (BG) | All PTCs | VAT | Yes | Yes |
| Burkina Faso (BF) | Digital products | VAT | No | Yes |
| Cambodia (KH) | Digital products | VAT | No | Yes |
| Cameroon (CM) | Digital products | VAT | No | Yes |
| Canada (CA) | All PTCs | GST and provincial taxes | Yes | Yes |
| Cape Verde (CV) | Digital products | VAT | No | Yes |
| Chile (CL) | Digital products | VAT | No | Yes |
| Colombia (CO) | Digital products | VAT | No | Yes |
| Costa Rica (CR) | Digital products | VAT | No | Yes |
| Croatia (HR) | All PTCs | VAT | Yes | Yes |
| Cyprus (CY) | All PTCs | VAT | Yes | Yes |
| Czechia (CZ) | All PTCs | VAT | Yes | Yes |
| Democratic Republic of Congo (CD) | Digital products | VAT | No | Yes |
| Denmark (DK) | All PTCs | VAT | Yes | Yes |
| Ecuador (EC) | Digital products | VAT | No | Yes |
| Egypt (EG) | Digital products | VAT | No | Yes |
| Estonia (EE) | All PTCs | VAT | Yes | Yes |
| Ethiopia (ET) | Digital products | VAT | No | Yes |
| Finland (FI) | All PTCs | VAT | Yes | Yes |
| France (FR) | All PTCs | VAT | Yes | Yes |
| Georgia (GE) | Digital products | VAT | No | Yes |
| Germany (DE) | All PTCs | VAT | Yes | Yes |
| Ghana (GH) | Digital products | VAT, GET Fund Levy and NHIL | No | Yes |
| Greece (GR) | All PTCs | VAT | Yes | Yes |
| Guinea (GN) | Digital products | VAT | No | Yes |
| Hong Kong (HK) | All PTCs | No tax | Yes | Yes |
| Hungary (HU) | All PTCs | VAT | Yes | Yes |
| Iceland (IS) | Digital products | VAT | No | Yes |
| India (IN) | Digital products | IGST | No | Yes |
| Indonesia (ID) | Digital products | VAT | No | Yes |
| Ireland (IE) | All PTCs | VAT | Yes | Yes |
| Italy (IT) | All PTCs | VAT | Yes | Yes |
| Ivory Coast (CI) | Digital products | VAT | No | Yes |
| Japan (JP) | All PTCs | JCT | Yes | Yes |
| Kazakhstan (KZ) | Digital products | VAT | No | Yes |
| Kenya (KE) | Digital products | VAT | No | Yes |
| Kyrgyzstan (KG) | Digital products | VAT | No | Yes |
| Laos (LA) | Digital products | VAT | No | Yes |
| Latvia (LV) | All PTCs | VAT | Yes | Yes |
| Liechtenstein (LI) | All PTCs | VAT | Yes | Yes |
| Lithuania (LT) | All PTCs | VAT | Yes | Yes |
| Luxembourg (LU) | All PTCs | VAT | Yes | Yes |
| Malaysia (MY) | Digital products | Service tax | No | Yes |
| Malta (MT) | All PTCs | VAT | Yes | Yes |
| Mauritania (MR) | Digital products | VAT | No | Yes |
| Mauritius (MU) | Digital products | VAT | No | Yes |
| Mexico (MX) | All PTCs | VAT | Yes | Yes |
| Moldova (MD) | Digital products | VAT | No | Yes |
| Montenegro (ME) | Digital products | VAT | No | Yes |
| Morocco (MA) | Digital products | VAT | No | Yes |
| Nepal (NP) | Digital products | VAT | No | Yes |
| Netherlands (NL) | All PTCs | VAT | Yes | Yes |
| New Zealand (NZ) | All PTCs | GST | Yes | Yes |
| Nigeria (NG) | Digital products | VAT | No | Yes |
| North Macedonia (MK) | Digital products | VAT | No | Yes |
| Norway (NO) | All PTCs | VAT | Yes | Yes |
| Oman (OM) | Digital products | VAT | No | Yes |
| Peru (PE) | Digital products | VAT | No | Yes |
| Philippines (PH) | Digital products | VAT | No | Yes |
| Poland (PL) | All PTCs | VAT | Yes | Yes |
| Portugal (PT) | All PTCs | VAT | Yes | Yes |
| Puerto Rico (PR) | All PTCs | Sales tax | Yes | Yes |
| Romania (RO) | All PTCs | VAT | Yes | Yes |
| Russia (RU) | Digital products | VAT | No | Yes |
| Saudi Arabia (SA) | Digital products | VAT | No | Yes |
| Senegal (SN) | Digital products | VAT | No | Yes |
| Serbia (RS) | Digital products | VAT | No | Yes |
| Singapore (SG) | All PTCs | GST | Yes | Yes |
| Slovakia (SK) | All PTCs | VAT | Yes | Yes |
| Slovenia (SI) | All PTCs | VAT | Yes | Yes |
| South Africa (ZA) | All PTCs | VAT | No | Yes |
| South Korea (KR) | Digital products | VAT | No | Yes |
| Spain (ES) | All PTCs | VAT | Yes | Yes |
| Sri Lanka (LK) | Digital products | VAT | No | Yes |
| Suriname (SR) | Digital products | VAT | No | Yes |
| Sweden (SE) | All PTCs | VAT | Yes | Yes |
| Switzerland (CH) | All PTCs | VAT | Yes | Yes |
| Taiwan (TW) | Digital products | VAT | No | Yes |
| Tajikistan (TJ) | Digital products | VAT | No | Yes |
| Tanzania (TZ) | Digital products | VAT | No | Yes |
| Thailand (TH) | Digital products | VAT | No | Yes |
| Türkiye (TR) | Digital products | VAT | No | Yes |
| Uganda (UG) | Digital products | VAT | No | Yes |
| Ukraine (UA) | Digital products | VAT | No | Yes |
| United Arab Emirates (AE) | All PTCs | VAT | Yes | Yes |
| United Kingdom (GB) | All PTCs | VAT | Yes | Yes |
| United States (US) | All PTCs | Sales tax and some local taxes | Yes | Yes |
| Uruguay (UY) | Digital products | VAT | No | Yes |
| Uzbekistan (UZ) | Digital products | VAT | No | Yes |
| Vietnam (VN) | Digital products | VAT | No | Yes |
| Zambia (ZM) | Digital products | VAT | No | Yes |
| Zimbabwe (ZW) | Digital products | VAT | No | Yes |

### 11.1 Coverage categories

| Category | Countries |
|---|---|
| Physical goods and digital products supported (All PTCs) | Australia, Austria, Belgium, Bulgaria, Canada, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hong Kong, Hungary, Ireland, Italy, Japan, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Mexico, Netherlands, New Zealand, Norway, Poland, Portugal, Puerto Rico, Romania, Singapore, Slovakia, Slovenia, Spain, Sweden, Switzerland, United Arab Emirates, United Kingdom, United States |
| Digital products only | Albania, Angola, Armenia, Aruba, Azerbaijan, Bahamas, Bahrain, Bangladesh, Barbados, Belarus, Benin, Bosnia and Herzegovina, Botswana, Burkina Faso, Cambodia, Cameroon, Cape Verde, Chile, Colombia, Costa Rica, Democratic Republic of Congo, Ecuador, Egypt, Ethiopia, Georgia, Ghana, Guinea, Iceland, India, Indonesia, Ivory Coast, Kazakhstan, Kenya, Kyrgyzstan, Laos, Malaysia, Mauritania, Mauritius, Moldova, Montenegro, Morocco, Nepal, Nigeria, North Macedonia, Oman, Peru, Philippines, Russia, Saudi Arabia, Senegal, Serbia, South Africa, South Korea, Sri Lanka, Suriname, Taiwan, Tajikistan, Tanzania, Thailand, Türkiye, Uganda, Ukraine, Uruguay, Uzbekistan, Vietnam, Zambia, Zimbabwe |
| Not supported for tax calculation | All countries not listed in the table above |

### 11.2 Services

Stripe does not publish a single universal "services supported" column. Instead:

- "All PTCs" locations can use supported service tax codes.
- "Digital products" locations support only digital product tax codes, which can include electronically supplied services but not in-person or physical services.
- A service that is not delivered electronically should not be assumed to be covered in a digital-only country.
- The Client must select an appropriate service tax code and verify the result for each destination.

This is a research gap that must be tested transaction-by-transaction before Mybizz makes service coverage claims.

---

## 12. Physical goods, digital products and services

### 12.1 Physical goods

Physical goods are tangible items shipped to customers. Stripe Tax supports physical goods in All PTCs countries. In digital-only countries, physical goods are not supported for tax calculation. Cross-border exports of physical goods are not supported in some regions, including much of Africa.

### 12.2 Digital products

Stripe defines digital products as non-physical items or services delivered, given or rendered electronically. This includes downloadable software, e-books, streaming media, mobile apps and electronically supplied services.

Digital products are supported in every country in the tax coverage table, but in All PTCs countries they are one category among many. In digital-only countries, they are the only supported category.

### 12.3 Services

Services are not automatically equivalent to digital products. The tax treatment depends on:

- Whether the service is delivered electronically.
- The product tax code.
- The customer's location.
- The Client's registration status.
- Local rules for that service category.

Mybizz should require the Client to classify each offering and should not promise tax calculation for a service until the classification has been tested in the destination jurisdiction.

---

## 13. Taxually

### 13.1 Role

Taxually is Stripe's partner for tax registration and filing outside the United States. It is used within Tax Complete for certain international registrations and filings.

### 13.2 Services

- International tax registration.
- International tax filing.
- Coverage across EU and non-EU countries, North America, Latin America, Asia-Pacific and Africa.
- Digital and physical product support, depending on the jurisdiction.
- Remote-only and all-business coverage, depending on the jurisdiction.

### 13.3 Separate account and terms

The Client must:

- Install the Taxually Stripe app.
- Accept Taxually's terms of service.
- Grant the necessary permissions.
- Create a Taxually account.
- Provide business information and documentation.
- Submit registration applications for review.

This means Taxually is not a silent background feature of Tax Basic. It is a separate partner relationship with separate terms and onboarding.

### 13.4 Coverage limitations

Taxually's coverage is not identical to Stripe Tax calculation coverage. A country may support tax calculation but not Taxually registration or filing, or vice versa. The Client must check the specific jurisdiction.

### 13.5 Charges

Taxually services can be included within Tax Complete entitlements or charged as additional registration or filing fees. The exact charge depends on:

- Country.
- Registration or filing type.
- Whether the Client's tier allowance has been exceeded.
- Whether the Client requires fiscal representation.

Taxually services are not included in Tax Basic.

---

## 14. TaxJar

### 14.1 Role

TaxJar is a Stripe company and Stripe's US filing partner. It provides US sales tax filing and remittance through Stripe Tax.

### 14.2 Services

- Automated US sales tax filing in all 46 US locations with state-level sales and use tax.
- Remittance of collected tax to state authorities.
- Filing history and filing setup through the Stripe Dashboard.
- TaxJar account creation through Stripe, without a separate login for standard Stripe filing.

### 14.3 Eligibility and requirements

- The Client must have a Tax Complete subscription or applicable filing entitlement.
- The Client must have a US bank account for remittance.
- The Client must provide state tax IDs, filing frequency and nexus details.
- The Client must review the filing summary before submission.
- TaxJar may request additional information during setup.

### 14.4 Pricing

US filing is included within Tax Complete filing entitlements. Overage filings cost US$55 each. TaxJar services outside the Tax Complete entitlement may have separate pricing.

### 14.5 Limitations

- US only for standard TaxJar filing through Stripe.
- Not a substitute for registration; the Client must be registered or use Stripe's registration service.
- Not a tax advisor.
- Filing depends on accurate Stripe transaction data and correct tax codes.
- Transactions without automatic tax enabled are not included in filings.

---

## 15. Pricing and commercial conditions

All prices below were verified on 10 December 2026. Prices are exclusive of taxes unless stated. Local currency equivalents apply.

### 15.1 Stripe Payments

| Market | Standard online domestic card fee | International / conversion notes |
|---|---|---|
| United States | 2.9% + US$0.30 | +1.5% international cards; +1% currency conversion; +0.5% manually entered cards |
| United Kingdom | 1.5% + £0.20 standard UK cards | 2.8% + £0.20 premium UK cards; higher for EU and non-EU cards |
| Canada | 2.9% + C$0.30 | USD charges may use US$0.30 |
| EU | Country-specific | Check the Client's country pricing page |

Stripe Payments has no setup fee or monthly fee for standard pricing. Fees are per successful transaction.

### 15.2 Stripe Tax Basic

| Item | Price |
|---|---|
| No-code integration | 0.5% of transaction volume where registered |
| Tax Transaction API | US$0.50 per call |
| Additional calculation call | US$0.05 per call |
| Calculation API only | US$0.05 per call |

### 15.3 Stripe Tax Complete

| Tier | Monthly price | Transactions | Calculations | Registrations/year | Filings/year |
|---|---|---|---|---|---|
| 1 | US$90 | 200 | 2,000 | 2 | 4 |
| 2 | US$430 | 1,000 | 10,000 | 4 | 12 |
| 3 | US$1,000 | 2,500 | 25,000 | 6 | 20 |
| 4 | US$1,500 | 5,000 | 50,000 | 10 | 32 |
| Custom | Custom | 5,000+ | 50,000+ | 10+ | 32+ |

Contract term: one year, paid monthly.

### 15.4 Taxually and TaxJar

| Service | Included in Tax Complete? | Additional charge |
|---|---|---|
| US registration for remote sellers | Yes, within registration allowance | US$150 overage |
| Non-US registration via Taxually | Yes, within registration allowance | US$150 additional for most countries; US$300 overage; Colombia higher |
| US filing via TaxJar | Yes, within filing allowance | US$55 overage |
| Canada filing | Yes, within filing allowance | US$55 overage |
| EU monthly filing | Yes, within filing allowance | US$45 additional; US$100 overage |
| EU quarterly filing | Yes, within filing allowance | US$145 additional; US$200 overage |
| OSS filing | Yes, within filing allowance | US$145 additional; US$200 overage |
| Mexico filing | Yes, within filing allowance | US$945 additional; US$1,000 overage |
| Japan filing | Yes, within filing allowance | US$4,745 additional; US$4,800 overage |
| Morocco filing | Yes, within filing allowance | US$245 additional; US$300 overage |
| Other countries, monthly | Yes, within filing allowance | US$45 additional; US$100 overage |
| Other countries, quarterly | Yes, within filing allowance | US$145 additional; US$200 overage |

### 15.5 Currency conversion and additional services

- Currency conversion fees apply when the charge currency differs from the settlement currency.
- Multi-currency settlement fees apply when funds settle into a non-primary currency.
- Dispute fees, refund fees and payment method-specific fees may apply.
- Tax fees are separate from payment processing fees.

### 15.6 Country-specific pricing

Stripe Payments pricing varies by country. Mybizz must not present US pricing as universal. For each Client, the applicable pricing is the pricing shown on Stripe's country-specific pricing page for the Client's account country.

---

## 16. Currency acceptance and settlement

### 16.1 Acceptance versus settlement

| Concept | Meaning for Mybizz |
|---|---|
| Acceptance currency | The currency in which the customer can pay. Stripe supports 135+ presentment currencies. |
| Settlement currency | The currency the Client's bank account receives. This is tied to the account's default currency and bank account. |
| Integration currency | The currency used on the Stripe Price or PaymentIntent and in tax reports. |
| System currency | The currency Mybizz uses for the Client's accounting and reporting. |

### 16.2 One settlement currency per Client

Mybizz intends each Client to have one settlement currency matching the Client's Mybizz system currency. This is technically possible if:

- The Client's Stripe account country supports that settlement currency.
- The Client has a bank account that accepts that currency.
- The currency is supported for payouts in that country.
- The Client accepts currency conversion for any presentment currency that differs from the settlement currency.

### 16.3 Multi-currency settlement

Multi-currency settlement is available only in:

AE, AU, CH, EU, GB, HK, LI, NO, SG and US.

It requires:

- Enabling the additional settlement currency.
- Adding a separate bank account in that currency.
- Meeting the minimum payout amount.
- Paying the applicable settlement fee.

For a Client outside these countries, or without a matching bank account, additional settlement currencies are not available. The Client must settle in the account's default currency.

### 16.4 Implications of currency mismatch

If the Client's system currency differs from the Stripe account's default settlement currency:

- Stripe converts payments to the default currency.
- Conversion fees and exchange-rate spreads apply.
- Mybizz's accounting currency and Stripe's settlement currency diverge.
- Reconciliation requires exchange-rate records.
- Tax reports may use the integration currency, not the settlement currency.

Mybizz should require the Client's system currency to match a supported settlement currency before enabling payments.

---

## 17. Security and account management

### 17.1 Credential isolation

- Each Client instance has its own Stripe credentials.
- No credential is shared between Clients.
- Secret keys are stored in the instance's secrets manager.
- Publishable keys are safe to expose to the browser but must still be scoped to the correct account.

### 17.2 Webhook security

- Each instance has its own webhook signing secret.
- Signature verification is mandatory.
- Webhook events must be idempotent.
- Replay attacks must be considered.
- Failed signature verification must be logged and rejected.

### 17.3 API key best practice

- Use restricted keys where possible.
- Grant only the scopes required for the instance's functions.
- Rotate keys on a schedule and after any suspected compromise.
- Never log secret keys.
- Never commit keys to source control.
- Use separate test and live keys.

### 17.4 Account security

- Enable 2FA or passkeys on the Stripe account.
- Limit team access.
- Monitor account activity.
- Review connected applications and API keys.
- Revoke access when a Client leaves Mybizz.

### 17.5 Data protection

- Mybizz should not store raw card data.
- Mybizz should store only the Stripe identifiers needed for reconciliation.
- Personal data in Stripe should be handled under the Client's privacy obligations.
- Data retention must comply with tax and accounting law.

---

## 18. Mybizz implementation implications

### 18.1 Settings page

The Client settings page should show:

- Stripe connection status.
- Stripe account ID.
- Account country.
- Default settlement currency.
- Payment activation status.
- Test/live mode.
- Webhook status and last event.
- Tax Basic configuration status.
- Tax registration summary.
- Tax Complete status, if opted in.
- Link to the Stripe Dashboard.
- Error notifications and required actions.

### 18.2 Settings Mybizz controls versus Stripe controls

| Setting | Controlled by Mybizz | Controlled by Stripe |
|---|---|---|
| Stripe account creation | Assists | Owns |
| KYC and business verification | Displays status | Owns |
| API keys | Stores references | Issues |
| Webhook endpoint | Configures | Sends events |
| Payment methods | Can enable/disable in app | Ultimately configured in Stripe |
| Tax registrations | Displays summary | Owned by Stripe Tax / tax authority |
| Tax Complete subscription | Displays status | Owned by Stripe |
| Payout bank account | Displays status | Owned by Stripe |
| Refund and dispute actions | Can initiate via API | Processes |

### 18.3 Configuration per Client

- Stripe account ID.
- Publishable and secret keys.
- Webhook URL and secret.
- Account country.
- Settlement currency.
- Supported presentment currencies.
- Payment methods.
- Product tax codes.
- Tax registrations.
- Tax Complete opt-in status.
- Country restrictions.
- Test/live mode.

### 18.4 Responsibilities

| Responsibility | Mybizz | Anvil | Stripe Payments | Stripe Tax | Taxually | TaxJar | Client |
|---|---|---|---|---|---|---|---|
| Application hosting | Yes | Platform | No | No | No | No | No |
| Stripe account ownership | No | No | Yes | Yes | No | No | Yes |
| KYC and verification | Displays | No | Yes | No | No | No | Provides information |
| Payment processing | Integrates | Native/custom | Yes | No | No | No | Funds account |
| Refunds and disputes | Initiates | No | Processes | No | No | No | Decides |
| Tax calculation | Configures | No | No | Yes | No | No | Provides data |
| Tax registration | Displays | No | No | Yes, in supported cases | Yes, international | No | Chooses and provides documents |
| Tax filing | Displays | No | No | Yes, supported cases | Yes, international | Yes, US | Reviews |
| Tax remittance | No | No | No | Partner process | Yes | Yes | Funds bank account |
| Tax advice | No | No | No | No | No | No | Obtains independently |
| Product tax classification | Assists | No | No | Uses codes | No | No | Responsible |

### 18.5 Technical limitations requiring custom development

- Hosted onboarding and account status.
- Webhook routing and verification.
- Tax registration synchronisation.
- Tax reporting and exports.
- Payment reconciliation.
- Credential rotation.
- Multi-step payment flows.
- Dispute evidence workflows.
- Currency and exchange-rate accounting.

---

## 19. Responsibilities and service boundaries

| Boundary | Detail |
|---|---|
| Mybizz | Owns the application, per-Client configuration, integration code, settings UI, reconciliation and client communications. |
| Anvil.works | Provides the application platform, Stripe service, secrets management and HTTP endpoints. Does not provide tax advice or Stripe account onboarding. |
| Stripe Payments | Provides payment processing, payouts, refunds, disputes and payment APIs. |
| Stripe Tax Basic | Provides tax calculation, collection, monitoring and reports. Does not register, file or remit. |
| Stripe Tax Complete | Provides registration and filing services within coverage and allowances. Does not provide tax advice or guarantee compliance. |
| Taxually | Provides international registration and filing services under separate terms. |
| TaxJar | Provides US filing and remittance through Stripe. |
| Client | Owns the Stripe account, provides accurate data, registers where required, funds tax remittances, reviews filings and obtains tax advice. |

---

## 20. Limitations and exclusions

### 20.1 Product limitations

- Stripe Tax Basic does not register, file or remit.
- Stripe Tax Complete is not available in every region.
- Tax Complete has a one-year contract.
- Tax Complete has registration and filing allowances.
- Tax Complete does not cover every country.
- Tax Complete does not cover every service type.
- Stripe Tax does not calculate without an active registration.
- Stripe Tax does not validate tax ID numbers.
- Stripe Tax does not provide tax advice.

### 20.2 Architectural limitations

- No shared Stripe account.
- No shared credentials.
- No shared webhook endpoint.
- No Stripe Connect.
- No platform-level liability or fund control.
- Each instance must be configured separately.

### 20.3 Commercial limitations

- Stripe Payments fees vary by country and payment method.
- Currency conversion fees apply.
- Tax Complete is a subscription commitment.
- Taxually and TaxJar overages apply.
- Registration fees vary by state and country.

### 20.4 Exclusions

- Stripe Connect.
- Multi-tenant architecture.
- Shared Stripe accounts.
- Platform-controlled payouts.
- Tax advice.
- Legal advice.
- Accounting services.
- Custom tax representation.

---

## 21. Unresolved questions and research gaps

1. **Service coverage by country.** Stripe does not publish a single service-specific coverage matrix. Each service category must be tested against the Client's tax codes and destination countries.
2. **Tax Complete regional eligibility.** Stripe states that Tax Complete is available only where supported in the Client's region, but does not publish a single exhaustive eligibility list on the pricing page. The Client's Dashboard is the authoritative check.
3. **Taxually coverage versus Stripe Tax coverage.** The two coverage sets are not identical. A country may support calculation but not Taxually registration or filing.
4. **Tax Complete renewal terms.** The one-year contract and renewal mechanics should be confirmed against Stripe's current subscription terms before Client notices are drafted.
5. **Country-specific payment pricing.** EU pricing varies by country and must be checked per Client.
6. **Settlement currency availability.** The Client's bank account and account country determine whether the intended system currency can be settled without conversion.
7. **Anvil platform limits.** Anvil's built-in Stripe service may not expose every Stripe payment method or tax feature; custom API work is required for advanced flows.
8. **Tax registration timing.** Registration can take 30-60 days in the US and longer in some countries. Mybizz onboarding must account for this delay.
9. **Fiscal representation.** Some non-EU Clients may require fiscal representation for EU VAT. This is a separate service and cost.
10. **Tax Complete availability for UK, EU and Canadian Clients.** The Client's Dashboard must confirm whether Tax Complete can be purchased in that region.

---

## 22. Research conclusions

1. The independent Mybizz architecture is compatible with Stripe's direct-account model. Each Client can have its own Stripe account, credentials, webhook endpoint and tax configuration.
2. Stripe Payments is available to businesses in the US, UK, all EU member states and Canada.
3. Stripe Tax Basic is available for tax calculation and collection in more than 100 countries, but only after the Client registers in the relevant jurisdiction.
4. Tax Basic is not a compliance service. It does not register, file or remit. Mybizz must not describe it as full tax compliance.
5. Tax Complete is optional and adds registration and filing, but it is not universal, is contractually binding for one year and has coverage and allowance limits.
6. Anvil provides a useful native payment and subscription integration, but not full Stripe onboarding, tax configuration or account management. Custom development is required for a complete Mybizz implementation.
7. Each Client instance must store its own credentials, webhook secret and configuration. There is no shared credential or account model.
8. The one-settlement-currency model is feasible where the Client's account country, bank and currency align. Otherwise, conversion or a different account arrangement is required.
9. Services require separate classification and verification. They must not be treated as equivalent to digital products.
10. The compulsory Payments and Tax Basic architecture is technically feasible for Clients in the four target zones, provided Mybizz implements Client onboarding, registration checks, tax code classification, per-instance credentials and clear Client notices about tax responsibilities.

---

## 23. Complete source register

All sources were accessed on 10 December 2026 unless otherwise stated.

| # | Source | Owner | URL | Used for | Limitations |
|---|---|---|---|---|---|
| 1 | Countries supported by Stripe Tax | Stripe | https://docs.stripe.com/tax/supported-countries | Country coverage, product types, business/customer location support | Coverage changes; table is a snapshot |
| 2 | How Stripe Tax works | Stripe | https://docs.stripe.com/tax/how-tax-works | Compliance cycle, registration, calculation, filing, pricing behaviour | General guidance |
| 3 | Register for sales tax, VAT and GST | Stripe | https://docs.stripe.com/tax/registering | Registration types, Dashboard setup, statuses | Does not determine Client obligations |
| 4 | Stripe Tax pricing | Stripe | https://stripe.com/tax/pricing | Tax Basic and Tax Complete pricing, tiers, inclusions | Prices vary by region and currency |
| 5 | Understanding Stripe Tax pricing | Stripe Support | https://support.stripe.com/questions/understanding-stripe-tax-pricing | Tier details, overage fees, registration and filing charges | Support article; verify in Dashboard |
| 6 | File and remit | Stripe | https://docs.stripe.com/tax/filing | Filing partners, remittance, coverage | Partner pricing varies |
| 7 | Register outside the US with Taxually | Stripe | https://docs.stripe.com/tax/use-taxually-to-register | Taxually onboarding, separate account and terms | Coverage varies |
| 8 | Taxually registration and filing coverage | Taxually | https://support.taxually.com/support/solutions/articles/80001171992-tax-registration-and-filing-coverage | Taxually country and product coverage | Last modified 2 April 2025; verify current |
| 9 | Use Stripe to register for US sales tax | Stripe | https://docs.stripe.com/tax/use-stripe-to-register/united-states | US registration eligibility, state fees, timelines | Remote-seller conditions apply |
| 10 | File with Stripe in the US | Stripe | https://docs.stripe.com/tax/file-with-stripe | TaxJar US filing, bank account, filing process | US only |
| 11 | File taxes outside the US | Stripe | https://docs.stripe.com/tax/file-with-stripe-outside-us | Canada and EU filing | Limited registrations |
| 12 | Supported currencies | Stripe | https://docs.stripe.com/currencies | Presentment and settlement currencies, 135+ currencies | Country-specific availability |
| 13 | Multi-currency settlement | Stripe | https://docs.stripe.com/payouts/multi-currency-settlement | Additional settlement currencies, availability, bank accounts | Only selected countries |
| 14 | Set up your Stripe account | Stripe | https://docs.stripe.com/get-started/account/activate | KYC, business verification, account country | General requirements |
| 15 | Stripe global availability | Stripe | https://stripe.com/global | Supported establishment countries | Product availability varies |
| 16 | Stripe Payments pricing | Stripe | https://stripe.com/payments/pricing | US card pricing and international fees | Country-specific |
| 17 | Stripe UK pricing | Stripe | https://stripe.com/gb/pricing | UK card pricing | Country-specific |
| 18 | Stripe Canada pricing | Stripe | https://stripe.com/en-ca/pricing | Canadian card pricing | Country-specific |
| 19 | Anvil Stripe integration | Anvil | https://anvil.works/docs/integrations/stripe | Native payment and subscription capabilities | Simplified integration |
| 20 | Anvil Payments and Subscriptions | Anvil | https://anvil.works/docs/integrations/stripe/payments-and-subscriptions | Charge, customer, subscription, test/live behaviour | Does not cover tax |
| 21 | Anvil Stripe Python API | Anvil | https://anvil.works/docs/integrations/stripe/raw-api-tokens | Secret key storage, raw Stripe API | Requires Python 3.10 server environment |
| 22 | Anvil Stripe webhooks discussion | Anvil Community | https://anvil.works/forum/t/stripe-webhooks/18726 | Webhook implementation and signature verification | Community source, not official documentation |
| 23 | TaxJar and Stripe Tax | TaxJar | https://www.taxjar.com/taxjar-and-stripe-tax | TaxJar US filing role | Vendor page |
| 24 | Automating filing for Stripe Tax users | TaxJar Support | https://support.taxjar.com/article/1050-automating-filing-for-stripe-tax-users | TaxJar filing through Stripe | US only |
| 25 | Stripe Tax product page | Stripe | https://stripe.com/tax | 100+ countries, TaxJar and Taxually filing | Marketing summary |
| 26 | Stripe feature availability by country | Stripe Support | https://support.stripe.com/questions/stripe-feature-availability-by-country | Product availability by country | High-level |

---

### Research audit

| Audit item | Status |
|---|---|
| Stripe Connect excluded | Yes |
| Independent Client application architecture represented | Yes |
| Each Client owns and connects its own Stripe account | Yes |
| Stripe Payments distinguished from Stripe Tax | Yes |
| Tax Basic distinguished from Tax Complete | Yes |
| Taxually not represented as part of Tax Basic | Yes |
| TaxJar and Taxually distinguished | Yes |
| Payment coverage distinguished from tax coverage | Yes |
| Physical goods distinguished from digital products | Yes |
| Services investigated independently | Yes, with gap flagged |
| Tax calculation distinguished from registration, filing and remittance | Yes |
| Pricing country-specific where necessary | Yes, with links to country pages |
| Anvil native capabilities distinguished from custom development | Yes |
| Material conclusions sourced | Yes |
| Unverified claims identified | Yes, in research gaps |

---

*End of document.*

## Links

- **Governs:** [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (the decision that rules); [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) (no Stripe Connect).
- **Uses:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (the settings that apply to Mybizz); [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md) (what applies and what does not); [[[default:anvil-docs/integrations/stripe/_index]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/_index.md) (Anvil's Stripe integration); [[[default:anvil-docs/integrations/stripe/raw-api-tokens]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/raw-api-tokens.md) (using Stripe's own API from Anvil).
- **Topics:** payments; outside services.
