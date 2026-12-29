---
title: "adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock"
doc-id: "mb-229da5ad"
updated: "2026-12-28"
type: decision
tags: ["payments", "website pages"]
aliases: ["mb-229da5ad"]
---

# Statutory Tax-Inclusive vs. Tax-Exclusive Storefront Pricing and Checkout Country Lock

## Status
Ratified

## Context
- Consumer protection laws in the UK and EU mandate VAT-inclusive retail price display, whereas US and Canadian commercial conventions display tax-exclusive prices and add tax at checkout.
- Passing VAT-inclusive prices into Stripe Tax without aligning storefront display rates and locking `Customer` country risks net-revenue distortion and tax-rate mismatches.

## Decision
1. **Storefront Tax Display Rules:**
   - **UK and EU Consumers (`B2C`):** Catalog prices display **VAT-inclusive**, calculated from a cached Stripe Tax nominal calculation per `(customer_country, tax_code)`, made again after 30 days and when tax registrations change, and pass `tax_behavior: 'inclusive'` to Stripe Checkout.
   - **US, Canada, Rest of World & Validated Cross-Border `B2B`:** Catalog prices display **tax-exclusive** and pass `tax_behavior: 'exclusive'` to Stripe Checkout.
2. **Checkout Country Confirmation & Lock:**
   - `Customer` country is confirmed prior to Stripe Checkout session creation (`shipping_address_collection.allowed_countries = [country]` for physical goods; mandatory billing address for all sales).
   - Post-payment discrepancies between confirmed country and Stripe billing/shipping country flag the order for `Client` review prior to fulfilment.

## Authoritative Citations
- *UK Price Marking Order 2004 (SI 2004/102)* (Mandatory VAT-inclusive consumer pricing in Great Britain).
- *EU Directive 98/6/EC, Art. 2* (Mandatory selling-price transparency inclusive of VAT and all taxes for EU consumers).
- *EU Council Directive 2006/112/EC, Art. 196* (Cross-border B2B reverse-charge mechanism).

## Justification
- Satisfies UK and EU consumer-protection statutes without maintaining custom VAT-rate tables in `App2`, prevents `Customer` tax manipulation via checkout country switching, and guarantees exact parity between displayed storefront prices and Stripe Checkout totals.

## Links

- **Governs:** [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md) (tax behaviour).
- **Uses:** [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax and price display); [[[default:shared-features/shared-f-033/specification]]](C:/dev/project-library-global/shared-features/shared-f-033/specification.md) (display and country lock); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (tax behaviour and locations).
- **Topics:** payments; website pages.
