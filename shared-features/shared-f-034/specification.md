---
title: "shared-f-034-specification"
updated: "2026-12-28"
doc-id: "mb-1a724738"
type: feature
tags: ["payments"]
aliases: ["mb-1a724738"]
---
# shared-f-034 — Specification

Rule numbers are those of `scope.md`. The rate sources and timings per country are in [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md); the exchange-rate service rules are in [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md) section 4.

## 1. Behaviour

### 1.1 System currency and rate source

1. Onboarding (f-003) asks for `tax_country` from the establishment zones; `set_tax_country` fills `system_currency`, `rate_source` and `rate_timing` from the currency table (1.5) and [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md), shows them for confirmation, and on the Owner's confirmation fixes all four and pushes `currency_fixed` with `tax_country` and `system_currency` to Mgmt (f-012) ([[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md)).
2. Settings shows the system currency read-only (f-004 `system_currency`).

### 1.2 Official rates

1. The task `fetch_exchange_rates` runs hourly in UTC and fetches the client's source when a new publication is due and not yet stored: `ecb_daily` the ECB euro reference rates (working days), `boc_daily` the Bank of Canada daily rates, `hmrc_monthly` HMRC's monthly rates through the UK Trade Tariff API. Each rate is appended to `exchange_rates` exactly as published.
2. `get_rate(from, to, date)` applies `rate_timing` to pick the publication (`calendar_month_of_issue`, `issue_date_or_closest_preceding`, `latest_before_issue` or `previous_working_day`), returns 1 for equal currencies, and triangulates through the source's base (EUR, CAD or GBP) in `Decimal`. It returns `rate_unpublished` when the publication the timing needs is not stored.
3. A fetch failure is retried at the next run; after 3 days without a new rate for a daily source the Owner is alerted (f-005 `register_alert("exchange_rates_stale")`).

### 1.3 Storefront currency

1. Settings → Storefront currency (Owner, Manager): mode (`system`, `single`, `region`), the nominated currency for `single` (a list of Stripe-supported currencies from the currency table), margin percent (default 0) and rounding: `none`, `whole` (to the nearest whole unit) or `ninety_nine` (up to the next .99).
2. `customer_currency(country)`: `system` gives the system currency; `single` the nominated currency; `region` the currency of the country in the currency table when Stripe supports it, else the system currency. The country is the visit country of f-033 (specification 1.4 step 1) or, for a contact or company, its address country; f-017 quotes and f-032 invoices use `customer_currency` of the contact or company.
3. The task `refresh_storefront_prices` runs hourly in UTC and acts once per local date (`config.storefront_prices_last_run`, f-004): for each currency in use (the nominated one, or for `region` every currency of the countries seen in the last 30 days) it computes each item's net price as system price × latest rate × (1 + margin). Where display is exclusive, the net price is rounded by the rule and stored with `tax_behavior` `exclusive` and no `tax_country`. For each UK or EU consumer country seen in the last 30 days (f-033 specification 1.4 step 2), the net price plus tax at that country's cached rate (f-033 `tax_display_cache`) is rounded by the rule and stored with `tax_behavior` `inclusive` and that `tax_country`, so the rounding applies to the price the customer sees. All amounts are in minor units. A currency or country first seen is computed on first use.
4. `price_in(item, currency, country, contact, quantity)` returns the row matching the currency and, for an inclusive-display country, that country. When product features have registered price rules with `register_price_rule(fn)` and the lowest system price any `fn(item, contact, quantity)` returns is below the item's own, `price_in` converts that price at the same row's rate, margin, rounding and tax display instead. `contact` and `quantity` are optional; without them the rule sees an anonymous visitor buying one. f-033 displays it and f-032 passes it to Checkout with its `tax_behavior`, so the amount charged equals the amount shown.

### 1.4 Valuation

1. At issue, f-032 calls `lock_valuation(document)`: `exchange_rate` and `exchange_rate_source` from `get_rate(currency, system_currency, issue date)`, `system_amount` and `tax_amount_system` computed in `Decimal` with half-up rounding to minor units. `rate_unpublished` refuses the issue with the retry notice "The official exchange rate for this date is not yet published".
2. A credit note copies its invoice's rate.
3. On a payment, f-032 records the amount received in the system currency from Stripe's balance transaction (or as entered for a manual payment); `realised_fx_gain_loss` is that amount less the invoice's system value of the part paid, recorded for f-035. A payment in the system currency has none.
4. A refund is made in the payment's currency for the amount the customer receives back; its system amount is Stripe's balance transaction.

### 1.5 The currency table

The release carries one fixed table, `currencies.json`, the single source for: each establishment country's currency, `rate_source` and `rate_timing`; each ISO 4217 currency's minor units and Stripe's special cases (zero-decimal and the ISK and UGX rules, [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md)); whether Stripe supports it; each country's currency; and the fixed factor against EUR that f-015 uses for sample amounts in a system currency other than GBP, EUR, USD and CAD (f-015 specification 1.1 step 2). It changes only with a release.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `set_tax_country` | Owner (onboarding) | Country | Currency, source, timing | `invalid`, `locked` |
| `get_storefront_settings`, `save_storefront_settings` | Owner, Manager | Mode, currency, margin, rounding | Settings | `invalid`, `unsupported_currency` |
| `price_in` | Anyone | Item, currency, country, contact, quantity | Price and tax behaviour | — |

Server-only: `get_rate`, `customer_currency`, `lock_valuation`, `register_price_rule`, the tasks `fetch_exchange_rates` and `refresh_storefront_prices` (both hourly).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `exchange_rates` | Valuation, prices | `fetch_exchange_rates` |
| `storefront_prices` | Display, Checkout | `refresh_storefront_prices` |
| `business_profile` currency fields (f-004) | Everywhere | Onboarding, Settings |
| Document and payment currency columns (f-032) | Accounts (f-035) | `lock_valuation`, payments |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| ECB, Bank of Canada, HMRC Trade Tariff API | Official rates | Retried hourly; stale alert after 3 days; documents in another currency wait for the rate |

## 5. Security

- Rate feeds are public and read-only; responses are parsed as data and checked for currency code and a positive decimal rate before storing.
- Only the server converts money, in `Decimal`; displayed prices are never trusted back from the client: Checkout amounts come from `price_in` on the server.

## 6. Text and languages

Amounts are formatted for the reader's language with the currency's symbol and minor units; the retry notice and settings texts are in all five languages.

## Links

- **Governs:** [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md) (exchange-rate service rules); [[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md) (currency fixed at onboarding); [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (minor units and special cases); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (stale rates alert); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (pushing the fixed currency to Mgmt); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (variant prices); [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) (rate sources and timings); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (fetching rates and refreshing prices); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (fetching official rates); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md).
- **Built from:** [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-034/shared-f-034-schema]]](C:/dev/project-library-global/shared-features/shared-f-034/shared-f-034-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-034/tests]]](C:/dev/project-library-global/shared-features/shared-f-034/tests.md).
- **Topics:** payments.
