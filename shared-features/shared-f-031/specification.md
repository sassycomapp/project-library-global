---
title: "shared-f-031-specification"
updated: "2026-12-28"
doc-id: "mb-a4d19245"
type: feature
tags: ["bookings", "payments", "messages", "outside services"]
aliases: ["mb-a4d19245"]
---
# shared-f-031 — Specification

Rule numbers are those of `scope.md`. Times are stored in UTC and computed in the business time zone (`business_profile.timezone`, f-004).

## 1. Behaviour

### 1.1 Set-up

1. Services → each service sets its duration, price, practitioners, meeting types, buffers, travel time, required room or equipment, group flag, payment option and cancellation terms, intake form, minimum notice (`min_notice_hours`, default 2) and booking window (`max_days_ahead`, default 90). Its images come from the media library (f-029); its video address shows through f-029's component. The `service_description` assist (f-022) writes the description. `save_service` also runs every check a product feature registers with `register_service_check(fn)`; `fn(service)` returns the fields it refuses, and the save is refused `invalid` with them.
2. Settings → Hours sets the business's opening hours (`availability_rules` with no practitioner) and closures; each practitioner's weekly hours and exceptions are set by the Owner or Manager, or by the practitioner for their own.
3. A practitioner is a user with `is_practitioner` (f-001), with photo, specialisations and `meeting_link`. The Owner or a Manager sets `is_practitioner` on the Users screen; each person edits their own photo, specialisations and `meeting_link` on their account (`save_practitioner`). Photo and specialisations are optional, since a team member's photo on a public page is their personal data; the public booking page shows the name, and the photo and specialisations when given.

### 1.2 Free times

1. `get_free_times(service, practitioner_or_any, date_from, date_to, places)` returns start times on the quarter hour that satisfy rule 1, for at most 31 days per call. For `at_customer` it reserves the service's travel time before and after; for a group service it returns the sessions with places left instead.
2. Busy time comes from: confirmed and pending bookings with their buffers and travel times, availability exceptions, the business's closures, and the practitioner's Google busy times (1.8).
3. With "any available", a time is free when at least one practitioner who delivers the service is free; at booking, the free practitioner with the fewest bookings that day is chosen, then by name.
4. The public booking page shows times in the visitor's own time zone, named, with a switch to the business's; in-person meetings show the business's time zone.

### 1.3 Booking

1. The flow: service → practitioner or "any available" → time (or session and places) → meeting type (and address for `at_customer`) → details (name, email, phone; pre-filled for a signed-in customer) → intake form when the service has one → notes → the payment option, with the alternatives of the price rules (1.10) → the f-026 acceptance box → confirm, whose button reads f-037's `book_and_pay` when the booking is paid at booking (f-037 specification 1.2 step 9).
2. `create_booking(...)` runs in one transaction: re-checks the slot, practitioner, resource and places (rule 4); on a clash returns `slot_taken` with the nearest free times; creates or updates the contact (f-016 `find_or_create_contact`, `add_contact_event`); records the source and the `utm_*` values from the page (f-020 rule 2, f-028), and `lead_id` when the booking follows a lead; calls f-026 `record_acceptance`; creates the booking with `booking_number` `BK-{year}-{sequence}`; for a group booking adds the places to `places_taken`.
3. The meeting link: for `video`, a Google Meet link is created with the calendar event when the practitioner's calendar is connected (1.8), else the practitioner's `meeting_link`; a video booking with neither is refused at set-up, since the service cannot offer `video` to that practitioner.
4. A booking with nothing to pay now is `confirmed` at once (rule 6). For `full` or `deposit`, the booking is `pending` with `hold_expires_at` 31 minutes ahead, and f-032 creates a Stripe Checkout Session for the amount with `expires_at` equal to `hold_expires_at`, embedded in the booking page so the flow has no outside redirect; the emailed payment link is that same session, so it ends with the hold.
5. On confirmation: the confirmation email (f-018 transactional) with the `.ics` invite, the manage link, the call link or address, and "Create your account" when the contact has no Customer account (f-025 specification 1.1 step 1); the event `booking_confirmed` (f-021); when the booking came from a front desk conversation on webchat, WhatsApp or SMS, a short fixed confirmation is also handed to f-049 `decide` on that channel with `metadata.reply_kind` `booking_confirmation`; for Mybizz-FDA, the lead moves to `meeting_booked` (`mb-1-fda-f-016-a`).
6. The booking voice form is registered with f-023 `register_voice_form("booking", …)`; the team books by the same `create_booking`, with the acceptance box left out for bookings made by the team.

