---
title: "adr-shared-selling-module"
updated: "2026-12-28"
doc-id: "mb-a01ffdfd"
type: decision
tags: ["payments", "website pages"]
aliases: ["mb-a01ffdfd"]
---

# Shared Selling Module for Mybizz-CS and Mybizz-Ecom

## Status
Ratified

## Context
- Service businesses on Mybizz-CS commonly sell goods and digital items as well as services: a studio with a retail shelf of 100 products, a content creator selling downloadable ready-made solutions with service packages, a plumber selling parts on a job invoice.
- Mybizz-Ecom defines a catalogue with physical and digital products (f-038), stock per location (f-039), orders created online or by team members for in-person customers (f-040), collection from the `Client`'s own location and digital download links (f-041).
- Every Mybizz application is a common part and a trade part. The trade part may use the common part; the common part never uses the trade part, and no common table links to a trade table. The catalogue, stock and order tables link to Ecom-only tables (sales zones, delivery options, carts), so they are trade tables.
- An application applies, whole, the tables of each feature and part it uses.
- Mybizz Front Desk Assistant takes no payments.

## Decision
1. **One selling module, shared:**
   - The catalogue (f-038), stock (f-039), orders including counter sales (f-040), collection and digital downloads (f-041) form one selling module of the trade part.
   - Mybizz-Subs, Mybizz-CS and Mybizz-Ecom apply the selling module. Its design is held once in `project-library-global`, and each of the three applications builds it the same way. Mybizz Front Desk Assistant does not apply it.
   - Mybizz-CS applies the selling tables whole and leaves their shipping columns unused. The tables, their names and the feature numbers f-038 to f-041 stay as the features' `{folder}-schema.md` and the suite feature register define them.
2. **Ecom-only features:** Carts and the storefront, returns of shipped goods, discounts, price lists, product feeds and gift cards belong to Mybizz-Ecom alone. Shipping (f-042, through Easyship) belongs to Mybizz-Ecom and Mybizz-Subs (subscription boxes). A `Client` of Mybizz-CS that posts goods to `Customers` uses Mybizz-Ecom.
3. **Every sale starts as a Mybizz record:** A booking, order, package or invoice is created in Mybizz before any payment. One sale may mix services, packages, physical goods and digital items, each line with its own item type and tax code ([[[default:shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item.md)).
4. **Three ways to pay, the same in Mybizz-Subs, Mybizz-CS and Mybizz-Ecom:**
   - **Online:** Stripe Checkout, embedded in the instance's own page ([[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) section 3.3).
   - **At the counter by card:** a QR code that opens Stripe Checkout on the `Customer`'s own phone, available to every `Client` with no hardware. Card readers are not used, and Tap to Pay is not offered, because it needs a native phone application.
   - **Cash and bank transfer:** recorded by a team member. Bank transfers go to the `Client`'s own bank account, shown on the invoice; Stripe's bank-transfer service is not used.
5. **Tax recorded once:** Every sale is recorded in Stripe Tax exactly once: by Stripe Checkout with automatic tax when it is paid online or by QR code with no invoice issued first, and by the Stripe Tax API when the invoice is issued before payment, however it is paid ([[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md)).
6. **No recurring billing:** Recurring retainers and subscriptions are outside Mybizz-CS and Mybizz-Ecom and belong to a separate Mybizz business. A service contract is sold as a package, a fixed-price order or an accepted quote.

## Authoritative Citations
- *Stripe documentation — Terminal* (Tap to Pay only through the iOS, Android and React Native SDKs).
- *Stripe documentation — Stripe Tax for payments outside Stripe* (Tax Calculations and Tax Transactions API for sales paid by other means).
- *Stripe documentation — Bank transfers* (customer-balance currencies by country; no Canadian-dollar account).

## Justification
- One selling module, designed once in `project-library-global`, gives Mybizz-CS a catalogue, stock, counter sales and downloads without a second design, and keeps the common/trade rule intact. Three payment routes that are identical in every application and every zone keep one rule for the build and for `Clients`. The QR route gives every `Client` card payment at the counter without hardware or a native application. Bank transfers to the `Client`'s own account work the same way in the UK, the EU, the US and Canada.

## Related Documents
- [[[default:shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item]]](C:/dev/project-library-global/shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item.md)
- [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md)
- [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md)
- [[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md)
- [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md)
- [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md)

## Links

- **Governs:** [[[default:adr-global/adr-common-and-trade-modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md) (the trade part rule); [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (tax recorded once); [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) (the client's own account).
- **Uses:** [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (the catalogue); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md) (stock); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (orders and counter sales); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md) (collection and downloads); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md) (shipping for Ecom and Subs); [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (embedded and QR Checkout); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (the selling tables); [[[default:anvil-docs/integrations/stripe/_index]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/_index.md) (Anvil's Stripe pages).
- **Topics:** payments; website pages.
