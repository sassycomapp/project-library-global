---
title: "shared-f-031-scope"
updated: "2026-12-28"
doc-id: "mb-330f8e5b"
type: feature
tags: ["bookings", "payments", "messages", "outside services"]
aliases: ["mb-330f8e5b"]
---
# shared-f-031 — Scope

## Purpose

The one Mybizz booking engine, on the instance's own tables: customers book appointments and group places at times that are truly free, pay as the service requires, and receive confirmations, invites and reminders; the team runs the day from one calendar, with an optional Google Calendar sync per team member.

## Parts

| Part | What it is | Products |
|---|---|---|
| f-031.1 | Appointments: services, free times, meeting types, the booking flow, confirmations, reminders, reschedule and cancellation, the calendar | mb-1-fda, mb-2-subs, mb-3-cs |
| f-031.2 | Google Calendar busy-time sync per team member | mb-1-fda, mb-2-subs, mb-3-cs |
| f-031.3 | Group sessions and classes | mb-2-subs, mb-3-cs |
| f-031.4 | Rooms and equipment booked with a booking | mb-2-subs, mb-3-cs |
| f-031.5 | Payment at booking: in full, by deposit or on the day, or by invoice | mb-2-subs (in full only), mb-3-cs |
| f-031.6 | Recurring bookings | mb-1-fda, mb-3-cs (decision 13) |

## Rules

1. A free time is a start time in a practitioner's weekly hours, inside the business's opening hours, outside every exception, booking, buffer, travel time and Google busy time, with the required room or equipment free, at least the service's minimum notice ahead and at most its booking window ahead. Free times are computed by the server only; nothing else, the AI included, ever proposes a time.
2. A customer books a service with a chosen practitioner or "any available"; with "any available" the server books the free practitioner with the fewest bookings that day. In Mybizz-FDA a lead's assigned team member is offered first, and the booked team member becomes the assigned one.
3. Meeting types per service: at the business, at the customer's location (address taken; travel time before and after blocked), video call and phone call. A video call carries a Google Meet link when the practitioner's Google Calendar is connected, else the practitioner's own meeting link.
4. Double booking is impossible: the server checks the slot, the practitioner, the room or equipment and the places again inside the transaction that creates or moves a booking.
5. A booking is `pending`, `confirmed`, `completed`, `no_show` or `cancelled`, with the transitions of specification 1.5. Bookings are never deleted.
6. A booking with nothing to pay now (free, on the day, by invoice, a package session, a membership allowance) is confirmed at once. A booking paid online is held as `pending` for 31 minutes, just over the shortest life of a Stripe Checkout Session, with the same payment page also emailed; both end with the hold, and the booking is released. In Mybizz-Subs a booking that has a price to pay is paid in full online.
7. Every confirmation and reschedule email carries a calendar invite and a link to manage the booking. Reminders go 24 hours and 1 hour before, each with the call link or address. Emails go through f-018.
8. The customer reschedules or cancels from the manage link or the customer portal (f-025) until the service's free-cancellation time; after it, the customer contacts the business. The business reschedules or cancels at any time.
9. Cancellation and no-show money follow the service: cancelled by the customer before the free-cancellation time, a full refund; after it, the service's refund percentage; a no-show forfeits a deposit when the service says so; cancelled by the business, always a full refund. Refunds are made through f-032. A consumer's statutory cancellation right gives more where it applies (f-037 specification 1.4 step 1).
10. The calendar shows bookings, group sessions and blocked times by month, week and day. The Owner, Managers and Admins see every practitioner; Staff see only their own bookings, enforced on the server.
11. Google Calendar sync (f-031.2) is the team member's choice: busy times leave the free times, each booking is written to a "Mybizz bookings" calendar that Mybizz makes in the member's Google account, and a moved or deleted event there is picked up. In the member's other calendars Mybizz reads only busy times, never event details.
12. A group session (f-031.3) has a place limit; each place is a booking against it; a full session cannot be booked. The business creates sessions one at a time or as a weekly series until a date.
13. A service may require a room or piece of equipment (f-031.4); it is reserved with the booking and freed when the booking is cancelled.
14. Recurring bookings (f-031.6) repeat weekly, every two weeks or monthly, until an end date at most 12 months ahead; each occurrence is a booking checked for free time when the series is made, and occurrences that clash are listed for the customer to move. A repeat is never paid up front: where it has a price to pay, it is paid on the day or by invoice.
15. Product features adjust what a booking costs through price rules: a package session (`mb-3-cs` f-056) or a membership allowance (`mb-2-subs` f-050) is offered beside the service's own payment option. Both are offered only to a signed-in customer, or on a booking a team member makes for the customer, so a typed email never uses another person's sessions.
16. The booking flow follows f-026 at its agreement point, records the source (f-020 rule 2), and creates or updates the contact (f-016).

## Limits

- No waiting lists, no booking for several services in one visit, no SMS reminders except for a booking from a front desk conversation by SMS (specification 1.7), no two-way sync of event details with Google, no other calendar providers.

## Depends on

- [[[default:shared-features/shared-f-001/scope|f-001]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) users and practitioners; [[[default:shared-features/shared-f-002/scope|f-002]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) the Vault; [[[default:shared-features/shared-f-004/scope|f-004]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) time zone and settings; [[[default:shared-features/shared-f-005/scope|f-005]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) summaries; [[[default:shared-features/shared-f-009/scope|f-009]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) personal data and rate limits; [[[default:shared-features/shared-f-012/scope|f-012]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) usage; [[[default:shared-features/shared-f-015/scope|f-015]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) sample rows; [[[default:shared-features/shared-f-016/scope|f-016]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) contacts and leads; [[[default:shared-features/shared-f-018/scope|f-018]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) email; [[[default:shared-features/shared-f-020/scope|f-020]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) sources; [[[default:shared-features/shared-f-021/scope|f-021]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) business events; [[[default:shared-features/shared-f-022/scope|f-022]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) assists; [[[default:shared-features/shared-f-023/scope|f-023]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) voice; [[[default:shared-features/shared-f-024/scope|f-024]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md) reviews; [[[default:shared-features/shared-f-025/scope|f-025]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) portal; [[[default:shared-features/shared-f-026/scope|f-026]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) acceptance; [[[default:shared-features/shared-f-027/scope|f-027]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) public pages; [[[default:shared-features/shared-f-028/scope|f-028]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md) event registration; [[[default:shared-features/shared-f-029/scope|f-029]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md) media; [[[default:shared-features/shared-f-032/scope|f-032]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) payments, invoices and refunds.

## Links

- **Tested by:** [[[default:shared-features/shared-f-031/tests|the acceptance tests]]](C:/dev/project-library-global/shared-features/shared-f-031/tests.md).
- **Topics:** bookings; payments; messages; outside services.
