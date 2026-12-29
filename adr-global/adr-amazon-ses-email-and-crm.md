---
title: "adr-amazon-ses-email-and-crm"
doc-id: "mb-9399478f"
updated: "2026-12-28"
type: decision
tags: ["messages", "contacts", "outside services"]
aliases: ["mb-9399478f"]
---
# Amazon SES for Email; CRM Built In
Status: Accepted

---

## Context

Every Mybizz application receives and sends email on the client's own domain: a shared inbox, transactional email (booking confirmations, reminders, invoices), marketing email and system email (sign-in, password reset). It also keeps a contact database with interaction history and a deal pipeline.

An outside email-and-CRM product per client means a second account the client must open, a second set of credentials, plan limits that change, and contacts held outside the application.

---

## Decision

1. **Amazon SES is the single email service in every Mybizz application,** for every email received and sent. Mybizz holds one AWS account and gives each client its own SES tenant, domain identity and scoped keys, created by mb-5-mgmt at provisioning. SES runs in `eu-west-1`.
2. **Anvil's Users service sends its system email through SES** too, with Anvil's Custom Mail Server set to the SES SMTP endpoint.
3. **The CRM is built into the application:** contacts, interaction history, leads and campaigns are the application's own tables ([[[default:adr-global/adr-single-contacts-table|Single Contacts Table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md)). No outside CRM is integrated.
4. **No other email service or outside CRM is used.** Any reference to one in a document, rule or code is an error and is corrected.

---

## How it works

| Concern | Means |
|---|---|
| Received email | Domain mailboxes: the MX record on the client's domain points to SES. Forwarding: the client's own mailbox forwards to the instance's inbound address (f-018). Then SES → the client's S3 prefix → SNS → the instance's `/_/api/email/inbound` |
| Transactional and marketing email | SES API from the instance's email service module |
| System email (sign-in, password reset) | Anvil's Users service, Custom Mail Server: `email-smtp.eu-west-1.amazonaws.com`, port `587` (STARTTLS) |
| Deliveries, bounces, complaints, clicks | SES → SNS → the instance's `/_/api/email/events` ([[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) section 2.3) |
| Unsubscribe | The instance's `/_/api/email/unsubscribe` |

### DNS records on the client's domain

Written by mb-5-mgmt through the client's Cloudflare DNS, or copied by the Owner into another DNS provider:

| Record | Value |
|---|---|
| MX (domain mailboxes only, after the Owner confirms; never in forwarding mode) | `inbound-smtp.eu-west-1.amazonaws.com` |
| DKIM | The three CNAME records SES gives for the identity |
| MAIL FROM | `mail.{domain}`, MX `feedback-smtp.eu-west-1.amazonses.com` |
| SPF (on `mail.{domain}` only, never the root domain) | `v=spf1 include:amazonses.com ~all` |
| DMARC (only where the domain has no DMARC record) | `v=DMARC1; p=quarantine; adkim=r; aspf=r` |

### Credentials

The client's AWS keys and SES SMTP password are platform credentials, written by mb-5-mgmt into the instance's settings; where each is held is in [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1. The SMTP host and port are the same for every client.

---

## Why

- **One service for every email,** on the client's own domain, with no account for the client to open.
- **Contacts stay in the application,** in the client's own database, and leave with the client at exit.
- **Cost per email is low and predictable;** there is no per-client plan to outgrow.
- **Isolation:** one SES tenant per client, so one client's sending reputation does not affect another's.

---

## Consequences

- Mybizz requests SES production access once for each of its AWS accounts; an account holds at most 200 clients (f-018 specification 1.1).
- Each client's bounce and complaint rates are watched in mb-5-mgmt; SES's tenant reputation policy pauses a client's sending alone (`adr-fair-use-limits`).
- The library used for SES on Anvil's server Python is confirmed before the first step that uses it.
- Every application's email code calls SES only through one service module, so it can be replaced in tests.

## Links

- **Governs:** [[[default:adr-global/adr-single-contacts-table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md) (contacts are the CRM's own table); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (email volume and reputation limits).
- **Uses:** [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (the email engine); [[[default:shared-features/shared-f-018/specification]]](C:/dev/project-library-global/shared-features/shared-f-018/specification.md) (sending, receiving and sending limits); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (where the email keys are held); [[[default:anvil-docs/users/configuring-emails]]](C:/dev/project-library-global/anvil-docs/users/configuring-emails.md) (Users email through a Custom Mail Server); [[[default:anvil-docs/server/email/sending-and-receiving]]](C:/dev/project-library-global/anvil-docs/server/email/sending-and-receiving.md) (Custom Mail Server settings); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (inbound and event endpoints).
- **Topics:** messages; contacts; outside services.
