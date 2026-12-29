---
title: "shared-f-032-research"
updated: "2026-12-28"
doc-id: "mb-b27b2266"
type: feature
tags: ["payments", "outside services"]
aliases: ["mb-b27b2266"]
---
# Mybizz Payments Provider Research

What the public documentation of Stripe states about the points that [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) and [[[default:shared-features/shared-f-032/specification]]](C:/dev/project-library-global/shared-features/shared-f-032/specification.md) rely on. Research date: 2026-12-24.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Checkout modes | From API version `2026-03-25.dahlia`, `ui_mode` takes `embedded_page` and `hosted_page`; the earlier values fail. An embedded session needs `return_url` unless `redirect_on_completion` is `never` or `if_required` | https://docs.stripe.com/changelog/dahlia/2026-03-25/updates-available-checkout-session-ui-modes.md ; https://docs.stripe.com/api/checkout/sessions/create.md | Yes |
| Checkout expiry | `expires_at` is from 30 minutes to 24 hours after the session is created | https://docs.stripe.com/api/checkout/sessions/create.md | Yes |
| Balance transaction | With asynchronous capture it can be empty when `payment_intent.succeeded` arrives; `charge.updated` carries it, within 1 hour | https://docs.stripe.com/payments/payment-intents/asynchronous-capture | Yes |
| Events | `checkout.session.completed`, `expired`, `async_payment_succeeded`, `async_payment_failed` and `payout.paid` exist. A live webhook is retried for up to 3 days | https://docs.stripe.com/api/events/types.md ; https://docs.stripe.com/webhooks.md | Yes |
| Payments of a payout | Balance transactions can be listed by payout for automatic payouts only | https://docs.stripe.com/api/balance_transactions/list.md | Yes |
| Restricted keys | A restricted key (`rk_`) takes a permission per resource, Checkout Sessions, Tax, Disputes, Files and Webhook Endpoints among them. Whether it can read its own account object, and which permission reads Tax Associations, are not stated | https://docs.stripe.com/keys/restricted-api-keys.md ; https://docs.stripe.com/keys/permissions-reference.md | No: confirm in test mode |
| Tax record of a Checkout payment | Its tax transaction is found by `GET /v1/tax/associations/find?payment_intent=`, with the beta header `payment_intent_with_tax_api_beta=v1` (a preview); no other API route is documented | https://docs.stripe.com/api/tax/associations/find.md | No: confirm in test mode |

## 2. Design consequences

- Embedded Checkout uses `ui_mode=embedded_page` (specification 1.3 step 1).
- `charge.updated` fills the settlement figures when `payment_intent.succeeded` has no balance transaction (specification 1.4 step 4).
- A Checkout sale's tax transaction id comes from the Tax Association of its PaymentIntent (specification 1.2 step 4).
- `payout_id` is stamped for automatic payouts only (specification 1.4 step 4).

## 3. To confirm in the Stripe account

1. An embedded and a QR session are created with the pinned API version.
2. A restricted key with the listed permissions reads the account and a Tax Association.
3. A test payment's balance transaction and tax transaction reach the payment.

## Links

- **Topics:** payments; outside services.
