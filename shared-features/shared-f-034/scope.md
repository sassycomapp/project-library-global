---
title: "shared-f-034-scope"
updated: "2026-12-28"
doc-id: "mb-5c7cc8ee"
type: feature
tags: ["payments"]
aliases: ["mb-5c7cc8ee"]
---
# shared-f-034 — Scope

## Purpose

Keeps the client's books in one fixed currency while letting customers see and pay in the currency the client chooses: official exchange rates for every document, daily converted shop prices, and exact records of what each sale was worth in the system currency.

## Parts

- .1 System currency and rate source
- .2 Official exchange rates
- .3 Storefront currency
- .4 Document and payment valuation
- .5 The currency table

## Rules

1. The system currency is the currency of `tax_country` (one of the establishment zones of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) section 2), set at onboarding and fixed once confirmed, with `rate_source` and `rate_timing` derived from the country ([[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md)). Books, reports, figures and tax returns are in the system currency.
2. The client prices every service, package and product in the system currency, excluding tax.
3. Official rates are fetched once per publication of the client's source and stored exactly as published; a pair not quoted by the source is triangulated through the source's base currency in exact decimal arithmetic; equal currencies have rate 1.
4. The storefront currency mode is `system`, `single` (one currency the client nominates) or `region` (the currency of the customer's country, else the system currency). Only currencies Stripe supports are offered.
5. Prices in another currency are recalculated once per local day from the system price at the latest official rate, with the client's margin and rounding; rounding applies to the price the customer sees, tax included where display is inclusive (f-033). Checkout charges the displayed amount in that currency; Stripe Adaptive Pricing and conversion at checkout are never used.
6. Each booking, order, quote, invoice and payment carries the customer's currency; every amount on it is in that currency, in whole minor units.
7. An invoice or credit note locks its exchange rate (by `rate_timing`), system amount and tax in the system currency at issue; issue is refused with a retry notice while the needed rate is not yet published.
8. A payment records the amount actually received in the system currency; the difference from the invoice's locked value is a realised exchange gain or loss for the accounts (f-035).
9. A refund is paid in the currency the customer paid in.
10. Only the Owner and Managers change the storefront currency settings.

## Limits

- No foreign-currency balances, no currency hedging, no conversion at checkout, no change of system currency (a new instance is needed). Mybizz-FDA does not sell and does not use f-034.

## Depends on

- f-003 onboarding; f-004 settings; f-015 sample amounts; f-017 quotes; f-031, f-040 and product features: records carrying `currency`; f-032 invoices and payments; f-033 the visit country; f-035 the accounts.

## Links

- **Governs:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (establishment zones).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (onboarding); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (settings); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample amounts); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (quotes); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (records carrying a currency); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (records carrying a currency); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (invoices and payments); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (the visit country); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md) (the accounts); [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) (rate source and timing).
- **Tested by:** [[[default:shared-features/shared-f-034/tests]]](C:/dev/project-library-global/shared-features/shared-f-034/tests.md).
- **Topics:** payments.
