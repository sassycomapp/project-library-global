---
title: "sec-regulatory-compliance-cloud-processors"
doc-id: "mb-c1321a2c"
updated: "2026-12-28"
type: security-rule
tags: ["personal data and law", "outside services"]
aliases: ["mb-c1321a2c"]
---
# Regulatory Compliance Scope of Third-Party Cloud Processors

## Applicable Threat

Each third-party cloud service a Mybizz application depends on carries its own regulatory implication, per [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §3. Treating this as a single, generic "compliance" concern rather than naming each processor's specific obligation risks missing one.

## The Processors

| Processor | What it handles | Regulatory implication |
|---|---|---|
| Hetzner, Germany | Runs every client instance's container ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)); holds no client data at rest beyond the container's settings | Processes the personal information the instance handles, in the EU (UK GDPR; the client's own privacy law) |
| Ubicloud, Germany | Holds every client instance's database: every record the instance holds ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)) | Holds all personal information of the client's customers and staff, in the EU (UK GDPR; the client's own privacy law) |
| Anvil | Hosts Mgmt, which holds each client business's registry record, contacts and billing status | Personal information of the client business's contacts (UK GDPR) |
| Paddle | Mybizz's subscription billing, as Merchant of Record: each client business's billing name, address, email, business tax number and payment card ([[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md)) | Personal information of the client business's contacts (UK GDPR). Card data stays with Paddle, which carries PCI DSS for Mybizz's subscription payments |
| Stripe | Card payments, on the gateway's own hosted page or embedded fields | PCI DSS, SAQ A scope ([[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md)) |
| Amazon Web Services: SES, SNS, S3, Polly | Every email sent and received; received email stored in the client's own S3 prefix; SES runs in `eu-west-1` ([[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md)) | Personal information in email content and addresses, processed in Ireland (UK GDPR; the client's own privacy law) |
| Cloudflare: R2, DNS and the proxy with web application firewall in front of each client domain | The client's files in an R2 bucket in the client's own Cloudflare account ([[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md)); the client's DNS records; Mybizz's own R2 bucket, holding Paddle's billing notifications ([[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md)) | Personal information in stored files (UK GDPR; the client's own privacy law) |
| Groq | AI writing and speech-to-text on Mybizz's account, passed on by Mgmt and never stored or logged by it (`mb-5-mgmt` f-079) | Any personal information in that content (UK GDPR; the client's own privacy law) |
| Meta: WhatsApp | WhatsApp messages, on the client's own account (f-046) | Personal information in messages and phone numbers (UK GDPR; the client's own privacy law) |
| SMSGate | Relays SMS between the instance and the client's own Android phone, carrying only encrypted text (f-047) | Personal information in SMS (UK GDPR; the client's own privacy law) |
| Google Calendar | Bookings written to a team member's calendar, where the member turns sync on (f-031) | Personal information in booking entries (UK GDPR; the client's own privacy law) |
| Easyship | Courier prices, labels and tracking, on the client's own account (f-042) | Recipients' names and addresses (UK GDPR; the client's own privacy law) |
| OpenRouter | Mybizz-FDA AI writing, on the client's own key (f-022.2) | Any personal information in that content (UK GDPR; the client's own privacy law) |

## Security Requirement

1. Per [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §3: PCI DSS applies (SAQ A scope) through the payment gateways. GDPR applies conditionally, determined by the actual client base, not fixed at build time — so it is re-checked as real clients are onboarded, not assumed settled once.
2. Every processor in the table above is named in the regulatory scope of every client instance. A new processor is added to this table before it handles any client data, per [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md).

## Approved Pattern

Regulatory scope treated as a live, re-checked fact tied to the real client base and the real processor list at any given time — not a one-time determination made at build time and never revisited.

## Prohibited Pattern

- Assuming GDPR does not apply because it did not apply at initial build time, without re-checking as new clients with EU customers are onboarded.
- A processor handling client data while missing from the table above.

## Implementation Guidance

When onboarding a new client, confirm whether the client's own customer base introduces new regulatory scope (for example EU customers triggering GDPR) as part of that onboarding, not as a separate, easily-forgotten task.

## Verification Requirements

1. For each active client instance, confirm its regulatory scope (GDPR applicability specifically) has been checked against its actual, current customer base, not assumed from build time.
2. Confirm every outside service the application calls appears in the table above.

## Authoritative Sources

- [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §3 — regulatory compliance
- [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) — UK GDPR, the client's own privacy law, PCI DSS and retention
- [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) — Amazon SES
- [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) — Cloudflare R2
- [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) — Hetzner and Ubicloud

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (compliance duties); [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (email processor).
- **Uses:** [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (regulatory scope); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (the processors used); [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md) (adding a new processor); [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) (client storage); [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) (billing processor).
- **Topics:** personal data and law; outside services.
