---
title: "sec-payment-manipulation"
doc-id: "mb-14e0973e"
updated: "2026-12-28"
type: security-rule
tags: ["security", "payments"]
aliases: ["mb-14e0973e"]
---
# Threat Model — Payment Manipulation

## Applicable Threat

A user or an external actor alters a price, quantity, currency, or payment amount client-side before it reaches the payment gateway, or replays/forges a webhook event to falsely mark a payment as successful. Real attack surface: [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) confirms webhook handlers (Stripe) update booking status and generate invoices directly from incoming webhook data.

## Security Requirement

The server, never the client, is the sole source of truth for any amount charged. Every webhook must have its signature validated before its payload is trusted. Every webhook event must be checked for idempotency before processing, to prevent a captured or replayed event being processed twice.

## Approved Pattern

```python
@anvil.server.callable
def create_checkout_session(booking_id):
    booking = app_tables.bookings.get(booking_id=booking_id)
    amount = booking['total_price']  # server-side lookup, not client-supplied
    return gateway.create_session(amount=amount, booking_id=booking_id)
```

Webhook handling per [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2.4: validate signature → check `webhook_log` for idempotency → log → dispatch to background task → return HTTP 200. Signature validation happens before any data from the payload is used.

## Prohibited Pattern

```python
@anvil.server.callable
def create_checkout_session(booking_id, amount):  # amount from client
    return gateway.create_session(amount=amount, booking_id=booking_id)
```

Accepting `amount` as a client-supplied argument. A user can call this function directly with any value.

## Implementation Guidance

- Any server function that creates a charge, session, or invoice must compute the amount itself, from the relevant Data Table, never accept it as a parameter.
- Webhook handlers must reject a request with an invalid or missing signature before touching the payload, per [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2.4.
- `webhook_log` must be checked before processing every webhook event, per the same section.

## Verification Requirements

- Attempt to call a payment-creating server function directly with a manipulated amount; confirm the server ignores it and computes its own.
- Send a webhook request with an invalid signature; confirm HTTP 400 and no state change.
- Send the same valid webhook event twice; confirm it is processed once, not twice.

## Authoritative Sources

- [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2, §2.4 — webhook endpoints, handler requirements
- [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) — gateway secret key handling

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (the webhook secret); [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) (webhook handling); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (webhook endpoints); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (processing each event once).
- **Topics:** security; payments.
