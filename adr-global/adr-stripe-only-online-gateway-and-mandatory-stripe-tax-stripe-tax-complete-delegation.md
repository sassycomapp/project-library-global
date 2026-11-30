---
title: "adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation"
doc-id: "mb-6278d6fd"
updated: "2026-11-30"
---

# Stripe-Only Online Gateway and Mandatory Stripe Tax / Stripe Tax Complete Delegation

## Status
Ratified

## Context
- `Clients` operating in the UK, EU, US, and Canada sell to `Customers` worldwide across complex VAT, GST/HST/PST, and state economic nexus regimes.
- Supporting multiple online payment gateways (`PayPal`) or maintaining custom tax-rate and threshold tables inside `App2` creates dual-settlement edge cases and regulatory maintenance liability for `Mybizz-Live`.

## Decision
1. **Single Online Payment Gateway:**
   - Stripe Payments and Stripe Checkout constitute the sole online payment gateway across all `App4` instances (`PayPal` permanently discontinued).
   - `App4` continues to support manual offline payments (`bank_transfer`, `cheque`) and commercial payment terms (e.g., Net 30 on invoice).
2. **Mandatory Stripe Tax & Stripe Tax Complete:**
   - Every `Client` must connect its own Stripe account (`settlement_currency == system_currency`), activate **Stripe Tax** across all online and off-Stripe/offline invoices (`POST /v1/tax/transactions/create_from_calculation`), and subscribe to **Stripe Tax Complete**.
   - `App2` maintains zero custom tax-rate tables and zero custom nexus/threshold calculation tables.

## Authoritative Citations
- *UK Value Added Tax Act 1994, Schedule 1* (£90,000 rolling 12-month mandatory VAT registration threshold).
- *EU Council Directive 2006/112/EC, Art. 59c* & *EU VAT One Stop Shop (OSS)* (€10,000 EU-wide B2C distance-selling threshold; €0 threshold for non-EU sellers).
- *South Dakota v. Wayfair, Inc., 585 U.S. 162 (2018)* (US state-by-state economic nexus thresholds, typically $100,000 gross sales or 200 transactions; $500,000 in CA, NY, TX).
- *Canada Excise Tax Act (R.S.C., 1985, c. E-15), s. 148 & s. 211.11* (CAD $30,000 four-quarter small-supplier GST/HST threshold).
- *Stripe Tax & Stripe Tax Complete Specifications* (Unified online/offline tax transaction logging, threshold monitoring, and filing delegation).

## Justification
- Discontinuing `PayPal` eliminates foreign-balance holding ambiguities and duplicate webhook infrastructure. Mandating Stripe Tax and Stripe Tax Complete transfers continuous rate maintenance, threshold tracking, B2B tax-ID validation, and statutory tax filing to a certified tax processor and the `Client`, removing legal and maintenance liability from `Mybizz-Live`.
