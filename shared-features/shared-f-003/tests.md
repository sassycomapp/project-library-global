---
title: "shared-f-003-tests"
updated: "2026-12-18"
doc-id: "mb-6e7d04bf"
---
# shared-f-003 — Acceptance tests

Shared by every product that uses f-003. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-003-AT-01 | The `mb-3-cs` registration page | Register with every field filled | A `registrations` row exists with `state` `email_sent`; the confirmation email arrives | 1 | BR |
| f-003-AT-02 | The registration page | Register with a country outside Mybizz's markets | Refused with `country_not_served`; no row written | 2 | BR |
| f-003-AT-03 | A client using the instance name `acme` | Register `acme` again, then `A_cme` | Refused with `instance_name_taken`, then `instance_name_invalid` | 2 | BR |
| f-003-AT-04 | A confirmation link sent 25 hours ago | Follow it | Refused with `link_expired`; the row stays `email_sent` | 3 | SC |
| f-003-AT-05 | A confirmed registration with no Cloudflare invitation | "I have sent the invitation" | The page says the invitation is not found; the row stays `email_confirmed` | 4 | IN |
| f-003-AT-06 | A registration at `cloudflare_ready` | Pay in Paddle's sandbox | Mgmt creates the registry record and reference number, runs New client and deletes the row | 5 | IN |
| f-003-AT-07 | A registration at `cloudflare_ready` | Close the checkout without paying | No registry record, no instance | 5 | BR |
| f-003-AT-08 | A registration created 8 days ago | Run `registration_cleanup` | The row is gone | 6 | SC |
| f-003-AT-09 | A new instance | The Owner signs in for the first time | The wizard opens at `language` | 7 | LG |
| f-003-AT-10 | The wizard in progress | A Manager signs in | The setup-under-way page shows; `get_wizard` is refused with `not_allowed` | 7 | SC |
| f-003-AT-11 | A new instance of each product | Read `onboarding_steps` | The rows are the product's steps of specification 1.4, in order | 8 | BR |
| f-003-AT-12 | The `business_profile` step with no business name | "Done" | Refused with `check_failed` and f-004's message; the step stays `open` | 9 | BR |
| f-003-AT-13 | Three steps done | Sign out, sign in | The wizard opens at the fourth step | 9 | LG |
| f-003-AT-14 | The `tax_country` step | "Skip" | Refused with `not_skippable` | 9 | BR |
| f-003-AT-15 | Each step | Open it in each of the five languages | A help video, a tooltip and the progress indicator show, in that language | 10 | LG |
| f-003-AT-16 | The `business_profile` step | Open Settings from it | The Settings tab shows "Return to setup", which returns to the same step | 11 | LG |
| f-003-AT-17 | A completed wizard | `complete_step('tax_country')` with another country | Refused with `step_fixed` | 12 | BR |
| f-003-AT-18 | The wizard in progress | Open the public site and send an enquiry as a visitor | The holding page shows; the enquiry is refused | 13 | BR |
| f-003-AT-19 | Every required step done but one | Complete the last required step | `onboarding_status` is `completed`; the public site opens; Mgmt's amendment log records completion | 13, 14 | IN |
| f-003-AT-20 | An instance | Search for any Mybizz account or sign-in | None exists | 15 | SC |
| f-003-AT-21 | The `palette` step | Choose a palette | The preview changes at once; the choice is saved | 16 | LG |
| f-003-AT-22 | A domain whose MX points elsewhere | Choose domain mailboxes and request the records without confirming | Refused with `confirmation_needed` | 17 | BR |
| f-003-AT-23 | Domain mailboxes chosen and records requested | Wait until DNS and SES report them | MX points to Amazon SES; every record shows live; the step is done; the Owner's address exists | 17 | IN |
| f-003-AT-27 | A domain whose MX points to Google Workspace | Choose forwarding and request the records | Only the sending records are written; MX, the root SPF and an existing DMARC record are unchanged; once SES reports the identity verified the step is done and shows the inbound address | 17 | IN |
| f-003-AT-24 | The `payment_gateway` step | Connect Stripe in test mode | The step is done | 18 | IN |
| f-003-AT-25 | The `mb-1-fda` wizard complete | The finish screen | A test enquiry has run end to end and its results show | 13 | IN |
| f-003-AT-26 | A demo instance | Open the wizard | Every step shows the sample business's answers, read-only (f-014) | Limits | DM |
