---
title: "shared-f-018-research"
updated: "2026-12-28"
doc-id: "mb-a32b9b47"
type: feature
tags: ["outside services", "messages"]
aliases: ["mb-a32b9b47"]
---
# Mybizz Email Provider Research

What the public documentation of Amazon SES and Cloudflare states about the points that [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) and [[[default:shared-features/shared-f-018/specification]]](C:/dev/project-library-global/shared-features/shared-f-018/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Receiving | SES receives in `eu-west-1` at `inbound-smtp.eu-west-1.amazonaws.com`. A Region has one active receipt rule set, a set holds 200 rules and the figure cannot be raised, and a rule holds 500 recipients | https://docs.aws.amazon.com/ses/latest/dg/quotas.html ; https://docs.aws.amazon.com/general/latest/gr/ses.html | Yes |
| SES sending | SES sends from `eu-west-1`. SMTP is at `email-smtp.eu-west-1.amazonaws.com`, port 587 with STARTTLS. SMTP credentials are derived from an IAM user's keys, and the policy needs `ses:SendRawEmail`. A message is at most 40 MB | https://docs.aws.amazon.com/ses/latest/dg/smtp-connect.html ; https://docs.aws.amazon.com/ses/latest/dg/smtp-credentials.html ; https://docs.aws.amazon.com/ses/latest/dg/quotas.html | Yes |
| SES production access | A new account is in a sandbox of 200 messages a day until production access is granted; AWS states a response within 96 hours | https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html | Yes |
| Domain records | Easy DKIM uses three CNAME records. A custom MAIL FROM domain needs an MX record to the Region's feedback host and an SPF record | https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html ; https://docs.aws.amazon.com/ses/latest/dg/mail-from.html | Yes |
| SES tenants | A tenant has its own reputation policy and can be paused on its own. Its identity and configuration set are assigned to it. A send names the tenant with `TenantName` (API) or the `X-SES-TENANT` header (SMTP). An account holds 10,000 tenants, a quota AWS can raise | https://docs.aws.amazon.com/ses/latest/dg/tenants.html ; https://docs.aws.amazon.com/general/latest/gr/ses.html | Yes |
| A send that names no tenant | Whether SES accepts, from an identity assigned to a tenant, a message that names no tenant is not stated. Anvil's Email service cannot add the header | https://docs.aws.amazon.com/ses/latest/dg/tenants.html | No: send one in the AWS account |
| Suppression list | The account's suppression list is shared by every tenant unless a tenant is given its own: `PutTenantSuppressionAttributes` with `SuppressionScope` `TENANT`, for bounces and complaints | https://docs.aws.amazon.com/ses/latest/dg/sending-email-suppression-list-tenant-level.md | Yes |
| Verdicts | The notification gives spam, virus, SPF, DKIM and DMARC verdicts. `dmarcPolicy` is present only when DMARC fails, with the values `none`, `quarantine` or `reject`. A received message stored to S3 is at most 40 MB | https://docs.aws.amazon.com/ses/latest/dg/receiving-email-notifications-contents.html ; https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-s3.html | Yes |
| Sending events | A configuration set publishes delivery, bounce, complaint, open and click events to SNS, each type chosen separately | https://docs.aws.amazon.com/ses/latest/dg/event-publishing-add-event-destination-sns.html | Yes |
| One-click unsubscribe | The sender may add its own `List-Unsubscribe` and `List-Unsubscribe-Post` headers | https://docs.aws.amazon.com/ses/latest/dg/header-fields.md | Yes |
| SNS signatures | Each SNS message carries a signature checked against Amazon's signing certificate | https://docs.aws.amazon.com/sns/latest/dg/sns-verify-signature-of-message.html | Yes |
| SNS retries to an HTTPS address | By default 3 retries, 20 seconds apart. The delivery policy can raise the retries, within 3,600 seconds in total. 5xx and 429 answers are retried; other errors are final. A dead-letter queue (Amazon SQS) keeps what could not be delivered | https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html ; https://docs.aws.amazon.com/sns/latest/dg/sns-dead-letter-queues.html | Yes |
| SES prices | An account that chose no plan is put on the Essentials plan (£0.12 per 1,000 emails) and may move to à la carte at once: £0.075 per 1,000 sent; £0.075 per 1,000 received and about £0.07 per 1,000 incoming 256 KB chunks; £0.09 per GB of attachments; a tenant under 1p a month and under 1p per 1,000 emails | https://aws.amazon.com/ses/pricing/ ; https://docs.aws.amazon.com/ses/latest/dg/pricing-plans.html | Yes |
| Roles | A role that edits DNS exists among the member roles | https://developers.cloudflare.com/fundamentals/manage-members/roles/ | Yes |
| Adding a domain | In a full setup the domain's nameservers are changed at its registrar. The quick scan imports existing records but is not guaranteed to find them all | https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/ ; https://developers.cloudflare.com/dns/zone-setups/reference/dns-quick-scan/ | Yes |

## 2. Design consequences

- Each tenant has its own suppression list, so one client's bounces never stop another client's email (specification 1.1 step 2).
- Each SNS subscription retries for the full hour and has a dead-letter queue; the instance reads the queue, within the 7 days the raw email is kept (specification 1.1 step 2 and 1.2 step 5).
- `dmarcPolicy` is compared in the lower case SES sends (specification 1.2 step 3).
- Mybizz's AWS account is set to à la carte pricing.
- One receipt rule for each client limits one AWS account to 200 clients across all products, so a further account is opened from 180 clients (specification 1.1 step 1).

## 3. To confirm in the AWS account

1. An Anvil sign-in email, which names no tenant, is accepted from an identity assigned to a tenant.
2. A message dead-lettered while an instance is down is delivered from the queue afterwards.

## Links

- **Topics:** outside services; messages.
