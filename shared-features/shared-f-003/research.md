---
title: "shared-f-003-research"
updated: "2026-12-28"
doc-id: "mb-8483d098"
type: feature
tags: ["outside services", "payments", "hosting"]
aliases: ["mb-8483d098"]
---
# Mybizz Registration and Onboarding Provider Research

What the public documentation of Amazon SES, Cloudflare and Paddle states about the points that [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) and [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Invitations | Only a Super Administrator invites members. The invited user lists pending invitations with `GET /user/invites` (with `invited_by`, `organization_name`, `status`, `expires_on`) and accepts with `PATCH /user/invites/{id}`, `status` `accepted` | https://developers.cloudflare.com/fundamentals/manage-members/manage/ ; https://developers.cloudflare.com/api/user/invites/methods/list/ ; https://developers.cloudflare.com/api/user/invites/methods/respond/ | Yes |
| The account's zones | `GET /zones` lists the zones the token can reach and filters by account. Whether an invited user sees an account's zones before accepting is not stated | https://developers.cloudflare.com/api/resources/zones/methods/list/ | No: the design accepts first; confirm in a test account |
| Leaving an account | A membership can be removed through the API; removing one's own membership is not stated | https://developers.cloudflare.com/api/user/memberships/methods/delete/ | No: confirm in a test account |
| Roles | A role that edits DNS exists among the member roles | https://developers.cloudflare.com/fundamentals/manage-members/roles/ | Yes |
| Adding a domain | In a full setup the domain's nameservers are changed at its registrar. The quick scan imports existing records but is not guaranteed to find them all | https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/ ; https://developers.cloudflare.com/dns/zone-setups/reference/dns-quick-scan/ | Yes |
| Switching R2 on | The account completes a checkout that adds an R2 subscription before it can make a bucket. Whether a payment method is mandatory is not stated | https://developers.cloudflare.com/r2/get-started/ | Yes: [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) has the client add one in either case |
| Domain records | Easy DKIM uses three CNAME records. A custom MAIL FROM domain needs an MX record to the Region's feedback host and an SPF record | https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html ; https://docs.aws.amazon.com/ses/latest/dg/mail-from.html | Yes |
| Receiving | SES receives in `eu-west-1` at `inbound-smtp.eu-west-1.amazonaws.com`. A Region has one active receipt rule set, a set holds 200 rules and the figure cannot be raised, and a rule holds 500 recipients | https://docs.aws.amazon.com/ses/latest/dg/quotas.html ; https://docs.aws.amazon.com/general/latest/gr/ses.html | Yes |
| SES production access | A new account is in a sandbox of 200 messages a day until production access is granted; AWS states a response within 96 hours | https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html | Yes |
| Registration id | A transaction's `custom_data`, set at checkout, is copied to the subscription it creates | https://developer.paddle.com/build/transactions/custom-data ; https://developer.paddle.com/paddlejs/methods/paddle-checkout-open | Yes |
| `subscription.activated` | It occurs when a subscription becomes active: after any trial has ended and Paddle has billed successfully. Whether a subscription without a trial sends both `subscription.created` and `subscription.activated` is not stated | https://developer.paddle.com/webhooks/subscriptions/subscription-activated ; https://developer.paddle.com/webhooks/subscriptions/subscription-created | No: confirm in the sandbox |
| Assisted setup in the same checkout | Paddle's transaction examples hold recurring and one-time prices together; recurring items share one billing interval. The checkout pages do not state it. A one-time charge can also be billed to a subscription | https://developer.paddle.com/build/transactions/create-transaction ; https://developer.paddle.com/build/subscriptions/bill-add-one-time-charge | No: confirm in the sandbox |
| Checkout | The checkout offers English, French, German, Spanish and Italian, takes a discount code set by the page, and in live mode runs only on an approved website | https://developer.paddle.com/paddlejs/methods/paddle-checkout-open ; https://developer.paddle.com/build/checkout/build-overlay-checkout | Yes |
| Fee | 5% plus about £0.38 a transaction | https://www.paddle.com/pricing | Yes |

## 2. Design consequences

- `register_check_cloudflare` finds the pending invitation whose `invited_by` is the Owner's email, accepts it, then looks for the domain in that account (specification 1.1 step 4).
- A registration that is cleaned up unpaid leaves the Cloudflare account it joined (specification 1.1 step 7).
- New client creates one receipt rule for each client, so one AWS account serves at most 200 clients, and a further account is opened from 180 (f-018 specification 1.1 step 1).
- The handling of Paddle's events is safe to run twice for one registration id.

## 3. To confirm in the Cloudflare and Paddle accounts

1. An invited user accepts an invitation through the API, sees the zones and can leave the account again.
2. Which subscription events a purchase without a trial sends.
3. Plan and assisted setup bought in one checkout.

## Links

- **Uses:** [[[default:shared-features/shared-f-018/specification]]](C:/dev/project-library-global/shared-features/shared-f-018/specification.md) (the SES receipt rule limit per AWS account).
- **Topics:** outside services; payments; hosting.
