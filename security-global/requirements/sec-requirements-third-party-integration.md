---
title: "sec-requirements-third-party-integration"
doc-id: "mb-f6f30b31"
updated: "2026-12-28"
type: security-rule
tags: ["security", "outside services"]
aliases: ["mb-f6f30b31"]
---
# Requirement — New Third-Party Integration

## Applicable Threat

A new external service integration (a new payment gateway, a new email provider, any new webhook source) is added without the same baseline checks already applied to Stripe and Amazon SES, leaving a gap the existing patterns already know how to close.

## Security Requirement

Before a new third-party integration is considered complete, all of the following are explicitly true:

1. Its credentials are held as f-002 sets out (a client's own key in the Vault; a credential Mybizz creates or supplies as a platform credential in the instance's settings file), per [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) — never hardcoded, never in `payment_config` or any other settings table.
2. Any inbound webhook validates its signature before processing, per the shared webhook handler requirements of [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2.4.
3. Idempotency is checked before processing an inbound event, per the same section.
4. The service and its dependency reviewed per [[[default:security-global/principles/sec-review-before-trust]]](C:/dev/project-library-global/security-global/principles/sec-review-before-trust.md) and [[[default:security-global/infrastructure/sec-dependency-skill-supply-chain]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-skill-supply-chain.md) before being trusted.
5. If it's a payment or data processor, its regulatory scope is checked per [[[default:security-global/cloud/sec-regulatory-compliance-cloud-processors]]](C:/dev/project-library-global/security-global/cloud/sec-regulatory-compliance-cloud-processors.md).

## Approved Pattern

The existing Stripe and Amazon SES integrations as the working reference — each follows this pattern, per [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2 and [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md).

## Prohibited Pattern

Adding a new integration's webhook handler without signature validation, on the reasoning that "it's just for now" or "it's low-risk."

## Implementation Guidance

Treat every new integration as inheriting the full weight of this requirement, regardless of how minor it initially seems — the existing integrations set the real bar.

## Verification Requirements

For each new integration, confirm items 1–5 explicitly before considering it complete.

## Authoritative Sources

- [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2, [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md), [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md), [[[default:security-global/principles/sec-review-before-trust]]](C:/dev/project-library-global/security-global/principles/sec-review-before-trust.md), [[[default:security-global/infrastructure/sec-dependency-skill-supply-chain]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-skill-supply-chain.md), [[[default:security-global/cloud/sec-regulatory-compliance-cloud-processors]]](C:/dev/project-library-global/security-global/cloud/sec-regulatory-compliance-cloud-processors.md)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (webhook idempotency); [[[default:security-global/principles/sec-review-before-trust]]](C:/dev/project-library-global/security-global/principles/sec-review-before-trust.md) (review first).
- **Uses:** [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (where credentials are held); [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) (webhook requirements); [[[default:security-global/cloud/sec-regulatory-compliance-cloud-processors]]](C:/dev/project-library-global/security-global/cloud/sec-regulatory-compliance-cloud-processors.md) (processor listing); [[[default:security-global/infrastructure/sec-dependency-skill-supply-chain]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-skill-supply-chain.md) (checking the dependency); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/security-cross-site]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/security-cross-site.md) (endpoint safety).
- **Topics:** security; outside services.
