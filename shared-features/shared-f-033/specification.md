---
title: "shared-f-033-specification"
updated: "2026-12-28"
doc-id: "mb-2c48a796"
type: feature
tags: ["payments", "personal data and law"]
aliases: ["mb-2c48a796"]
---
# shared-f-033 — Specification

Rule numbers are those of `scope.md`. Stripe's tax codes, tax locations, recording routes, onboarding question and Settings controls are in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) sections 7 and 9.3; this specification states the behaviour around them.

## 1. Behaviour

### 1.1 Tax codes and item types

1. The item forms of services (f-031), packages and products (f-038) show an item type and a tax code field. The code defaults from the item type ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.1); `search_tax_codes(text)` lists Stripe's product tax codes (`GET /v1/tax_codes`, cached daily) so the client can pick a more specific one.
2. Every line built by f-017, f-032 and f-040 copies `item_type` and `tax_code` from its item; a line typed by hand takes the item type the team member chooses and its default code.
3. `tax_lines(lines, customer)` turns lines into Stripe line items: amount in minor units, `tax_code`, `tax_behavior` (1.4) and, where [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.2 gives one and the code allows it, a performance location from the client's address or collection point.

### 1.2 Calculation and recording

1. `calculate_tax(lines, customer, currency)` creates a Stripe Tax Calculation (`POST /v1/tax/calculations`) with the customer's address and verified tax number, and returns per line the rate, amount and `taxability_reason`, the totals, the calculation id and its `expires_at`.
2. f-017 calls it when a quote is sent; f-032 calls it when an invoice is issued, and `record_tax(calculation, reference)` then creates the Tax Transaction (`POST /v1/tax/transactions/create_from_calculation`, `reference` the invoice number). An accepted quote's invoice reuses the quote's calculation while it has not expired.
3. A Checkout payment with automatic tax is recorded by Stripe itself; f-032 takes its tax from the session (f-032 specification 1.2 step 4). A Mybizz-Subs membership charge is recorded by Stripe Billing.
4. `reverse_tax(transaction, lines or full, reference)` creates a reversal (`POST /v1/tax/transactions/create_reversal`) for a credit note against a sale the instance recorded, and for a lost or accepted dispute on any sale, a Checkout sale included, since Stripe Tax does not reverse tax for a dispute by itself (f-036 specification 1.3 step 3); a Stripe refund of a Checkout sale is reversed by Stripe.
5. A calculation that fails returns `tax_failed` with Stripe's message; the caller keeps its draft and nothing is recorded.

### 1.3 Business tax numbers and reverse charge

1. A company's tax number (f-017 `companies.tax_number`) is checked when saved: `verify_tax_number(company)` stores it on the company's Stripe Customer (`companies.stripe_customer_id`, created when absent) as a tax ID of the type for its country, and Stripe's verification result fills `tax_number_status` (`verified`, `pending`, `unverified`, or `unavailable` where Stripe offers no check). A `pending` result is refreshed by the hourly task `refresh_tax_numbers`.
2. Checkout runs with `tax_id_collection` off, so no tax number is typed at payment. A business customer's number is entered on its company, by the team or by the Customer in the portal (f-025 `update_my_company`), and verified there; Checkout receives it only as a tax ID on the company's Stripe Customer, passed as `customer`, and only while its status is `verified` or `unavailable`.
3. A calculation carries the customer's tax number only when its status is `verified` or `unavailable`. When Stripe Tax returns `taxability_reason` `reverse_charge`, the invoice sets `reverse_charge` and prints "Reverse charge" in the invoice's language, with the customer's tax number (f-032 `customer_tax_id`).

### 1.4 Price display and the checkout country

1. The customer's country is taken from the signed-in Customer's address, else from the country the visitor picks in the price display (defaulting from the browser's locale), and is kept for the visit.
2. `display_price(item, country)`: for a UK or EU country it returns the price with tax included and `tax_behavior` `inclusive`; elsewhere the price without tax and `exclusive`. The included figure uses `tax_display_cache`, filled with one nominal calculation per customer country and tax code. The task `refresh_tax_display` runs once per local day (hourly in UTC, `config.tax_display_last_run`, f-004) and, of the countries seen in the last 30 days and the tax codes on sale, calculates again only the pairs calculated 30 or more days ago, or every pair when the status refresh (f-032) finds the client's tax registrations changed; a missing pair is calculated on first use. When the storefront currency is not the system currency, the tax-included figure comes from f-034 `price_in(item, currency, country)`, rounded after tax, and Checkout charges that amount with `tax_behavior` `inclusive` (f-034 specification 1.3 steps 3 and 4).
3. A business with a verified tax number from another country sees prices without tax.
4. Before Checkout the customer confirms the country; f-032 passes it locked (`shipping_address_collection.allowed_countries` set to that country for physical goods; billing address required for every sale). After payment, a billing or shipping country different from the confirmed one sets the record's `tax_country_mismatch` and alerts the Owner (f-005 `register_alert("tax_country_mismatch")`) before fulfilment.

### 1.5 Settings and onboarding

1. The onboarding question `home_tax_registered` (f-003, [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.4) and Settings → Payment Gateway → Tax ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 9.3) are as stated there; status comes from f-032's Stripe status refresh. The `payment_gateway` step asks it; `set_home_tax_registered(answer)` (Owner) saves it, with the acknowledgement of notice N-10 for `no` written to the audit trail.
2. Coverage warnings (N-12) are listed for each item type the client sells where Stripe Tax calculates no tax, and for each country sold to where no registration is active.

### 1.6 Registrations

1. f-033 registers with f-012 `register_usage("taxed_sales", fn)`: the sales recorded in Stripe Tax on the day, by either route.
2. Sample rows (f-015) are never sent to Stripe Tax.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `search_tax_codes` | Owner, Manager, Admin | Text | Codes and names | — |
| `verify_tax_number` | Owner, Manager, Admin | Company | Status | `invalid`, `stripe_failed` |
| `display_price` | Anyone | Item, country | Price, behaviour | — |
| `set_visit_country` | Anyone | Country | Country | `invalid` |
| `set_home_tax_registered` | Owner | `answer`, N-10 acknowledgement | — | `invalid`, `demo_read_only` |

Server-only: `tax_lines`, `calculate_tax`, `record_tax`, `reverse_tax`, the tasks `refresh_tax_display` (hourly, once per local date) and `refresh_tax_numbers` (hourly).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `tax_display_cache` | Price display | `refresh_tax_display`, first use |
| `companies.tax_number`, `tax_number_status`, `stripe_customer_id` (f-017) | Calculations, invoices | Company form, portal (f-025), `refresh_tax_numbers` |
| Item `item_type`, `tax_code` (f-031, f-038, packages) | Lines | Item forms |
| Line tax fields (f-017, f-032, f-040) | Documents, accounts | `calculate_tax`, Checkout |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Stripe Tax (calculations, transactions, tax codes) | Every tax figure | `tax_failed`; the draft stays; a price shows without tax with "plus tax" until the cache refills |
| Stripe Customers tax IDs | Tax number checks | Status stays `pending`; the sale is taxed as to a consumer |

## 5. Security

- Tax numbers are business data of the company, kept under f-009 with the company. Only the server calls Stripe, with the restricted key from the Vault.
- A visitor's country choice changes display only; the price charged is set at Checkout from the locked country.

## 6. Text and languages

"Reverse charge", tax labels and notices N-10, N-12 and N-13 are in all five languages; documents use the language of decision 26.

## Links

- **Governs:** [[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md) (price display and checkout country); [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md) (tax behaviour); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (country mismatch alert); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (keeping tax numbers); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows never sent); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (business customers enter tax numbers); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md) (reversing tax on disputes); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (product tax codes); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (tax codes, locations and settings); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (refreshing tax numbers and prices); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (calling Stripe Tax); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md).
- **Built from:** [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-033/shared-f-033-schema]]](C:/dev/project-library-global/shared-features/shared-f-033/shared-f-033-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-033/tests]]](C:/dev/project-library-global/shared-features/shared-f-033/tests.md).
- **Topics:** payments; personal data and law.
