---
title: "shared-f-032-readme"
updated: "2026-12-28"
doc-id: "mb-a3d5d55f"
type: feature
tags: ["payments"]
aliases: ["mb-a3d5d55f"]
---
# shared-f-032 — Readme

The feature's name, number and the products that use it are in [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md).

## Decisions of this feature

- [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md)
- [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md)
- [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md)
- [[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md)
- [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md)
- [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md)
- Decisions 26 (languages) and 34 (10-year retention) in [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md).

## Links

- **Governs:** [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (Stripe only, with Stripe Tax); [[[default:adr-global/adr-stripe-direct-client-account-without-connect]]](C:/dev/project-library-global/adr-global/adr-stripe-direct-client-account-without-connect.md) (the client's own Stripe account); [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) (which Stripe library is used); [[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md) (when invoices issue and how they are corrected); [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (exact money and repeat webhooks); [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (where payment keys live); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decisions 26 and 34); [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (name, number and products).
- **Uses:** [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (the feature's rules); [[[default:shared-features/shared-f-032/specification]]](C:/dev/project-library-global/shared-features/shared-f-032/specification.md) (how the feature works).
- **Topics:** payments.