### 1.4 Payment at booking (f-031.5)

Mybizz-Subs offers `full` only: a member beyond the allowance, or a non-member, pays the whole price at Checkout.

1. `full`: the price is paid at Checkout; `deposit`: the deposit is paid and the balance is invoiced at completion; `on_the_day`: invoiced at completion; `invoice`: an invoice with the service's payment terms is issued at booking (f-032).
2. f-032 calls `on_booking_paid(booking, payment)`: in one transaction the booking becomes `confirmed` and `payment_status` `paid` or `deposit_paid`. A payment that arrives after the hold released the booking confirms it only when the slot, practitioner, resource and places are all still free; otherwise f-032 refunds it in full and the customer and the Owner are told.
3. The task `release_expired_holds` runs every 5 minutes and cancels each `pending` booking whose hold has expired, freeing its time, resource and places; f-032's `checkout.session.expired` webhook releases the booking at once. The late-payment re-check of step 2 stays for the rare payment completed in the last moment before expiry.

### 1.5 Statuses

| From | To | When |
|---|---|---|
| `pending` | `confirmed` | Payment succeeds, or the team confirms |
| `pending` | `cancelled` | The hold expires, or it is cancelled |
| `confirmed` | `completed` | The team marks it; f-032 invoices `on_the_day` or the deposit balance; event `booking_completed` |
| `confirmed` | `no_show` | The team marks it; recorded on the contact; event `booking_no_show` |
| `confirmed` | `cancelled` | Cancelled by the customer or the business |
| `cancelled` | `confirmed` | Only the late payment of 1.4 step 2 |

`completed` and `no_show` are final. `booking_completed` is fired with the booking's id as the occurrence and `fields` `service_name`, `team_member_id` and `service_id`, for f-021's follow-up and f-024's review request (f-021 rule 5, f-024 specification 1.1).

### 1.6 Reschedule and cancel

A booking link sent in a front desk reply opens `/book` or `/book/{team member}` and holds the lead and the channel. The server signs it and checks the signature and the expiry; it discloses no contact data. The booking records that channel in `bookings.source`.

1. The manage link `/booking/{token}` carries a random token kept in `bookings.manage_token`, so that every email can carry the link; it is valid until the booking's start. Calls count against `check_rate("booking_manage:"+IP hash, 20, 1 hour)` (f-009).
2. The customer reschedules or cancels there or in the portal's My Bookings until `free_cancel_hours` before the start; after it the page shows the business's contact details. A reschedule moves the booking in one transaction with the checks of rule 4 and sends a new invite.
3. Cancellation: the slot, resource and places are freed; refunds follow rule 9 through f-032 `refund_payment`; a session paid through a price rule (1.10) returns to its package or allowance, which counts only bookings that are not cancelled; event `booking_cancelled`; an updated invite cancels the calendar entry.
4. The business cancels or reschedules from the booking at any time. `cancel_booking` takes `requested_by`: `business` refunds anything paid in full; `customer` (the customer asked the business to cancel) refunds by rule 9.

### 1.7 Reminders

The task `send_booking_reminders` runs every 15 minutes and sends, once each, the 24-hour and 1-hour reminders of every confirmed booking, with the call link or address and the manage link; `reminder_24h_sent_at` and `reminder_1h_sent_at` record them. For a booking from a front desk conversation on webchat, WhatsApp or SMS, each reminder is also handed to f-049 `decide` on that channel with `metadata.reply_kind` `booking_reminder`.

A booking message that waits for approval expires at the booking's start or cancellation, and is not sent after it.

### 1.8 Google Calendar (f-031.2)

