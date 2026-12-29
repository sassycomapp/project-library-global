---
title: "shared-f-019-tests"
updated: "2026-12-28"
doc-id: "mb-c08c2c0a"
type: test
tags: ["testing", "marketing"]
aliases: ["mb-c08c2c0a"]
---
# shared-f-019 — Acceptance tests

Shared by every product that uses f-019. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-019-AT-01 | A broadcast to a segment of 3 consenting contacts | Schedule it for 10:00 and run the task after 10:00 | Each contact receives one email; the campaign is `completed` | 1, 3 | LG |
| f-019-AT-02 | A sequence of 3 emails, delays 0, 2 and 5 days | Enrol a contact and run the task over 7 days | The emails arrive on days 0, 2 and 7 at the send hour; the enrolment is `completed` | 1 | LG |
| f-019-AT-03 | Staff and Admin users; marketing switched off | Save a campaign as each, and as the Owner | Staff and Admin refused; the Owner refused with `marketing_off` | 2 | SC |
| f-019-AT-04 | A campaign with `{first_name}` | Send it to "Anna" | The email reads "Anna"; it comes from the campaign's address on the verified domain | 3 | LG |
| f-019-AT-05 | An active sequence with trigger `lead_captured` and exit `payment_received` | Capture a lead twice, then record a payment | One enrolment; it ends with `exit_event` | 4 | BR |
| f-019-AT-06 | A new Mybizz-Subs instance in German | Finish the wizard twice | New Member Welcome and Win-Back exist once each, as German drafts | 5 | DM |
| f-019-AT-07 | 24,000 marketing emails sent this month | Schedule a broadcast to 1,500 recipients | Refused with `over_monthly_limit`; the editor shows both figures | 6 | BR |
| f-019-AT-08 | A broadcast | Send a test as a Manager | Only the Manager's own address receives it, marked "Test" | 7 | SC |
| f-019-AT-09 | Recipients: one with `do_not_contact`, one without consent, one restricted, one sample | Send the broadcast and enrol all four in a sequence | Nothing reaches any of them; the restricted one and the sample are not enrolled; the other two enrolments end with their reasons | 8 | BR |
| f-019-AT-10 | A fair-use pause on marketing | Run the task with enrolments due | Nothing is sent; the enrolments stay and send after the pause ends | 8 | BR |
| f-019-AT-11 | A sent campaign | Inspect an email; deliver it and click a link | The email holds no open-tracking image; the day's row counts one delivered and one click | 9 | IN |
| f-019-AT-12 | A contact clicked campaign A on day 1 and campaign B on day 3 | Record a payment of £80 on day 5, and another on day 12 | B gains one conversion and £80; A gains nothing; the day-12 payment counts for neither | 10 | BR |
| f-019-AT-13 | A campaign sent to 100 with 3 unsubscribes this week | Run the alert refresh | The `high_unsubscribe` alert names the campaign | 11 | IN |
| f-019-AT-14 | A contact enrolled with clicks | Erase the person (f-009) | The enrolment and clicks are gone; the day's figures are unchanged | 12 | SC |
| f-019-AT-15 | A contact enrolled | Unsubscribe from the email's link | Every enrolment of the contact ends `unsubscribed`; the day's row counts one unsubscribe | 4, 9 | BR |
| f-019-AT-16 | A broadcast to 1,000 contacts | Stop the task after 400 sends, then run it twice | The other 600 receive one email each; none of the first 400 receives a second | 1 | DM |
| f-019-AT-17 | 50 enrolments due | Start two runs of the task at once | Each contact receives exactly one email | 1 | DM |
| f-019-AT-18 | The campaign screens | Open them in the five languages | Every screen text is in that language | — | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md); [[[default:shared-features/shared-f-019/specification]]](C:/dev/project-library-global/shared-features/shared-f-019/specification.md).
- **Topics:** testing; marketing.
