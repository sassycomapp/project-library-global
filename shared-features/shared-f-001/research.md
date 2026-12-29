---
title: "shared-f-001-research"
updated: "2026-12-28"
doc-id: "mb-72323884"
type: feature
tags: ["outside services", "messages", "access and roles"]
aliases: ["mb-72323884"]
---
# Mybizz Accounts Provider Research

What the public documentation of Amazon SES and Cloudflare states about the points that [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) and [[[default:shared-features/shared-f-001/specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| SES sending | SES sends from `eu-west-1`. SMTP is at `email-smtp.eu-west-1.amazonaws.com`, port 587 with STARTTLS. SMTP credentials are derived from an IAM user's keys, and the policy needs `ses:SendRawEmail`. A message is at most 40 MB | https://docs.aws.amazon.com/ses/latest/dg/smtp-connect.html ; https://docs.aws.amazon.com/ses/latest/dg/smtp-credentials.html ; https://docs.aws.amazon.com/ses/latest/dg/quotas.html | Yes |
| SES production access | A new account is in a sandbox of 200 messages a day until production access is granted; AWS states a response within 96 hours | https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html | Yes |
| Switching R2 on | The account completes a checkout that adds an R2 subscription before it can make a bucket. Whether a payment method is mandatory is not stated | https://developers.cloudflare.com/r2/get-started/ | Yes: [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) has the client add one in either case |
| R2 free use and prices | Each month 10 GB-month, 1 million Class A and 10 million Class B operations are free, and downloads carry no charge. Above that: about £0.014 per GB-month (£0.011 until 15 March 2027 for earlier subscriptions), £3.38 per million Class A and £0.27 per million Class B | https://developers.cloudflare.com/r2/pricing/ | Yes |

## 2. Design consequences

- Set-password links, lock notices and appointment notices leave through f-018.2.
- Audit rows moved to the client's R2 bucket count towards the client's own R2 allowance.

## 3. To confirm in the AWS and Cloudflare accounts

1. A set-password email arrives from a client's verified domain.
2. A test bucket accepts and returns an archived audit file.

## Links

- **Uses:** [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (the Amazon SES email the account emails leave through).
- **Topics:** outside services; messages; access and roles.