1. My calendar, in the team member's own account settings, connects the signed-in team member's Google Calendar through one Mybizz-owned Google Cloud OAuth client, verified by Google for the scopes `calendar.freebusy` and `calendar.app.created`, whose consent screen links the Mybizz privacy notice (`mybizz.live/privacy.html`). The client id and secret are platform credentials of the instance (f-002), written by Mgmt (`mb-5-mgmt` f-074), never in the Vault and so never in an export.
   - The instance sends the team member to Google with a signed `state`: the instance address, the user, a nonce and a 10-minute expiry, as `base64url(JSON {instance, user, nonce, expires})`, a full stop, and `base64url(HMAC-SHA256)` of the first part with `oauth_state_key`.
   - Google returns to the one fixed redirect `https://mgmt.mybizz.live/_/api/google/callback`, a stateless relay served by Mgmt. It checks the signature and expiry, forwards the code and `state` to that instance's management action `connect_calendar_code` (registered by f-031) and returns the browser to the instance; it stores nothing and never sees a token. A `state` that fails is refused.
   - The instance checks the `state` again (signature, expiry, user, unused nonce), exchanges the code for the tokens with the relay's address as `redirect_uri`, and stores the refresh token in the Vault (f-002).
   - On connecting, the instance makes the "Mybizz bookings" calendar (`calendars.insert`) and keeps its id in `calendar_connections.google_calendar_id`; a reconnection uses it again where it still exists.
   - The watch endpoint of step 4 stays on the instance's own domain.
2. Free times subtract the free/busy answer of the member's main calendar and the "Mybizz bookings" calendar for the period asked, cached for 5 minutes.
3. Each booking of the team member is written as an event (`google_event_id`) in the "Mybizz bookings" calendar, with a Meet link for video meetings; reschedule moves it and cancellation deletes it.
4. A watch channel per connection on the "Mybizz bookings" calendar, renewed before `watch_expires_at`, reports changes; a deleted or moved Mybizz event is fetched by `sync_token`, and the booking is flagged for the team member to reschedule or cancel, with a `booking_changed` item (f-049 `raise_item`). Event details are read only from the "Mybizz bookings" calendar.
5. Disconnect revokes the token and removes the Vault entry. A failed token marks the connection disconnected and alerts the team member (f-005).

### 1.9 Group sessions, resources and recurring bookings

1. Group sessions (f-031.3): Services → a group service → add a session, or a weekly series until a date (`series_key` shared). Cancelling a session cancels its bookings with full refunds and tells each customer. f-031 registers the session booking route `/services/:slug/sessions` with f-027 `register_public_page` and offers open sessions to f-028's Event Registration template through `open_group_sessions(service)`.
2. Resources (f-031.4): Services → Resources lists rooms and equipment; a service's `required_resources` makes a time free only when one of them is free; the booking reserves it.
3. Recurring bookings (f-031.6): after a confirmed appointment the customer or the team may repeat it weekly, every two weeks or monthly until a date at most 12 months ahead; `recurring_series` holds the pattern; each occurrence is a booking created in one transaction; occurrences that clash are listed to be moved. Cancelling the series cancels its future occurrences. Nothing is charged at Checkout or invoiced when the series is made: an occurrence with a price to pay takes `payment_option` `on_the_day`, is invoiced when completed with the service's payment terms, and is paid on the day or against that invoice.

### 1.10 Price rules

