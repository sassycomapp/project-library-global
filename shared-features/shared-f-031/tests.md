---
title: "shared-f-031-tests"
updated: "2026-12-28"
doc-id: "mb-bdac7e50"
type: test
tags: ["bookings", "testing"]
aliases: ["mb-bdac7e50"]
---
# shared-f-031 — Acceptance tests

Shared by every product that uses f-031. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-031-AT-01 | A practitioner 09:00–17:00, a 60-minute service with 15 minutes buffer, a booking 10:00–11:00, an exception 14:00–15:00 | Ask free times for the day | No time overlaps 10:00–11:15 or 14:00–15:00; none ends after 17:00 | 1 | LG |
| f-031-AT-02 | Minimum notice 2 hours, window 90 days | Ask times for now + 1 hour and for day 91 | Neither is offered | 1 | BR |
| f-031-AT-03 | Two practitioners, one with three bookings that day | Book "any available" | The practitioner with fewer bookings is booked | 2 | LG |
| f-031-AT-04 | Mybizz-FDA, a lead assigned to Ana | Open the booking page from the lead | Ana's times are offered first; booking moves the lead to `meeting_booked` | 2 | LG |
| f-031-AT-05 | `at_customer` with 30 minutes travel | Ask times around a 12:00 booking | No time lies within 30 minutes of it | 3 | LG |
| f-031-AT-06 | A video service, practitioner with Google connected | Book | The confirmation carries a Google Meet link | 3 | IN |
| f-031-AT-07 | Two customers choose the same slot | Both confirm at once | One booking succeeds; the other gets `slot_taken` with the nearest free times | 4 | BR |
| f-031-AT-08 | A `confirmed` booking | Delete it through any function | No function deletes; only cancel exists | 5 | BR |
| f-031-AT-09 | A free consultation | Book | `confirmed` at once; confirmation with `.ics` and manage link | 6, 7 | LG |
| f-031-AT-10 | A `full` service | Book and leave Checkout unpaid for 32 minutes | `pending`, payment link emailed; the Checkout Session expires with the hold; the booking is `cancelled` and the slot is free | 6 | BR |
| f-031-AT-11 | A payment completed in the last second of the hold, processed after release, the slot still free | f-032 reports the payment | The booking is `confirmed` and `paid` | 6 | BR |
| f-031-AT-12 | A hold expired, the slot rebooked | The payment then succeeds | Refunded in full; customer and Owner told | 6 | BR |
| f-031-AT-13 | A booking tomorrow at 10:00 | Run the reminder task at 10:00 today and at 09:00 tomorrow, twice each | One 24-hour and one 1-hour reminder, each once | 7 | LG |
| f-031-AT-14 | Free cancellation 24 hours, booking in 48 hours | Reschedule from the manage link | Moved; a new invite sent | 8 | LG |
| f-031-AT-15 | Booking in 10 hours | Open the manage link | Reschedule and cancel are not offered; the business's contact details show | 8 | BR |
| f-031-AT-16 | A manage link | Use it after the start, and 21 times in an hour | `not_found` after the start; `rate_limited` on the 21st | 8 | SC |
| f-031-AT-17 | Paid £100, refund 50% after the window | Cancel inside the window; another cancelled after it | Refunds £100 and £50 | 9 | BR |
| f-031-AT-18 | A £20 deposit, no-show forfeits | Mark no-show | No refund; the no-show is on the contact | 9 | BR |
| f-031-AT-19 | The business cancels a paid booking | Cancel | Full refund | 9 | BR |
| f-031-AT-20 | A Staff practitioner | Call `get_calendar_items` for another practitioner | Only the Staff member's own items return | 10 | SC |
| f-031-AT-21 | The calendar open in week view | Change a booking elsewhere | The calendar shows it within 60 seconds; each navigation is one server call | 10 | LG |
| f-031-AT-22 | Google connected with a busy event 13:00–14:00 | Ask free times; then delete the Mybizz event in Google | 13:00–14:00 is not offered; the booking is flagged for the team member | 11 | IN |
| f-031-AT-23 | — | Inspect what the sync reads | Only free/busy and its own events | 11 | SC |
| f-031-AT-24 | A calendar connection in progress | Send the relay a `state` with a changed instance address, an expired `state`, and a used nonce | Each is refused; no code reaches an instance; no token is stored | 11 | SC |
| f-031-AT-25 | A session with 12 places, 11 taken | Book 2 places; then 1 | `slot_taken`; then booked, and the session shows full | 12 | BR |
| f-031-AT-26 | — | Create a weekly series of sessions until a date; cancel one session with paid bookings | Sessions exist each week; the cancelled session's bookings are refunded and told | 12 | LG |
| f-031-AT-27 | A service needing Room A, Room A booked 10:00–11:00 | Ask times | 10:00 is not offered though the practitioner is free | 13 | LG |
| f-031-AT-28 | A weekly series for 8 weeks, one week clashing | Create it | 7 bookings created; the clash is listed to move | 14 | LG |
| f-031-AT-29 | Mybizz-Subs member with allowance left | Book a class | The membership option is offered; choosing it books at no charge | 15 | IN |
| f-031-AT-30 | A booking from a LinkedIn landing page link | Book | `source_detail` holds the `utm_*` values; the contact exists | 16 | IN |
| f-031-AT-31 | Terms published | Book as a visitor | The acceptance box is shown and recorded | 16 | LG |
| f-031-AT-32 | A booking marked completed | Complete it | `booking_completed` is fired once with service name and team member; the on-the-day amount is invoiced | 5 | IN |
| f-031-AT-33 | Sample bookings, outside demo mode | Run reminders and the usage figure; open the calendar and the dashboard | No reminder sent; no sample booking in the usage figure; the calendar and dashboard show the sample bookings | 7 | BR |
| f-031-AT-34 | A Mybizz-Subs service; a non-member | Book it | The full price is charged at Checkout; no deposit, pay-on-the-day or invoice option | 6 | BR |
| f-031-AT-35 | A confirmed appointment of a service paid in full at booking | Repeat it weekly; complete the first repeat | Nothing is charged when the series is made; the repeat is invoiced when completed | 14 | BR |
| f-031-AT-36 | A confirmed appointment | Repeat it with an end date 13 months ahead | Refused `invalid` | 14 | BR |
| f-031-AT-37 | A visitor not signed in, typing the email of a customer with a package or membership | Book a covered service | No package or membership option; a booking asking for one is refused | 15 | SC |
| f-031-AT-38 | A connected team member with a private event in the main calendar | Inspect the granted scopes and the requests to Google | Only `calendar.freebusy` and `calendar.app.created`; no details of the private event are read | 11 | SC |
| f-031-AT-39 | A Manager, and a Staff member who takes no bookings | The Manager marks the Staff member as taking bookings | The booking page offers them by name, with no photo or specialisations until they add them; the same call by an Admin or Staff is refused `not_allowed` | 2 | SC |
| f-031-AT-40 | A practitioner signed in | Saves their own photo, specialisations and video link, then tries the same for a colleague | Their own are saved and show on the booking page; the colleague's are refused `not_allowed` for every role | 2 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-031/specification]]](C:/dev/project-library-global/shared-features/shared-f-031/specification.md).
- **Topics:** bookings; testing.
