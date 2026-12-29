---
title: "_index"
doc-id: "mb-26977103"
updated: "2026-12-28"
type: manual-page
tags: ["payments"]
aliases: ["mb-26977103"]
---
# [Stripe Integration](#stripe-integration)

[Tutorial: Payments with Stripe](/learn/tutorials/stripe)

### Take payments and subscriptions

Anvil has a built-in integration with Stripe that means you can run a payment form with a single line of code.

Run through the [Quickstart](stripe/quickstart) to see how it works.

You can also:

-   take payments programmatically without displaying the built-in payment form
-   associate payments with a particular customer record in your Stripe account
-   store their payment methods
-   and set up recurring subscriptions.

There’s a test mode and a live mode, so you can test your code without money changing hands.

See [Payments and Subscriptions](stripe/payments-and-subscriptions) for all the details on the Stripe service.

Stripe apply a transaction fee to payments you receive through Stripe - [see their pricing page](https://stripe.com/pricing) for more information. This price is the same as if you use Stripe directly (Anvil do not take an extra fee).

## Links

- **Governs:** [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) (Mybizz uses the official library); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (keys and permissions).
- **Uses:** [[[default:anvil-docs/integrations/stripe/quickstart]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/quickstart.md) (first use); [[[default:anvil-docs/integrations/stripe/payments-and-subscriptions]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/payments-and-subscriptions.md) (payments); [[[default:anvil-docs/integrations/stripe/raw-api-tokens]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/raw-api-tokens.md) (official Python library).
- **Topics:** payments.
