---
title: "adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic"
doc-id: "mb-6278d6fd"
updated: "2026-12-28"
type: decision
tags: ["payments"]
aliases: ["mb-6278d6fd"]
---

# Stripe-Only Online Gateway and Mandatory Stripe Tax Basic

## Status
Ratified

## Context
- `Clients` operating in the UK, EU, US, and Canada sell to `Customers` worldwide across complex VAT, GST/HST/PST, and state economic nexus regimes.
- Supporting multiple online payment gateways or maintaining custom tax-rate and threshold tables inside `App2` creates dual-settlement edge cases and regulatory maintenance liability for `Mybizz-Live`.

## Decision
1. **Single Online Payment Gateway:**
   - Stripe Payments and Stripe Checkout constitute the sole online payment gateway across all `App4` instances of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom; no other online gateway is permitted.
   - `App4` continues to support manual offline payments (`bank_transfer`, `cash`) and commercial payment terms (e.g., Net 30 on invoice).
2. **Mandatory Stripe Tax Basic:**
   - Every `Client` of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom must connect its own Stripe account (`default_currency == system_currency`) and activate **Stripe Tax** for all online and offline sales. Mybizz works only with Stripe Tax Basic; Mybizz does not offer, set up or rely on Stripe Tax Complete.
   - Every sale is recorded in Stripe Tax exactly once: Stripe Checkout with automatic tax records an online sale and its Stripe refunds by itself; an invoice issued before payment is recorded by the application at issue (`POST /v1/tax/transactions/create_from_calculation`), and any Checkout session that pays it has automatic tax off; a credit note against an application-recorded sale is reversed with `POST /v1/tax/transactions/create_reversal`.
   - `App2` maintains zero custom tax-rate tables and zero custom nexus/threshold calculation tables.

## Authoritative Citations
- *UK Value Added Tax Act 1994, Schedule 1* (£90,000 rolling 12-month mandatory VAT registration threshold).
- *EU Council Directive 2006/112/EC, Art. 59c* & *EU VAT One Stop Shop (OSS)* (€10,000 EU-wide B2C distance-selling threshold; €0 threshold for non-EU sellers).
- *South Dakota v. Wayfair, Inc., 585 U.S. 162 (2018)* (US state-by-state economic nexus thresholds, typically $100,000 gross sales or 200 transactions; $500,000 in CA, NY, TX).
- *Canada Excise Tax Act (R.S.C., 1985, c. E-15), s. 148 & s. 211.11* (CAD $30,000 four-quarter small-supplier GST/HST threshold).
- *Stripe Tax documentation* (Checkout automatic tax, Tax Transactions API, threshold monitoring).

## Justification
- Restricting online payment to one gateway eliminates foreign-balance holding ambiguities and duplicate webhook infrastructure. Mandating Stripe Tax moves rate maintenance, threshold tracking and B2B tax-ID validation to a tax processor. Tax registration, returns and payment are the `Client`'s own responsibility.

## Links

- **Governs:** [[[default:policy-global/pol-stripe-payments-and-tax]]](C:/dev/project-library-global/policy-global/pol-stripe-payments-and-tax.md) (the client's tax responsibility); [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md) (payment and tax behaviour).
- **Uses:** [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (payments); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (Stripe settings).
- **Topics:** payments.
