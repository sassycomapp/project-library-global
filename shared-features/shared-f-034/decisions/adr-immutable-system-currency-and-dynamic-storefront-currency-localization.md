---
title: "adr-immutable-system-currency-and-dynamic-storefront-currency-localization"
doc-id: "mb-82e9e90b"
updated: "2026-12-28"
type: feature
tags: ["payments", "website pages"]
aliases: ["mb-82e9e90b"]
---

# Immutable System Currency and Dynamic Storefront Currency Localization

## Status
Ratified

## Context
- `Clients` report taxes and maintain books in one home functional currency while selling internationally to `Customers` across Stripe-supported jurisdictions.
- `App2` requires deterministic storefront currency presentation and gateway settlement rules that prevent conversion drift and preserve accounting integrity.

## Decision
1. **Immutable `system_currency`:**
   - `Client` nominates its country of operation (`tax_country`) once during onboarding. `system_currency` (`ISO 4217`) is the tax currency of that country. Both settings lock permanently upon confirmation.
   - `Client` enters and stores all base catalog prices in `system_currency`, excluding tax (`system_price`).
2. **Storefront Currency Display Modes (`App4` Dashboard Setting):**
   - `Client` selects one of three storefront presentation modes in the Storefront Currency settings of the `App4` Dashboard. Access to the setting is governed by role-based access control (Owner and Manager).
   - Every currency offered to a `Customer`, in any mode, is a currency that Stripe supports (Stripe's list of supported currencies: `https://docs.stripe.com/currencies`).
   - The modes:
     - **System Currency Only:** All `Visitors` and `Customers` view and pay in `system_currency`.
     - **Single Nominated Currency:** All `Visitors` and `Customers` view and pay in one `Client`-selected currency from the currencies Stripe supports.
     - **Customer-Region Currency:** `Visitors` and `Customers` view and pay in the currency of their region (resolved via geolocation or country selector, falling back to `system_currency` if Stripe does not support that currency).
3. **Dynamic Daily Conversion & Checkout Settlement:**
   - Non-system catalog prices recalculate dynamically every 24 hours from `system_price` using the `Client`'s assigned statutory FX feed plus optional `Client`-configured commercial rounding/margin parameters (`Option A`).
   - Stripe Checkout charges the `Customer` in the displayed localized currency and converts funds at capture into the `Client`'s `system_currency` settlement balance; Stripe Adaptive Pricing and checkout-time gateway currency conversion are prohibited.

## Authoritative Citations
- *IAS 21, paras. 8–12 & 35–37* (Functional currency determination and restriction on arbitrary functional currency changes).
- *US GAAP ASC 830-10-45* (Functional currency rules).
- *UK FRS 102, §30.2–30.5* (Functional currency measurement).
- *ISO 4217* (Currency codes and minor-unit definitions) & *ISO 3166-1 alpha-2* (Country codes).

## Justification
- Locking `system_currency` prevents historical ledger distortion across accounting periods. Charging in the `Customer`'s displayed currency eliminates checkout price shock, while settling in `system_currency` ensures every Stripe payout matches the `Client`'s domestic tax-reporting currency.

## Links

- **Uses:** [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (the currency rules that carry out this decision); [[[default:shared-features/shared-f-034/specification]]](C:/dev/project-library-global/shared-features/shared-f-034/specification.md) (how prices are converted and locked); [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) (official rate sources).
- **Topics:** payments; website pages.
