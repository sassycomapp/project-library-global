---
title: "adr-explicit-product-tax-code-per-catalog-item"
updated: "2026-12-28"
doc-id: "mb-5f8b01d8"
type: feature
tags: ["payments"]
aliases: ["mb-5f8b01d8"]
---

# Explicit Product Tax Code per Catalog Item

## Status
Ratified

## Context
- `Clients` of Mybizz-CS and Mybizz-Ecom sell mixed catalogs. A service business sells goods alongside services (a plumber sells parts, a yoga studio sells aromatherapy oils, a consultant sells learning materials). An online content service sells digital content. A shop sells physical goods for shipping or collection and digital products for download.
- Stripe Tax decides tax treatment from the product tax code on each line item. A service is not a digital product: "General - Services" and "General - Electronically Supplied Services" are different codes with different tax treatment and different country coverage.
- In countries where Stripe Tax covers digital products only, Stripe calculates no tax for services or physical goods.
- When no tax code is passed, Stripe falls back to the account's preset code, which the `Client` may have set to anything.

## Decision
1. **Item type on every sold item and every line:**
   - Every service, package and product carries an item type: `service`, `physical` or `digital`. Services and packages are `service`; a product's type is `products.kind`.
   - Every invoice line, quote line and order line carries the item type of what it sells. A line typed by hand (a plumber's parts on a job invoice) takes the item type the team member chooses.
2. **Default tax code from item type:**
   - `service` → `txcd_20030000` (General - Services).
   - `physical` → `txcd_99999999` (General - Tangible Goods).
   - `digital` → `txcd_10000000` (General - Electronically Supplied Services).
   - The `Client` may replace the default with a more specific code from Stripe's product tax code list. The chosen code is stored on the item and copied to each line.
3. **Explicit code on every line item:**
   - `App4` passes the line's tax code on every Stripe line item and every Stripe Tax calculation, so the Stripe account's preset code is never used.
4. **Hand-over of physical goods:**
   - Each `physical` line is handed over at the counter, collected, or shipped (Mybizz-Ecom only).
   - `counter` and `collection`: the line carries a Stripe performance location (tax location of type `performance`) holding the `Client`'s address where the `Customer` takes the goods, wherever the tax code permits a performance location.
   - `shipping`: tax location is the `Customer`'s ship-to address.
5. **Services performed at the `Client`'s premises:**
   - A `service` delivered in person at a `Client` location carries that location as its performance location, wherever the tax code permits it. Services delivered at the `Customer`'s location or remotely use the `Customer`'s address.
   - `digital` lines never carry a performance location and use the `Customer`'s address.
6. **Selling destinations:**
   - Mybizz blocks no `Customer` country.
   - Physical goods ship only to the countries the `Client` selects.
   - Settings warns the `Client` where Stripe Tax calculates no tax for an item type it sells, and where it holds no active registration.

## Authoritative Citations
- *Stripe documentation — Product tax codes* (`txcd_20030000`, `txcd_99999999`, `txcd_10000000`; preset code used when none is specified).
- *Stripe documentation — Countries supported by Stripe Tax* ("All PTCs" versus "Digital products" coverage).
- *Stripe documentation — Tax location for in-person sales* (performance location for goods received at a store and for eligible services; not for digital product codes).

## Justification
- Taking the tax code from the item and line, not from the Mybizz product, lets every `Client` sell services, goods and digital products correctly from one catalog and on one invoice. Passing the code explicitly removes any dependence on the Stripe account's preset. Using the `Client`'s address for goods taken at the counter or collected taxes the sale where the `Customer` takes the goods.

## Related Documents
- [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md)
- [[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md)
- [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md)
- [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md)
- [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md)

## Links

- **Governs:** [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (Stripe Tax is the only tax engine).
- **Uses:** [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (the tax rules that carry out this decision); [[[default:shared-features/shared-f-033/specification]]](C:/dev/project-library-global/shared-features/shared-f-033/specification.md) (item types, codes and hand-over).
- **Topics:** payments.
