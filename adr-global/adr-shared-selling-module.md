---
title: "adr-shared-selling-module"
updated: "2026-12-10"
doc-id: "mb-a01ffdfd"
---

# Shared Selling Module for Mybizz CS and Mybizz Shop

## Status
Ratified

## Context
- Service businesses on Mybizz CS commonly sell goods and digital items as well as services: a studio with a retail shelf of 100 products, a content creator selling downloadable ready-made solutions with service packages, a plumber selling parts on a job invoice.
- Mybizz Shop already defines a catalogue with physical and digital products (F-S01), stock per location (F-S03), orders created online or by team members for in-person customers (F-S07), collection from the `Client`'s own location and digital download links (F-S08).
- Every Mybizz application is a common part and a trade part. The trade part may use the common part; the common part never uses the trade part, and no common table links to a trade table. The catalogue, stock and order tables link to shop-only tables (sales zones, delivery options, carts), so they are trade tables.
- An application applies the tables and columns it needs from the authoritative schema and records them in its own schema scope file.
- Mybizz Front Desk Assistant takes no payments.

## Decision
1. **One selling module, shared:**
   - The catalogue (F-S01), stock (F-S03), orders including counter sales (F-S07), collection and digital downloads (F-S08) form one selling module of the trade part.
   - Mybizz CS and Mybizz Shop both apply the selling module. The project template carries it as a shared trade module. Mybizz Front Desk Assistant does not apply it.
   - Mybizz CS applies the selling tables without their shipping-only columns, as listed in its schema scope file. The tables, their names and the feature numbers F-S01, F-S03, F-S07 and F-S08 stay as the authoritative schema defines them.
2. **Shop-only features:** Shipping and courier delivery, carts for shipped orders, shipments, returns of shipped goods, discounts, price lists, product feeds, gift cards and credit accounts belong to Mybizz Shop alone. A `Client` that posts goods to `Customers` uses Mybizz Shop.
3. **Every sale starts as a Mybizz record:** A booking, order, package or invoice is created in Mybizz before any payment. One sale may mix services, packages, physical goods and digital items, each line with its own item type and tax code ([[[default:adr-global/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/adr-global/adr-explicit-product-tax-code-per-catalog-item.md)).
4. **Three ways to pay, the same in Mybizz CS and Mybizz Shop:**
   - **Online:** Stripe Checkout, hosted by Stripe.
   - **At the counter by card:** a QR code that opens Stripe Checkout on the `Customer`'s own phone, available to every `Client` with no hardware; or a Stripe smart card reader driven from the server, which the `Client` buys if it chooses. Tap to Pay is not offered, because it needs a native phone application.
   - **Cash, cheque and bank transfer:** recorded by a team member. Bank transfers go to the `Client`'s own bank account, shown on the invoice; Stripe's bank-transfer service is not used.
5. **Tax recorded once:** Every sale is recorded in Stripe Tax exactly once, by Stripe Checkout for an online or QR payment, and by the Stripe Tax API for a card-reader sale and for a sale paid by cash, cheque or bank transfer ([[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation.md)).
6. **No recurring billing:** Recurring retainers and subscriptions are outside Mybizz CS and Mybizz Shop and belong to a separate Mybizz business. A service contract is sold as a package, a fixed-price order or an accepted quote.

## Authoritative Citations
- *Stripe documentation — Terminal* (server-driven integration for smart readers; Tap to Pay only through the iOS, Android and React Native SDKs; a Location required for every reader).
- *Stripe documentation — Stripe Tax for payments outside Stripe* (Tax Calculations and Tax Transactions API for sales paid by other means).
- *Stripe documentation — Bank transfers* (customer-balance currencies by country; no Canadian-dollar account).

## Justification
- Sharing Mybizz Shop's proven selling structure gives Mybizz CS a catalogue, stock, counter sales and downloads without a second design, and keeps the common/trade rule intact. Three payment routes that are identical in every application and every zone keep one rule for the build and for `Clients`. The QR route gives every `Client` card payment at the counter without hardware or a native application. Bank transfers to the `Client`'s own account work the same way in the UK, the EU, the US and Canada.

## Related Documents
- [[[default:adr-global/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/adr-global/adr-explicit-product-tax-code-per-catalog-item.md)
- [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md)
- [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md)
- [[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md)
- [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md)
- [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md)
