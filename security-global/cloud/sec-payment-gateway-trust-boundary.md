---
title: "sec-payment-gateway-trust-boundary"
doc-id: "mb-2f89aff9"
updated: "2026-12-28"
type: security-rule
tags: ["security", "payments"]
aliases: ["mb-2f89aff9"]
---
# Payment Gateway Trust Boundary

## Applicable Threat

Stripe is an external, third-party cloud service this project depends on for real financial transactions. Per [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §3, processing payments through it places this project in PCI DSS SAQ A scope — a real regulatory obligation, not an internal design choice.

## Security Requirement

Only the publishable key may reach the browser (held in `payment_config`, sent by a server function); secret keys are Vault-only, per [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md). SAQ A scope must be maintained — meaning card data itself is never handled or stored by this project's own code, only passed through the gateway's own hosted checkout/API flow.

## Approved Pattern

Gateway secret keys retrieved only via `get_vault_secret()`, never hardcoded or logged. Card data never touches application code directly — the gateway's own SDK/hosted flow handles it, preserving SAQ A eligibility.

## Prohibited Pattern

Any code path that receives, stores, or logs raw card data directly, which would move this project out of SAQ A into a materially heavier compliance scope.

## Implementation Guidance

Before adding any new payment-related feature, confirm it doesn't introduce a code path that touches raw card data — if it does, this is an architecture-level decision requiring explicit review, not a routine implementation choice.

## Verification Requirements

Confirm no application code, log, or error message ever contains raw card data. Confirm all payment secret keys resolve only through `get_vault_secret()`.

## Authoritative Sources

- [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §3 — regulatory compliance, PCI DSS SAQ A scope
- [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) — secret storage

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (where keys are held); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (regulatory scope); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (keys and permissions); [[[default:anvil-docs/integrations/stripe/_index]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/_index.md) (Anvil's Stripe integration).
- **Topics:** security; payments.
