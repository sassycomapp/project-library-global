---
title: "shared-f-033-scope"
updated: "2026-12-28"
doc-id: "mb-a71fa4ad"
type: feature
tags: ["payments", "personal data and law"]
aliases: ["mb-a71fa4ad"]
---
# shared-f-033 — Scope

## Purpose

Charges the right tax on every sale without the client keeping any tax table: Stripe Tax Basic, on the client's own Stripe account, works out each rate from what is sold and where, records each sale for the client's tax returns, and Mybizz shows prices the way each market expects.

## Parts

- .1 Tax codes and item types
- .2 Tax calculation and recording
- .3 Business tax numbers and reverse charge
- .4 Price display and the checkout country
- .5 Tax settings and the onboarding tax question

## Rules

1. Stripe Tax Basic is the only tax engine. The instance holds no tax rate, threshold or nexus table; tax registration, returns and payment are the client's own responsibility, and Settings says so (notice N-13).
2. Every service, package and product carries an item type (`service`, `physical`, `digital`) and a Stripe tax code: the default of its item type ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.1) unless the client picks a more specific code. Every line copies both, and the code is passed explicitly on every Stripe line and calculation.
3. Each line's tax location follows [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.2: a performance location where goods are taken or a service is given at the client's premises and the code allows one, otherwise the customer's address.
4. Each sale is recorded in Stripe Tax exactly once, by the route of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.3; a refund or credit note reverses it the same way.
5. A business customer's tax number is held on its company (f-017), entered by the team or in the portal, never at Checkout, and checked by Stripe; only a number Stripe reports as verified (or where Stripe offers no check) is used. Where Stripe Tax applies reverse charge, the invoice states it and records `reverse_charge`.
6. Prices to UK and EU consumers show tax included; prices elsewhere, and to a business with a verified tax number in another country, show tax excluded. The included figure comes from a cached Stripe Tax calculation per customer country and tax code, made again after 30 days, and at once when the client's tax registrations change.
7. The customer's country is confirmed before Checkout and locked on the session; a different billing or shipping country after payment flags the sale for the client's review.
8. A tax calculation for a quote or invoice is made when it is sent or issued and stored with its Stripe id; a quote's calculation is used on acceptance only while Stripe still holds it (at most 90 days, f-017 rule 6).
9. Onboarding asks once whether the business is tax-registered in its own country ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 7.4); Settings → Payment Gateway shows Stripe Tax status, registrations and coverage warnings, read-only, with a link to Stripe ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) 9.3).
10. Invoices, quotes and receipts show the business's tax label and tax registration number (f-004) and, per line, the tax rate and amount.

## Limits

- Stripe Tax Complete (filing) is not offered or used. No tax is calculated for any sale outside Stripe Tax; where Stripe Tax calculates none, Settings warns (N-12). Mybizz-FDA does not sell and does not use f-033.

## Depends on

- f-003 the onboarding tax question; f-004 tax label and number; f-012 usage; f-017 companies and quotes; f-031, f-038 and product package features: item types and codes; f-032 invoices, Checkout and refunds; f-034 currencies; f-040 orders.

## Links

- **Governs:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (tax codes, locations and recording routes).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the onboarding tax question); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (tax label and number); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (usage); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (companies and quotes); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (item types and codes on services); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (item types and codes on products); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (invoices, Checkout and refunds); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (currencies); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (orders).
- **Tested by:** [[[default:shared-features/shared-f-033/tests]]](C:/dev/project-library-global/shared-features/shared-f-033/tests.md).
- **Topics:** payments; personal data and law.
