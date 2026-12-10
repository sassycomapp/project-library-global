---
title: "adr-explicit-product-tax-code-per-catalog-item"
updated: "2026-12-10"
doc-id: "mb-5f8b01d8"
---

# Explicit Product Tax Code per Catalog Item

## Status
Ratified

## Context
- `Clients` of every Mybizz product sell mixed catalogs. A service business sells goods alongside services (a plumber sells parts, a yoga studio sells aromatherapy oils, a consultant sells learning materials). An online content service sells digital content. A shop sells physical goods for shipping or collection and digital products for download.
- Stripe Tax decides tax treatment from the product tax code on each line item. A service is not a digital product: "General - Services" and "General - Electronically Supplied Services" are different codes with different tax treatment and different country coverage.
- In countries where Stripe Tax covers digital products only, Stripe calculates no tax for services or physical goods.
- When no tax code is passed, Stripe falls back to the account's preset code, which the `Client` may have set to anything.

## Decision
1. **Item type on every catalog item, in every Mybizz product:**
   - Every catalog item carries an `item_type`: `service`, `physical_good` or `digital_product`. The `Client` chooses it per item. No Mybizz product restricts which item types its catalog holds.
2. **Default tax code from item type:**
   - `service` → `txcd_20030000` (General - Services).
   - `physical_good` → `txcd_99999999` (General - Tangible Goods).
   - `digital_product` → `txcd_10000000` (General - Electronically Supplied Services).
   - The `Client` may replace the default with a more specific code from Stripe's product tax code list. The chosen code is stored on the item.
3. **Explicit code on every line item:**
   - `App4` passes the item's tax code on every Stripe line item, so the Stripe account's preset code is never used.
4. **Fulfilment for physical goods:**
   - Each `physical_good` sale is either `shipping` or `collection`.
   - `shipping`: tax location is the `Customer`'s ship-to address.
   - `collection`: the line item carries a Stripe performance location (tax location of type `performance`) holding the `Client`'s collection address, wherever the tax code permits a performance location.
5. **Services performed at the `Client`'s premises:**
   - A `service` delivered in person at a `Client` location carries that location as its performance location, wherever the tax code permits it. Services delivered at the `Customer`'s location or remotely use the `Customer`'s address.
   - Digital product codes never carry a performance location.
6. **Selling destinations:**
   - Mybizz blocks no `Customer` country.
   - Physical goods ship only to the countries the `Client` selects.
   - Settings warns the `Client` where Stripe Tax calculates no tax for an item type it sells, and where it holds no active registration.

## Authoritative Citations
- *Stripe documentation — Product tax codes* (`txcd_20030000`, `txcd_99999999`, `txcd_10000000`; preset code used when none is specified).
- *Stripe documentation — Countries supported by Stripe Tax* ("All PTCs" versus "Digital products" coverage).
- *Stripe documentation — Tax location for in-person sales* (performance location for goods received at a store and for eligible services; not for digital product codes).

## Justification
- Taking the tax code from the item, not from the Mybizz product, lets every `Client` sell services, goods and digital products correctly from one catalog. Passing the code explicitly removes any dependence on the Stripe account's preset. Using the collection address for collected goods taxes the sale where the `Customer` takes the goods.

## Related Documents
- [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation.md)
- [[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md)
- [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md)
- [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md)
