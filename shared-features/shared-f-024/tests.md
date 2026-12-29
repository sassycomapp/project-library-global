---
title: "shared-f-024-tests"
updated: "2026-12-28"
doc-id: "mb-ab87a136"
type: test
tags: ["testing", "website pages"]
aliases: ["mb-ab87a136"]
---
# shared-f-024 — Acceptance tests

Shared by every product that uses f-024. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-024-AT-01 | Mybizz-CS | Complete a booking | One review request is sent to the customer, in the customer's language | 1 | LG |
| f-024-AT-02 | Mybizz-Subs | A member joins; 30 days pass | One review request is sent on day 30 | 1 | LG |
| f-024-AT-03 | Review requests switched off | Complete a booking | No request | 1 | LG |
| f-024-AT-04 | A request sent to a customer 10 days ago | Complete another booking for the customer | No second request | 2 | BR |
| f-024-AT-05 | A booking of a sample contact; a contact with `do_not_contact` | Complete both | No request is sent to either | 2 | BR |
| f-024-AT-06 | The same booking-completed event fired twice | Inspect `reviews` | One row | 2 | BR |
| f-024-AT-07 | A review link | Submit a rating of 4 and a comment; open the link again | The form showed the publication and deletion notice; the review awaits approval; the second visit shows the link as used | 3, 4 | LG |
| f-024-AT-08 | A link 61 days old | Open it | The form is refused as expired | 3 | SC |
| f-024-AT-09 | — | Submit 11 reviews from one address within an hour | The 11th is refused as rate-limited | 3 | SC |
| f-024-AT-10 | A signed-in Customer with a requested review | Open My Reviews and submit | The review awaits approval | 3 | LG |
| f-024-AT-11 | Two signed-in Customers | One submits a review requested of the other, by its id | Refused as `not_found` | 3 | SC |
| f-024-AT-12 | A review awaiting approval | Open the public website | The review does not show; the dashboard shows 1 review awaiting | 4 | BR |
| f-024-AT-13 | A review of 1 star | The Owner declines it | It never shows; no reason is asked | 5 | BR |
| f-024-AT-14 | Approved reviews of 5, 4 and 3 stars by Sarah Johnson and others | Open the public reviews | "Sarah J." with rating, comment and date; average 4.0 of 3 | 6 | LG |
| f-024-AT-15 | A client whose business language is French, with approved reviews | Open the public reviews | The fixed line on how reviews are collected shows beside the average, in French | 6 | LG |
| f-024-AT-16 | An approved review by a Customer | The Customer deletes it in the portal | It is gone from the website and the client's list | 7 | LG |
| f-024-AT-17 | — | Add a testimonial with a photo | It saves and shows "Provided by the business" | 8 | LG |
| f-024-AT-18 | 10 items selected | Select an 11th; select a declined review | Both are refused | 9 | BR |
| f-024-AT-19 | Sample reviews present, outside demo mode | Open the public website | No sample review or testimonial shows | 10 | BR |
| f-024-AT-20 | A contact with reviews | Erase the contact (f-009) | The contact's reviews are deleted | 11 | SC |
| f-024-AT-21 | A comment holding `<script>` | Approve it and open the website | It shows as plain text | 6 | SC |
| f-024-AT-22 | A customer with language `de` | Receive the request and open the form | Both are in German | 12 | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md); [[[default:shared-features/shared-f-024/specification]]](C:/dev/project-library-global/shared-features/shared-f-024/specification.md).
- **Topics:** testing; website pages.
