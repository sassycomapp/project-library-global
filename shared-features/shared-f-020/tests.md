---
title: "shared-f-020-tests"
updated: "2026-12-28"
doc-id: "mb-f85a011f"
type: test
tags: ["testing", "contacts"]
aliases: ["mb-f85a011f"]
---
# shared-f-020 — Acceptance tests

Shared by every product that uses f-020. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-020-AT-01 | No contact for `anna@example.com` | Submit the enquiry form as Anna | One contact and one lead at `new_enquiry`, linked, created together | 1 | DM |
| f-020-AT-02 | A contact for `anna@example.com` | Submit a capture form as Anna, from a link with `utm_source=linkedin` | No second contact; a new lead whose source detail holds `linkedin`, the page and the form | 1, 2 | DM |
| f-020-AT-03 | A capture form | Submit without ticking the consent box | The contact has no marketing consent; the box was shown unticked; the Privacy Policy link is beside the form | 3 | SC |
| f-020-AT-04 | The enquiry form | Submit with the hidden field filled; submit within 2 seconds; submit 6 times in an hour from one address | Each stopped submission sees the thank-you and creates nothing; `spam_blocked` counts them | 4 | SC |
| f-020-AT-05 | The enquiry form | Submit with neither email nor telephone, and a message of 1,001 characters | Refused with `invalid_field` | 5 | LG |
| f-020-AT-06 | `allowed_origins` lists `abc.com` | Paste the line of code on `abc.com` and on `other.com` | The form shows on `abc.com` only | 6 | SC |
| f-020-AT-07 | The enquiry form on the client's website | Submit an enquiry | It appears at the front desk as a web form message of the new lead | 7 | IN |
| f-020-AT-08 | Staff user | Save a capture form | Refused | 8 | SC |
| f-020-AT-09 | An active capture form with a download, on a landing page | Submit it | The thank-you and the download link show; one email carries them; the link fails after 7 days | 9, 10 | IN |
| f-020-AT-10 | A capture form naming sequence S; an active sequence T with trigger `lead_captured` | Submit with consent, and again as another visitor without consent | Each contact is in S and T once; the first is sent sequence email only after confirming consent; the second receives the download and is sent no sequence email | 11 | BR |
| f-020-AT-11 | A form viewed 10 times with 2 submissions | Read its figures after one contact pays | 10 views, 2 submissions, 1 customer | 12 | DM |
| f-020-AT-12 | `account_state.public` `closed` | Open and submit each form | "Temporarily unavailable"; nothing is created | 13 | BR |
| f-020-AT-13 | An inactive capture form | Submit it | Refused with `form_inactive` | 8 | LG |
| f-020-AT-14 | Six submissions from one address | Inspect `rate_limits`, then run f-009's hourly clean-up after the hour | The row's identifier is `form:` and a hash, never the address; it is gone after the clean-up | 4 | SC |
| f-020-AT-15 | A capture form | Submit with the box ticked; open the confirmation link, then press Confirm | After submitting, consent is pending and no sequence email goes; opening the link alone changes nothing; after Confirm, consent is confirmed with the date and source, and the sequence sends | 3, 11 | SC |
| f-020-AT-16 | Two contacts from a capture form with consent pending, enrolled in a sequence whose step 1 is due at once | Run the task; the first confirms on day 2; the second never confirms; run the task daily to day 31 | Both are held as `consent_pending`; the first receives step 1 after confirming; the second's enrolment ends `no_consent` once 30 days have passed | 3, 11 | BR |
| f-020-AT-17 | A business in Italian | Open each form | Every fixed text is in Italian | 14 | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-020/specification]]](C:/dev/project-library-global/shared-features/shared-f-020/specification.md).
- **Topics:** testing; contacts.
