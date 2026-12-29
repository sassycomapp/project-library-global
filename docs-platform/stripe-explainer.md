---
title: "stripe-explainer"
updated: "2026-12-28"
doc-id: "mb-1bea241b"
type: specification
tags: ["payments"]
aliases: ["mb-1bea241b"]
---

# Stripe Explainer

How Mybizz-Subs, Mybizz-CS and Mybizz-Ecom take payments and handle tax, and why the design is built this way. Settings and values are in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md); the technical working is in [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md).

## 1. What the system is

Every `Client` of Mybizz-Subs, Mybizz-CS or Mybizz-Ecom takes card payments through Stripe and has tax worked out by Stripe Tax. Stripe is the one online payment provider. Mybizz Front Desk Assistant takes no payments.

## 2. Why Stripe, and only Stripe

- One provider means one way of paying, one way of recording tax and one set of tests, the same for every `Client` in the UK, the EU, the US and Canada.
- Stripe Tax works out the right tax rate for each sale and keeps the record a `Client` needs for tax returns, so Mybizz keeps no tax tables of its own.

## 3. Why each Client has its own Stripe account

- Each `Client` has a separate Mybizz instance with its own database. Payments follow the same rule: the money goes straight from the `Customer` to the `Client`'s own Stripe account and from there to the `Client`'s own bank.
- Mybizz never holds, routes or controls a `Client`'s money and never sees card details.
- Stripe's "Connect" system, which lets a platform sign up and control sellers' accounts, is deliberately not used. Without it, Mybizz cannot create a Stripe account for a `Client` or link one with a "Connect to Stripe" button. The `Client` therefore signs up at Stripe, proves its identity to Stripe, and gives Mybizz a limited key.

## 4. How Mybizz talks to Stripe

- The `Owner` creates a "restricted key" in Stripe: a key that allows only the actions Mybizz needs. The key is stored encrypted in the Mybizz Vault.
- With that key, Mybizz sets up its own message channel from Stripe (a webhook), so Stripe tells Mybizz about every payment, refund and dispute.
- Mybizz reads the account's status from Stripe and shows it in Settings. Mybizz offers card payment only when Stripe confirms the account can take it, the account country and currency match the business, and Stripe Tax is ready.
- Anvil's built-in Stripe feature is not used, because the feature itself works through Stripe Connect.

## 5. How a Customer pays

| Way to pay | How it works |
|---|---|
| Online | The `Customer` pays on Stripe's own secure Checkout page |
| At the counter, by QR code | The screen shows a QR code; the `Customer` scans it and pays on the `Customer`'s own phone. No hardware needed |
| Cash, bank transfer | A team member records the payment; bank transfers go to the `Client`'s own account shown on the invoice |

Card readers are not used. Tap to Pay on a phone is not offered, because it needs a phone app and Mybizz runs in the web browser. Mybizz-Subs members may also pay their membership by Stripe Direct Debit (Bacs, SEPA, ACH or pre-authorised debit).

## 6. What is sold

- Mybizz-Subs, Mybizz-CS and Mybizz-Ecom share one selling module: a catalogue, stock, orders, counter sales, collection and downloads. A studio can sell products from its shelf next to its classes; a consultant can sell learning materials; a content creator can sell downloads next to service packages.
- Posting goods to `Customers` belongs to Mybizz-Ecom and Mybizz-Subs (subscription boxes).
- Recurring subscriptions belong to Mybizz-Subs, which charges them by Stripe Billing on the `Client`'s own account. In Mybizz-CS and Mybizz-Ecom a service contract is sold as a package, a fixed-price order or a quote.

## 7. How tax works

- Each thing sold has a type (service, physical good or digital item) and a Stripe tax code. A service is not a digital product: they are taxed differently, and in many countries Stripe can work out tax for digital items only.
- Goods taken at the counter or collected are taxed where the `Customer` takes them. Digital items and remote services are taxed where the `Customer` is.
- Every sale is recorded in Stripe Tax exactly once, whether paid online, at the counter, in cash or by bank transfer.

## 8. What Stripe Tax does, and what it does not

Mybizz works only with Stripe Tax Basic. Mybizz does not offer, set up or rely on Stripe Tax Complete.

- Stripe Tax Basic works out and adds the tax on each sale, watches sales against registration thresholds and warns the `Client`, and keeps the tax record and reports. It charges 0.5% of sales where the `Client` is registered (UK pricing).
- Stripe calculates tax only where the `Client` has told Stripe it is registered. Where the `Client` is not registered, Stripe charges no tax, and no error appears. Mybizz therefore asks at onboarding whether the business is registered, and warns in Settings.
- Stripe Tax gives no tax advice and never registers, files or pays tax. Tax registration, returns and payment are the `Client`'s own responsibility.

## 9. Where Clients can sell

- A `Client` must be established in the UK, an EU country, the US or Canada.
- Mybizz blocks no `Customer` country. Stripe accepts payments from most of the world.
- Taking a payment from a country is not the same as having its tax worked out: Stripe Tax covers some countries fully, some for digital items only, and some not at all. Settings shows where this affects what the `Client` sells.

## 10. What has to happen for a Client to start

1. The `Client` creates a Stripe account in its own country and completes Stripe's checks.
2. The `Client` sets up Stripe Tax: head office address, and every tax registration it holds.
3. The `Owner` creates a restricted key in Stripe and enters it in Mybizz Settings.
4. Mybizz shows Ready. The `Owner` tests in test mode, then switches to live.

## Links

- **Governs:** [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (why Stripe only); [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) (why the client's own account).
- **Uses:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (settings and values); [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (technical working).
- **Topics:** payments.
