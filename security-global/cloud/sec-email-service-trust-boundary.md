---
title: "sec-email-service-trust-boundary"
doc-id: "mb-c25dc5f1"
updated: "2026-12-28"
type: security-rule
tags: ["security", "messages"]
aliases: ["mb-c25dc5f1"]
---
# Email Service Trust Boundary

## Applicable Threat

Amazon SES is the single email service of every Mybizz application, for every email sent and received, per [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md). SES reports received email, deliveries, bounces, complaints and clicks to the instance through Amazon SNS, and marketing email carries an unsubscribe link, per [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2.3. A forged notification or a forged unsubscribe could falsely suppress a real contact, falsify engagement data, or plant a false email in the shared inbox. Every client sends through Mybizz's one SES account, so one client's bad mailing list could also lead Amazon to review or pause the whole account, stopping every client's email.

## Security Requirement

1. Every SNS message to `/_/api/email/inbound` and `/_/api/email/events` has its SNS message signature checked with Amazon's signing certificate before anything else is done with it.
2. The SNS subscription confirmation is accepted only for the client's own topic.
3. The unsubscribe link is a signed link; a link whose signature fails changes nothing.
4. Every SES notification follows the shared webhook handler requirements of [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2.4: validate, check idempotency through `webhook_log`, log, dispatch, return HTTP 200. An invalid signature gets HTTP 400, no `webhook_log` row and an `error_log` entry.
5. Each client's SES tenant carries SES's standard reputation policy, so a client whose bounce or complaint rate reaches the pause level has its own sending paused, never the account's. Monthly sending is capped per client, and two CloudWatch alarms warn the developer below Amazon's review levels, per [[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md) §2.6 and [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md).

## Approved Pattern

- The AWS access keys and the SES SMTP password are platform credentials in the instance's settings file, never in the Vault. The keys are read only with `get_platform_secret()` and the password only by Anvil's Email service, per [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) and [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md); mb-5-mgmt writes them, scoped to the client's own SES tenant and S3 prefix.
- A received email is read from the client's own S3 prefix only after its SNS notification has been validated.
- The instance calls SES only through its one email service module.

## Prohibited Pattern

- Processing a received email, a bounce, a complaint, a tracking event or an unsubscribe before its signature is validated.
- Accepting an SNS subscription confirmation for any topic other than the client's own.
- AWS keys or the SES SMTP password in code, in the Vault or any table, in logs or in any document.

## Implementation Guidance

Treat SES notifications with the same seriousness as payment webhooks. A bounce, complaint or unsubscribe adds the address to the suppression list, which has real business and consent consequences ([[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §3).

## Verification Requirements

1. Send an SNS message with an invalid signature to each email endpoint; confirm HTTP 400, no `webhook_log` row and no state change.
2. Send a subscription confirmation for another topic; confirm it is refused.
3. Open an unsubscribe link with an altered signature; confirm the contact is not suppressed.
4. Confirm the AWS keys and the SES SMTP password never appear in logs.
5. Confirm each client's SES tenant carries the reputation policy, and that a simulated breach of one tenant's pause level pauses that tenant alone.

## Authoritative Sources

- [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) — Amazon SES, its flows and its credentials
- [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §2.3, §2.4 — the SES endpoints and the shared webhook handler requirements
- [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) — `webhook_log` and dispatch
- [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) — credential storage

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (SES is the email service); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (sending limits); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (secrets).
- **Uses:** [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) (the email endpoints); [[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md) (the SES integration); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (SES credentials); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (inbound endpoints).
- **Topics:** security; messages.
