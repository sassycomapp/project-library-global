---
title: "shared-f-036-research"
updated: "2026-12-28"
doc-id: "mb-09bfe07a"
type: feature
tags: ["payments", "outside services"]
aliases: ["mb-09bfe07a"]
---
# Mybizz Disputes Provider Research

What the public documentation of Stripe states about the points that [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md) and [[[default:shared-features/shared-f-036/specification]]](C:/dev/project-library-global/shared-features/shared-f-036/specification.md) rely on. Research date: 2026-12-24.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Disputes | Statuses also include `prevented`; `appeal_needs_response` and `appeal_under_review`. Evidence is submitted once; closing a dispute makes it `lost` | https://docs.stripe.com/api/disputes/object.md ; https://docs.stripe.com/api/disputes/update.md ; https://docs.stripe.com/api/disputes/close.md | Yes |
| Evidence files | PDF, JPEG or PNG, together at most 4.5 MB and under 50 pages, uploaded to `files.stripe.com` | https://docs.stripe.com/disputes/responding.md ; https://docs.stripe.com/file-upload.md | Yes |
| Dispute fees (UK account) | £20 for each dispute received, and £20 more for each response sent by hand, returned if the dispute is won | https://stripe.com/gb/pricing ; https://support.stripe.com/questions/dispute-fees | Yes |
| Direct Debit claims | SEPA, Bacs and pre-authorised debit claims allow no evidence; ACH allows a response only to the bank's authorisation inquiry. Fees, not returned: Bacs £5, SEPA £13, ACH £15, pre-authorised debit £11 | https://docs.stripe.com/payments/sepa-debit.md ; https://docs.stripe.com/payments/bacs-debit.md ; https://docs.stripe.com/payments/acss-debit.md ; https://docs.stripe.com/payments/us-bank-account.md ; https://stripe.com/gb/pricing/local-payment-methods | Yes |
| Tax on a lost dispute | Stripe Tax does not reduce the recorded tax for a lost dispute by itself | https://docs.stripe.com/tax/reports.md | Yes |
| Tax record of a Checkout payment | Its tax transaction is found by `GET /v1/tax/associations/find?payment_intent=`, with the beta header `payment_intent_with_tax_api_beta=v1` (a preview); no other API route is documented | https://docs.stripe.com/api/tax/associations/find.md | No: confirm in test mode |
| Restricted keys | A restricted key (`rk_`) takes a permission per resource, Checkout Sessions, Tax, Disputes, Files and Webhook Endpoints among them. Whether it can read its own account object, and which permission reads Tax Associations, are not stated | https://docs.stripe.com/keys/restricted-api-keys.md ; https://docs.stripe.com/keys/permissions-reference.md | No: confirm in test mode |

## 2. Design consequences

- The tax of a lost dispute is reversed by the instance (specification 1.3 step 3).
- The client is told of the response fee before sending, and the books record it (specification 1.2 step 3, 1.3 step 2).
- A Direct Debit claim, other than an ACH authorisation inquiry, is shown and recorded with no evidence step (scope rule 7).

## 3. To confirm in the Stripe account

1. A test dispute is answered with a file, submitted and closed, and the response fee's balance transaction is read.
2. Stripe's answer to evidence files over 50 pages.

## Links

- **Topics:** payments; outside services.
