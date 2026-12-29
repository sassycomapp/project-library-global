---
title: "shared-f-031-research"
updated: "2026-12-28"
doc-id: "mb-6ba2f7cc"
type: feature
tags: ["bookings", "outside services"]
aliases: ["mb-6ba2f7cc"]
---
# Mybizz Bookings and Calendar Provider Research

What the public documentation of Google Calendar and sign-in, Stripe and Amazon SES states about the points that [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) and [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md) rely on. Research date: 2026-12-24.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Calendar scopes | `calendar.freebusy` and `calendar.events` exist. `calendar.events` is "view and edit events on all your calendars" | https://developers.google.com/workspace/calendar/api/auth | Yes |
| Verification | No Calendar scope is restricted, so no paid security assessment applies. Reading events is a sensitive scope: a privacy policy on the same domain, a verified domain and a demonstration video, taking from 10 days to several months. An unverified app is held to 100 users, and in Testing status a refresh token lasts 7 days | https://support.google.com/cloud/answer/13464325 ; https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification | Yes |
| Reading changes | `events.list` with a `syncToken` takes no filter and returns every changed event with its details | https://developers.google.com/workspace/calendar/api/v3/reference/events/list ; https://developers.google.com/workspace/calendar/api/guides/sync | Yes |
| A calendar of the app's own | The `calendar.app.created` scope lets an app create a secondary calendar and write and watch its events only. Meet links on a secondary calendar are not stated | https://developers.google.com/workspace/calendar/api/v3/reference/calendars/insert ; https://developers.google.com/workspace/calendar/api/v3/reference/events/insert | No for Meet links: test one |
| Watch channels | A channel lasts 604,800 seconds by default and needs an HTTPS address | https://developers.google.com/workspace/calendar/api/v3/reference/events/watch ; https://developers.google.com/workspace/calendar/api/guides/push | Yes |
| Meet links | Created with `conferenceData.createRequest` and `conferenceDataVersion=1` | https://developers.google.com/workspace/calendar/api/guides/create-events | Yes |
| Sign-in redirect | The redirect address matches a registered one exactly, and `state` comes back with the code | https://developers.google.com/identity/protocols/oauth2/web-server | Yes |
| Cost and quota | The Standard Tier never charges; charges announced from 1 April 2027 apply to the Scaled Tier above 1 million requests a day. 10,000 requests a minute a project, 600 a user | https://developers.google.com/workspace/calendar/api/guides/quota ; https://developers.google.com/workspace/guides/quota-pricing | Yes |
| Checkout expiry | `expires_at` is from 30 minutes to 24 hours after the session is created | https://docs.stripe.com/api/checkout/sessions/create.md | Yes |
| Events | `checkout.session.completed`, `expired`, `async_payment_succeeded`, `async_payment_failed` and `payout.paid` exist. A live webhook is retried for up to 3 days | https://docs.stripe.com/api/events/types.md ; https://docs.stripe.com/webhooks.md | Yes |
| SES sending | SES sends from `eu-west-1`. SMTP is at `email-smtp.eu-west-1.amazonaws.com`, port 587 with STARTTLS. SMTP credentials are derived from an IAM user's keys, and the policy needs `ses:SendRawEmail`. A message is at most 40 MB | https://docs.aws.amazon.com/ses/latest/dg/smtp-connect.html ; https://docs.aws.amazon.com/ses/latest/dg/smtp-credentials.html ; https://docs.aws.amazon.com/ses/latest/dg/quotas.html | Yes |
| SES production access | A new account is in a sandbox of 200 messages a day until production access is granted; AWS states a response within 96 hours | https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html | Yes |

## 2. Design consequences

- Mybizz's Google app is published and verified before a client connects a calendar.
- The app asks for `calendar.freebusy` and `calendar.app.created`, so event details are read only from the "Mybizz bookings" calendar it makes (specification 1.8).
- A payment hold lasts 31 minutes, so the Checkout session made just after it starts meets Stripe's shortest expiry (scope rule 6).
- Booking emails leave through f-018.2.

## 3. To confirm in the Google and Stripe accounts

1. A Meet link is made on a calendar the app created.
2. A watch channel reports a moved event to a test instance.
3. Stripe's answer to a session expiry under 30 minutes.

## Links

- **Topics:** bookings; outside services.
