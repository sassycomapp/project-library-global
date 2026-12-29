---
title: "shared-f-037-tests"
updated: "2026-12-28"
doc-id: "mb-64ff03eb"
type: test
tags: ["personal data and law", "testing"]
aliases: ["mb-64ff03eb"]
---
# shared-f-037 — Acceptance tests

Shared by every product that uses f-037. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-037-AT-01 | A release | Load the rule sets | Four sets; every value has a source and a date | 1 | DM |
| f-037-AT-02 | Settings | Set the `GB` goods period to 10 days; then to 30 | 10 refused `below_minimum`; 30 saved and applied | 1 | BR |
| f-037-AT-03 | A French consumer of a UK client | Buy | The `EU` set applies | 2 | BR |
| f-037-AT-04 | A Japanese consumer of a UK client | Buy | The `GB` set applies | 2 | BR |
| f-037-AT-05 | A company with a verified tax number | Buy | No consumer set; no withdrawal offered | 2 | BR |
| f-037-AT-06 | A UK consumer, goods delivered 13 days ago | Cancel from the portal | Accepted; refund due 14 days after return, including standard delivery | 3 | LG |
| f-037-AT-07 | The same, 15 days after delivery | Cancel | `period_ended` | 3 | BR |
| f-037-AT-08 | A UK consumer booking an appointment in 5 days | Book without the early-start box | Only dates after the 14-day period are offered | 4 | BR |
| f-037-AT-09 | The same with the box accepted; the service's free-cancellation time passed | Cancel before the appointment | Full refund, whatever the service policy | 4 | BR |
| f-037-AT-10 | A service marked `leisure_dated` | Book and view rights | No cancellation right shown; the service's policy applies | 4 | LG |
| f-037-AT-11 | An EU consumer buying a download | Buy without consent; then with consent | Without: released after 14 days. With: released at once, right ends | 5 | BR |
| f-037-AT-12 | A product marked `made_to_specification` | A UK consumer cancels | No cancellation right | 6 | BR |
| f-037-AT-13 | A US member who joined online | Cancel online | Ended in one step; end-of-contract email sent | 7 | LG |
| f-037-AT-14 | A UK monthly membership joined on 1 June 2027 | Run notices to December | One reminder before the 1 December payment, in the stated window | 7 | BR |
| f-037-AT-15 | A UK annual membership | Approach renewal | Reminders 42–28 and 7–3 days before; a renewal cooling-off notice after renewal | 7 | BR |
| f-037-AT-16 | A UK trial ending | Approach the end | A reminder 7–3 days before conversion; 14-day renewal cooling-off after | 7 | BR |
| f-037-AT-17 | A Californian member on a 60-day free trial | Approach the end | A notice 7 to 3 days before conversion | 7 | BR |
| f-037-AT-18 | A Californian annual member | Owner raises the price 20 days ahead; then 35 days ahead | First refused `notice_too_short`; second: notice with old and new price and how to cancel, 30 to 14 days before | 7 | BR |
| f-037-AT-19 | A monthly member joined a year ago | Reach the anniversary | Annual reminder of terms, charges and how to cancel | 7 | BR |
| f-037-AT-20 | A member cancelling online, a retention offer set | Open cancel | "Cancel now" shown beside the offer; one click cancels | 7 | LG |
| f-037-AT-21 | A client with EU consumers | Open any public page | "Withdraw from contract here" in the footer | 8 | LG |
| f-037-AT-22 | An order within its period | Withdraw on `/withdraw` | Recorded; confirmation email at once; the refund starts | 8 | LG |
| f-037-AT-23 | `/withdraw` | 11 attempts in an hour; an unknown reference | `rate_limited`; same answer as a known one | 8 | SC |
| f-037-AT-24 | A Canadian consumer | Buy | Full terms shown before payment; copy emailed at once | 9 | LG |
| f-037-AT-25 | A variant at 20.00 for 60 days, then 25.00 for 10 days, then 18.00 with compare-at 25.00 | Any visitor opens the product | Earlier price 20.00 shown, not 25.00 | 10 | BR |
| f-037-AT-26 | A sale, then a release changing a value | View the sale's rights | Unchanged; the sale keeps its rule-set version | 11 | DM |

## Links

- **Built from:** [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-037/specification]]](C:/dev/project-library-global/shared-features/shared-f-037/specification.md).
- **Topics:** personal data and law; testing.
