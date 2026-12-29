---
title: "shared-f-024-research"
updated: "2026-12-28"
doc-id: "mb-fdc78c29"
type: feature
tags: ["outside services", "messages"]
aliases: ["mb-fdc78c29"]
---
# Mybizz Reviews Provider Research

What the public documentation of Amazon SES and Cloudflare states about the points that [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md) and [[[default:shared-features/shared-f-024/specification]]](C:/dev/project-library-global/shared-features/shared-f-024/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| SES sending | SES sends from `eu-west-1`. SMTP is at `email-smtp.eu-west-1.amazonaws.com`, port 587 with STARTTLS. SMTP credentials are derived from an IAM user's keys, and the policy needs `ses:SendRawEmail`. A message is at most 40 MB | https://docs.aws.amazon.com/ses/latest/dg/smtp-connect.html ; https://docs.aws.amazon.com/ses/latest/dg/smtp-credentials.html ; https://docs.aws.amazon.com/ses/latest/dg/quotas.html | Yes |
| SES production access | A new account is in a sandbox of 200 messages a day until production access is granted; AWS states a response within 96 hours | https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html | Yes |
| One-click unsubscribe | The sender may add its own `List-Unsubscribe` and `List-Unsubscribe-Post` headers | https://docs.aws.amazon.com/ses/latest/dg/header-fields.md | Yes |
| R2 free use and prices | Each month 10 GB-month, 1 million Class A and 10 million Class B operations are free, and downloads carry no charge. Above that: about £0.014 per GB-month (£0.011 until 15 March 2027 for earlier subscriptions), £3.38 per million Class A and £0.27 per million Class B | https://developers.cloudflare.com/r2/pricing/ | Yes |

## 2. Design consequences

- The review request leaves through f-018.2, with the checks and limits of that feature.
- Testimonial photos stay in the instance, so this feature adds nothing to the client's R2 use.

## 3. To confirm in the AWS account

1. A review request arrives from a client's verified domain.

## Links

- **Topics:** outside services; messages.
