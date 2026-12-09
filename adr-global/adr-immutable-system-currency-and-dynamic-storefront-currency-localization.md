---
title: "adr-immutable-system-currency-and-dynamic-storefront-currency-localization"
doc-id: "mb-82e9e90b"
updated: "2026-12-09"
---

# Immutable System Currency and Dynamic Storefront Currency Localization

## Status
Ratified

## Context
- `Clients` report taxes and maintain books in one home functional currency while selling internationally to `Customers` across Stripe-supported jurisdictions.
- `App2` requires deterministic storefront currency presentation and gateway settlement rules that prevent conversion drift and preserve accounting integrity.

## Decision
1. **Immutable `system_currency`:**
   - `Client` selects `tax_country` once during onboarding. `system_currency` (`ISO 4217`) is derived from `tax_country`. Both settings lock permanently upon confirmation.
   - `Client` enters and stores all base catalog prices in `system_currency`, excluding tax (`system_price`).
2. **Storefront Currency Display Modes (`App4` Dashboard Setting):**
   - `Client` selects one of three storefront presentation modes:
     - **System Currency Only:** All `Visitors` and `Customers` view and pay in `system_currency`.
     - **Single Nominated Currency:** All `Visitors` and `Customers` view and pay in one `Client`-selected currency from the eligible universe.
     - **Customer-Region Currency:** `Visitors` and `Customers` view and pay in their regional currency (resolved via geolocation or country selector, falling back to `system_currency` if ineligible).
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
