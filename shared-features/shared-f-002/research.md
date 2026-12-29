---
title: "shared-f-002-research"
updated: "2026-12-28"
doc-id: "mb-e96c412a"
type: feature
tags: ["outside services", "security"]
aliases: ["mb-e96c412a"]
---
# Mybizz Vault Provider Research

What the public documentation of Amazon SES and Cloudflare states about the points that [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) and [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| SES sending | SES sends from `eu-west-1`. SMTP is at `email-smtp.eu-west-1.amazonaws.com`, port 587 with STARTTLS. SMTP credentials are derived from an IAM user's keys, and the policy needs `ses:SendRawEmail`. A message is at most 40 MB | https://docs.aws.amazon.com/ses/latest/dg/smtp-connect.html ; https://docs.aws.amazon.com/ses/latest/dg/smtp-credentials.html ; https://docs.aws.amazon.com/ses/latest/dg/quotas.html | Yes |
| SES production access | A new account is in a sandbox of 200 messages a day until production access is granted; AWS states a response within 96 hours | https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html | Yes |
| R2 tokens | A user's token inherits the user's permissions; an account token needs Super Administrator or API Token Provisioning. The S3 secret access key is the SHA-256 of the token value. Bucket-scoped object permissions apply to the S3 API only | https://developers.cloudflare.com/r2/api/tokens/ ; https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/ | Yes |
| Switching R2 on | The account completes a checkout that adds an R2 subscription before it can make a bucket. Whether a payment method is mandatory is not stated | https://developers.cloudflare.com/r2/get-started/ | Yes: [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) has the client add one in either case |
| R2 free use and prices | Each month 10 GB-month, 1 million Class A and 10 million Class B operations are free, and downloads carry no charge. Above that: about £0.014 per GB-month (£0.011 until 15 March 2027 for earlier subscriptions), £3.38 per million Class A and £0.27 per million Class B | https://developers.cloudflare.com/r2/pricing/ | Yes |

## 2. Design consequences

- The `smtp-password` option holds the SMTP password derived from the client's AWS keys, for `eu-west-1`.
- The R2 secret access key is derived from the token made for the client's bucket.

## 3. To confirm in the AWS and Cloudflare accounts

1. The SMTP password derived from a client's keys signs in at the `eu-west-1` endpoint.
2. A token limited to one bucket reads and writes that bucket only.

## Links

- **Topics:** outside services; security.
