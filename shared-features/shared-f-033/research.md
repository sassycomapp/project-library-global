---
title: "shared-f-033-research"
updated: "2026-12-28"
doc-id: "mb-7e0e8f4a"
type: feature
tags: ["payments", "outside services"]
aliases: ["mb-7e0e8f4a"]
---
# Mybizz Tax Provider Research

What the public documentation of Stripe states about the points that [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) and [[[default:shared-features/shared-f-033/specification]]](C:/dev/project-library-global/shared-features/shared-f-033/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Tax calculations | A calculation expires after 90 days and can take a performance location. Tax codes are listed by `GET /v1/tax_codes` | https://docs.stripe.com/api/tax/transactions/create_from_calculation.md ; https://docs.stripe.com/api/tax/calculations/create.md ; https://docs.stripe.com/api/tax_codes/list.md | Yes |
| Tax numbers | A tax ID's status is `pending`, `verified`, `unverified` or `unavailable`; Australian ABN, EU VAT and UK VAT numbers are checked | https://docs.stripe.com/billing/customer/tax-ids.md | Yes |
| Stripe Tax prices | Where the business is registered: by the API about £0.38 a transaction, with 10 calculation calls, then about £0.04 a call, every calculation call charged; 0.5% through Checkout. Free calculations in test mode are not stated | https://stripe.com/tax/pricing ; https://support.stripe.com/questions/understanding-stripe-tax-pricing | Yes |
| Tax record of a Checkout payment | Its tax transaction is found by `GET /v1/tax/associations/find?payment_intent=`, with the beta header `payment_intent_with_tax_api_beta=v1` (a preview); no other API route is documented | https://docs.stripe.com/api/tax/associations/find.md | No: confirm in test mode |
| Tax on a lost dispute | Stripe Tax does not reduce the recorded tax for a lost dispute by itself | https://docs.stripe.com/tax/reports.md | Yes |
| Restricted keys | A restricted key (`rk_`) takes a permission per resource, Checkout Sessions, Tax, Disputes, Files and Webhook Endpoints among them. Whether it can read its own account object, and which permission reads Tax Associations, are not stated | https://docs.stripe.com/keys/restricted-api-keys.md ; https://docs.stripe.com/keys/permissions-reference.md | No: confirm in test mode |

## 2. Design consequences

- The instance reverses the tax of a lost or accepted dispute itself, for a Checkout sale too (specification 1.2 step 4).
- Each price-display calculation is a paid call on the client's Stripe account, so a pair is calculated again only after 30 days or a change of registrations (specification 1.4 step 2).

## 3. To confirm in the Stripe account

1. A reversal against a Checkout sale's tax transaction.
2. How test-mode and live calculation calls appear on the Stripe bill.

## Links

- **Topics:** payments; outside services.
