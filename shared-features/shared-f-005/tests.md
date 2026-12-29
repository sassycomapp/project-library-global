---
title: "shared-f-005-tests"
updated: "2026-12-28"
doc-id: "mb-740a86cb"
type: test
tags: ["testing", "reports"]
aliases: ["mb-740a86cb"]
---
# shared-f-005 — Acceptance tests

Shared by every product that uses f-005. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-005-AT-01 | An instance with three months of records | Open the dashboard and count the queries | Only summary tables and the feed are read; no source table is searched for a figure | 1 | BR |
| f-005-AT-02 | A booking made at 10:15 | Wait for the next hourly run | Today's `booking_count` rises by one; the day has one `daily_summary` row | 2 | BR |
| f-005-AT-03 | `refresh_summaries` started twice at once | Read `daily_summary` | One row per day, with the right figures | 2 | BR |
| f-005-AT-04 | A business in `America/New_York` | A booking at 23:30 local time | It counts on that local day, not the UTC day | 2 | BR |
| f-005-AT-05 | One registered summary function fails | Run the summary task | The other figures are written; the failure is logged and retried next hour | 3 | BR |
| f-005-AT-06 | A payment of 120.00 with 20.00 tax, then a refund of 60.00, of which 10.00 is tax | Read the day's revenue | 50.00 in the system currency (100.00 less 50.00) | 4 | BR |
| f-005-AT-07 | Sample data present | Clear sample data (f-015) | Every day the sample covered is worked out again from the client's own records | 5 | DM |
| f-005-AT-08 | An instance of each product | Open the dashboard as Owner | The product's cards of 1.2 show, in order, and no other | 6 | LG |
| f-005-AT-09 | Revenue this week 1,200, last week 1,000 | Open the dashboard on "this week" | Revenue shows 1,200, +20% and the daily trend | 7 | LG |
| f-005-AT-10 | Signed in as Staff with two bookings today, others with ten | Open the dashboard | Only the Staff member's cards and own two bookings show | 8 | SC |
| f-005-AT-11 | Signed in as Customer | Call `get_dashboard` | Refused with `not_allowed` | 8 | SC |
| f-005-AT-12 | Signed in as Admin | Open the activity feed | No entry outside the Admin role's sight shows | 9 | SC |
| f-005-AT-13 | 12 customers with no booking for 90 days | Run the alert task, then act on the alert | The alert shows 12; acting enrols the 12 in the chosen sequence | 10 | BR |
| f-005-AT-14 | An open alert | The records are dealt with, then the task runs | The alert closes by itself | 10 | BR |
| f-005-AT-15 | A customer named on the dashboard | Click the name | The customer's record and communications log open | 11 | LG |
| f-005-AT-16 | Signed in as Manager | Open revenue by service, then call it as Admin | The view shows for the Manager; Admin is refused with `not_allowed` | 12 | SC |
| f-005-AT-17 | Any view | Export as PDF, then as CSV | Both files open with the view's rows; two `report_exported` audit rows exist | 13 | BR |
| f-005-AT-18 | A weekly report scheduled by a Manager | The Manager is deactivated, then the report falls due | Nothing is sent; the schedule is inactive | 14 | SC |
| f-005-AT-19 | A daily report scheduled | 06:00 business time | The report arrives as a PDF at the scheduling user's address only | 14 | IN |
| f-005-AT-21 | The dashboard | Open it in each of the five languages | Every card, label, tooltip and message is in that language; money is in the system currency | — | LG |
| f-005-AT-20 | A business in `Europe/London`, on the night the clocks go back | Hourly runs through the night | `refresh_alerts` runs once for that local date | 10 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-005/specification]]](C:/dev/project-library-global/shared-features/shared-f-005/specification.md).
- **Topics:** testing; reports.