`register_booking_price_rule(key, feature, fn)` is called at start-up by product features; `fn(contact, service, places, start_datetime)` runs inside `create_booking`'s transaction, opened at Anvil's default serializable isolation and never `relaxed`, so two bookings drawing on the same balance cannot both succeed; it returns an alternative (`package` with the package, `membership` with the remaining allowance) or nothing. The rules are called only for a signed-in customer (`contact` is that customer) or for a booking a team member makes (the booking's contact); for a visitor who is not signed in no alternative is offered, and `create_booking` refuses `invalid` a booking that asks for one. The booking page offers each alternative beside the service's own option; a chosen alternative sets `payment_option` and `payment_status` to it.

### 1.11 The calendar

1. Sales & Operations → Bookings → Calendar shows month, week (seven days across, times down) and day views, with practitioner and resource filters, and a status legend.
2. `get_calendar_items(start, end, practitioner, resource, show_cancelled)` returns only the bookings, sessions and blocked periods of the visible period, as plain items with a status and never a colour; for Staff the practitioner is always the signed-in user. The open calendar refreshes every 60 seconds.
3. Selecting a booking opens it; selecting an empty slot starts a booking with the practitioner, date and time filled in (Owner, Manager, Admin).
4. The colours come from the status tokens of `DESIGN.md` (f-010); each product's forms are built by `mb-form-builder`.

### 1.12 Figures, registrations and sample rows

1. `register_summary("f-031", summarise_bookings, …)` writes `service_performance` and `practitioner_performance` per day (f-005); revenue is filled only where the product takes payments. A second `register_summary("f-031", summarise_booking_day, "daily_summary")` writes `booking_count`, `meetings_attended` and `meetings_no_show`.
2. `register_usage("last_booking_date", …)` (f-012).
3. f-031 registers with f-023 the screen `bookings` (`register_voice_screen`), the voice questions (the schedule of a day or week, the next appointment, the first customer of the day and a customer's last booking), the booking voice form, the insights `busiest_days`, `popular_slots`, `availability_advice`, `cancellations_by_service` and `average_booking_value`, as the product has them, and today's bookings in the briefing; with f-022 the assists `service_description`, `booking_insights` and `availability_insights`, as the product has them; with f-025 My Bookings (`register_portal_section("my_bookings", …)`, upcoming bookings as its summary); with f-021 the events `booking_confirmed`, `booking_completed`, `booking_no_show` and `booking_cancelled`; with f-029 its image places (`services.images`); with f-016 `register_contact_link` for `bookings` and `recurring_series`; with f-003 `register_step` the check of the setup step `team` (at least one practitioner has weekly hours); with f-009 `bookings` (found through the contact; erase mode removes `special_requests`, `customer_address` and intake answers and keeps the booking for the accounts).
4. `register_dispute_evidence("booking", fn, on_closed)` (f-036 specification 1.2 step 1): `fn` gives the service, date and time, attendance status, the f-026 acceptance of the cancellation terms and the history of the manage link; `on_closed` marks the booking's payment status `disputed` when the dispute is lost.
5. In a product with f-037, at booking and cancellation f-031 calls f-037 `consumer_terms(contact, "service", service)`; the early-start acceptance, the refund within the period and the `leisure_dated` exception follow f-037 specification 1.4 step 1. f-031 registers `register_withdrawal_handler("booking", on_booking_withdrawn)`: a withdrawal cancels the booking and refunds by f-037 specification 1.4 step 1.
6. Outside demo mode, every public and portal read, the reminders, the calendar sync and the usage figures leave out sample rows (f-015 `is_sample`). The team's calendar, lists and figures show them while sample data exists (f-015 rule 11).

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_free_times` | Anyone | Service, practitioner, dates, places | Times or sessions | `invalid` |
| `create_booking` | Anyone; team members for others | Booking fields | Booking, checkout | `slot_taken`, `invalid`, `acceptance_needed` |
| `get_booking_by_token`, `reschedule_by_token`, `cancel_by_token` | Anyone with the link | Token, time | Booking | `not_found`, `window_passed`, `slot_taken`, `rate_limited` |
| `confirm_booking`, `complete_booking`, `mark_no_show`, `cancel_booking`, `reschedule_booking` | Owner, Manager, Admin; Staff for their own (`complete_booking`: also from a member check-in, f-052) | Booking; `cancel_booking` also `requested_by` | Booking | `invalid_status`, `slot_taken` |
| `get_calendar_items` | Team members | Period, filters | Items | — |
| `save_service`, `save_availability`, `save_exception`, `save_resource`, `save_group_session`, `save_intake_form` | Owner, Manager; practitioners for their own hours | Fields | Row | `invalid` |
| `create_recurring_series`, `cancel_recurring_series` | Customer for their own; Owner, Manager, Admin; Staff for their own | Booking, pattern, end | Series, clashes | `invalid` |
| `connect_calendar`, `disconnect_calendar` | The team member | — | Google's sign-in address; — | `oauth_failed` |
| `open_group_sessions` | Anyone | Service | Sessions with places left | — |
| `list_services` | Team members | — | Services, intake forms and practitioners | `not_allowed` |
| `get_availability` | Owner, Manager; Admin and Staff their own | Practitioner, or none for opening hours | Weekly rows and dated exceptions | `not_allowed` |
| `get_booking` | Team members; Staff their own | `booking_id` | The booking and its series | `not_allowed`, `not_found` |
| `save_practitioner` | Owner, Manager for `is_practitioner`; each team member for their own photo, specialisations and `meeting_link` | `user_id`, fields | — | `not_allowed`, `invalid` |
| `get_booking_page` | Anyone | Practitioner, optional | Active services, practitioners, intake fields, time zone | `not_found`, `rate_limited` |
| `get_calendar_connection` | Team members, own | — | `connected` | `not_allowed` |

Server-only: `on_booking_paid` (f-032), `register_booking_price_rule`, `register_service_check`, the tasks `release_expired_holds` (every 5 minutes), `send_booking_reminders` (every 15 minutes), `renew_calendar_watches` (daily), the Google watch endpoint, and the management action `connect_calendar_code`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `services`, `availability_rules`, `availability_exceptions`, `resources`, `group_sessions`, `booking_metadata_schemas` | Free times, booking page, calendar | Set-up screens |
| `bookings`, `recurring_series` | Calendar, portal, manage page, figures | Booking, statuses, tasks |
| `calendar_connections`, the Vault | Free times, event writing | Connect, sync |
| `service_performance`, `practitioner_performance`, `daily_summary` (booking columns) | f-005 | f-005 summary task |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Google OAuth through the Mybizz relay `mgmt.mybizz.live` (Mgmt) | Connecting a calendar (1.8 step 1) | Connecting fails with `oauth_failed`; bookings go on without the sync |
| Google Calendar API | Free/busy, events, Meet links, watch | Free times are computed without busy times for that member, and the member is alerted; event writes are retried |
| Stripe Checkout (through f-032) | Payment at booking | The hold and the emailed payment link remain |
| Amazon SES (through f-018) | Confirmations, invites, reminders | Retried by f-018 |

## 5. Security

- Every team function checks the role on the server; Staff are limited to their own bookings in every function, the calendar included.
- Manage tokens are random, valid until the start, and rate-limited.
- Google tokens are in the Vault; the sync reads free/busy and its own events only. The OAuth `state` is signed, expires in 10 minutes and is used once; the relay holds no data.
- Money and time logic run on the server only.

## 6. Text and languages

Emails, invites and the manage page are in the customer's own language when the customer has an account, else in the business language (decision 26). Service texts are in the business language. Fixed texts exist in the five languages.

## Links

- **Governs:** [[[default:adr-global/adr-timezone-utc-storage-display-conversion]]](C:/dev/project-library-global/adr-global/adr-timezone-utc-storage-display-conversion.md) (storing and showing times); [[[default:security-global/threat-models/sec-business-logic-race-conditions]]](C:/dev/project-library-global/security-global/threat-models/sec-business-logic-race-conditions.md) (double booking); [[[default:security-global/threat-models/sec-third-party-calendar-access]]](C:/dev/project-library-global/security-global/threat-models/sec-third-party-calendar-access.md) (Google Calendar); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) and [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md) (outside services); [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) (scheduled tasks); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** the features under "Depends on" in the scope, and these, which only this specification names: [[[default:shared-features/shared-f-003/scope|f-003]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (setup steps); [[[default:shared-features/shared-f-010/scope|f-010]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (status colours); [[[default:shared-features/shared-f-036/scope|f-036]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md) (dispute evidence); [[[default:shared-features/shared-f-037/scope|f-037]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md) (consumer terms); [[[default:shared-features/shared-f-049/scope|f-049]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (front desk replies).
- **Built from:** [[[default:shared-features/shared-f-031/scope|the scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-031/shared-f-031-schema]]](C:/dev/project-library-global/shared-features/shared-f-031/shared-f-031-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-031/tests|the acceptance tests]]](C:/dev/project-library-global/shared-features/shared-f-031/tests.md).
- **Topics:** bookings; payments; messages; outside services.
