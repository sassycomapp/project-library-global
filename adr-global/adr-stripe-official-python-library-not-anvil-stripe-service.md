---
title: "adr-stripe-official-python-library-not-anvil-stripe-service"
updated: "2026-12-28"
doc-id: "mb-0c0c6409"
type: decision
tags: ["payments", "security"]
aliases: ["mb-0c0c6409"]
---

# Official Stripe Python Library Instead of Anvil's Stripe Service

## Status
Ratified

## Context
- Anvil's built-in Stripe service (`anvil.stripe`, client module `stripe.checkout`) stores a connected account identifier (`stripe_user_id`) in `anvil.yaml` and charges with Anvil's own platform secret key on behalf of that account. This is Stripe Connect, which Mybizz excludes.
- `App4` instances run on the self-hosted Anvil App Server on Hetzner, where Anvil's platform keys are not present.
- The built-in service covers simple charges and subscriptions only. It has no Stripe Checkout Sessions, Stripe Tax, refunds API, Tax Transactions or webhook handling.

## Decision
1. **Library:**
   - All Stripe calls use the official `stripe` Python package, installed in the server environment of every `App4` instance, with the Stripe API version pinned in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md).
   - Anvil's Stripe service is never added to `anvil.yaml`. The modules `anvil.stripe` and `stripe.checkout` are never imported.
2. **Key handling:**
   - Server code reads the restricted key from the Vault at call time and passes it to a `stripe.StripeClient` instance per request. No key is held in module-level state or sent to client code.
3. **Payment surface:**
   - Online payment uses Stripe-hosted Checkout Sessions with automatic tax, created server-side: in embedded mode on the instance's own pages, and as the session's hosted page for the counter QR code. Card details never pass through `App4`.
4. **Webhooks:**
   - A server function decorated with `@anvil.server.http_endpoint` receives Stripe events at the instance's own URL.
   - The handler verifies the event with `stripe.Webhook.construct_event` using the raw body (`anvil.server.request.body.get_bytes()`), the `Stripe-Signature` header and the signing secret from the Vault, before any database write. Unverified events are rejected and logged.
   - Deduplication by `event.id` follows [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md).

## Authoritative Citations
- *Anvil App Server runtime source — `anvil/dispatcher/native_rpc_handlers/stripe.clj`* (requests set `StripeAccount` to `stripe_user_id` and use the platform secret key from runtime configuration).
- *Anvil documentation — Stripe Python API* (official package usable in the Python 3.10 server environment).
- *Anvil documentation — Creating HTTP endpoints* (`request.body` as `anvil.Media`).
- *Stripe documentation — Webhooks* (raw-body signature verification, default 5-minute tolerance in official libraries).

## Justification
- The official library works on the self-hosted App Server with the `Client`'s own key, gives access to Checkout, Tax, Refunds and Webhooks, and removes any dependency on Anvil's Connect platform.

## Related Documents
- [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md)
- [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md)
- [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md)
- [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md)
- [[[default:adr-global/adr-anvil-platform-constraints]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md)
- [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md)

## Links

- **Governs:** [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) (the client's own account); [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (the key is in the Vault); [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (deduplication); [[[default:adr-global/adr-anvil-platform-constraints]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) (App Server limits).
- **Uses:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (the pinned API version); [[[default:anvil-docs/server/custom-packages/packages]]](C:/dev/project-library-global/anvil-docs/server/custom-packages/packages.md) (installing the stripe package); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the webhook endpoint); [[[default:anvil-docs/integrations/stripe/_index]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/_index.md) (the built-in service not used); [[[default:anvil-docs/api/anvil.stripe]]](C:/dev/project-library-global/anvil-docs/api/anvil.stripe.md) (the module never imported).
- **Topics:** payments; security.
