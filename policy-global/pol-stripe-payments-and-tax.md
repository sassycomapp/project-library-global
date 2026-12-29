---
title: "pol-stripe-payments-and-tax"
updated: "2026-12-28"
doc-id: "mb-bfea3ac2"
type: policy
tags: ["payments", "personal data and law"]
aliases: ["mb-bfea3ac2"]
---
# Policy — Stripe Payments and Tax

**Binding.** Mybizz-Subs, Mybizz-CS and Mybizz-Ecom conform. No exceptions without a ratified ADR.

**How it is built:** [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md). **Values:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md).

---

## Rules

| Id | Rule | Enforced by |
|---|---|---|
| R-01 | Stripe is the only online payment provider. No code, credential or setting for any other provider exists. | Code review; T-01 |
| R-02 | Each `Client` uses its own Stripe account. Mybizz holds no Stripe account for `Clients`, uses no Stripe Connect and never routes or controls `Client` money. | No Connect code; T-02 |
| R-03 | Only restricted keys are accepted, held only in the Vault, entered only by the `Owner` with a fresh second factor. | Key-entry validation; T-03, T-08, T-09 |
| R-04 | A `Client` is eligible for card payment only while Stripe confirms the account can take charges, and the account country and currency match the business. Stripe decides business eligibility; Mybizz never overrides it. | Conditions A-2 to A-4; T-04, T-13 |
| R-05 | Stripe Tax is on for every sale. Card payment is unavailable while Stripe Tax is not active. | Condition A-5; T-06 |
| R-06 | A business that declares itself tax-registered in its own country must hold that registration in Stripe Tax. A business that declares itself not registered acknowledges that no tax is charged until a registration is added. | Onboarding rule; condition A-7; T-28, T-29 |
| R-07 | Every Stripe message is verified and processed once. | Webhook handler; T-11, T-12 |
| R-08 | Every item and line carries an item type and a tax code; a service is never coded as a digital product by default. | Defaults in code; T-15, T-16 |
| R-09 | Every sale is recorded in Stripe Tax exactly once. | Recording routes; T-16, T-18, T-19, T-22 |
| R-10 | Customers pay only by Stripe Checkout (card online, or by QR code at the counter), cash, or bank transfer to the `Client`'s own account; Mybizz-Subs memberships may also be paid by Stripe Direct Debit. | Payment screens; T-20 to T-24 |
| R-11 | Registration, filing, payment of tax and tax advice are the `Client`'s responsibility. Mybizz never presents Stripe Tax as full tax compliance. Mybizz works only with Stripe Tax Basic and does not offer, set up or rely on Stripe Tax Complete. | Notices N-10, N-13; T-10 |
| R-12 | No `Customer` country is blocked. The `Client` is warned where tax is not calculated. | Notice N-12; T-10 |
| R-13 | The `Client` is liable for its own Stripe account, its tax codes, its prices, its refunds and disputes, and Stripe's and partners' charges. | Legal acknowledgement at onboarding ([[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md)) |

## Links

- **Governs:** [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md) (requirements).
- **Uses:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (settings); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (terms and acceptance).
- **Topics:** payments; personal data and law.
