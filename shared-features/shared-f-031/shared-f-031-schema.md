---
title: "shared-f-031-schema"
updated: "2026-12-28"
doc-id: "mb-9b513ecc"
type: feature
tags: ["database", "bookings"]
aliases: ["mb-9b513ecc"]
---
# shared-f-031 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## f-031.1

### `services`
The services the business offers; each product presents them on its own pages.

| Column | Type | Notes |
|---|---|---|
| `service_id` | string | Unique id |
| `name` | string | |
| `slug` | string | Unique; public address `/services/{slug}` |
| `description` | string | |
| `category` | string | |
| `pricing_model` | string | `duration` (time slots) / `unit` (delivered work, ordered, no slot) |
| `price` | number | In the system currency, excluding tax |
| `duration_minutes` | number | For `duration` services |
| `hourly_rate` | number | Default rate for time entries, in the system currency |
| `practitioners` | links → users | Practitioners who deliver the service |
| `meeting_types` | simpleObject | List of `at_business` / `at_customer` / `video` / `phone` |
| `travel_buffer_minutes` | number | Before and after a booking at the customer's location |
| `buffer_minutes` | number | Kept free after every booking of the service |
| `is_group` | bool | Booked by places in a group session |
| `required_resources` | links → resources | A booking needs one of these free; empty = none needed |
| `payment_option` | string | `full` / `deposit` / `on_the_day` / `invoice` |
| `deposit_amount` | number | For `deposit`, in the system currency |
| `tax_code` | string | Stripe tax code |
| `free_cancel_hours` | number | Hours before start for free cancellation |
| `leisure_dated` | bool | A leisure service on a set date, with no statutory cancellation right (f-037 specification 1.4 step 1) |
| `refund_percentage` | number | Refunded after that point |
| `no_show_forfeit_deposit` | bool | Default True |
| `payment_terms_days` | number | For `invoice`; empty = `business_profile.default_payment_terms_days` |
| `intake_schema_id` | link → booking_metadata_schemas | Intake form; empty = none |
| `min_notice_hours` | number | Default 2 |
| `max_days_ahead` | number | Default 90 |
| `images` | links → files | Images of the media library (f-029) |
| `video_url` | string | Empty hides the video (f-029) |
| `is_active` | bool | Only active services are public |
| `from_price` | string | Price text as the client approves it, e.g. "from £300" |
| `delivery_expectation` | string | |
| `ideal_client` | string | |
| `qualifying_questions` | simpleObject | List of strings |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### `availability_rules`
Weekly hours. A row with no practitioner is the business's opening hours.

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | Empty = the business |
| `day_of_week` | number | `0` Monday to `6` Sunday |
| `start_time` | string | `HH:MM`, business time zone |
| `end_time` | string | `HH:MM` |
| `is_active` | bool | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### `availability_exceptions`
Blocked dates and one-off changes. A row with no practitioner applies to the whole business.

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | Empty = the business |
| `exception_date` | date | |
| `start_time` | string | `HH:MM`; empty = the whole day |
| `end_time` | string | `HH:MM` |
| `is_available` | bool | False = blocked |
| `reason` | string | Shown on the calendar as the block's title |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### `booking_metadata_schemas`
Intake forms.

| Column | Type | Notes |
|---|---|---|
| `schema_name` | string | |
| `booking_type` | string | `appointment` / `order` |
| `field_definitions` | simpleObject | Fields, types, labels, required flags |
| `is_active` | bool | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### `bookings`
Appointments and group places (f-031).

| Column | Type | Notes |
|---|---|---|
| `booking_id` | string | Unique id |
| `booking_number` | string | `BK-{year}-{sequence}` |
| `tax_country_mismatch` | bool | Billing or shipping country differs from the confirmed one after payment (f-033) |
| `contact_id` | link → contacts | |
| `service_id` | link → services | |
| `practitioner_id` | link → users | |
| `resource_id` | link → resources | The room or equipment reserved; empty = none |
| `group_session_id` | link → group_sessions | For a group booking |
| `places` | number | Places booked in a group session; `1` otherwise |
| `customer_package_id` | link → customer_packages | When a package session is used |
| `recurring_series_id` | link → recurring_series | When part of a recurring booking |
| `lead_id` | link → leads | Mybizz-FDA: the lead the meeting was booked for |
| `booking_type` | string | `appointment` / `group` |
| `meeting_type` | string | `at_business` / `at_customer` / `video` / `phone` |
| `customer_address` | simpleObject | For `at_customer` |
| `call_link` | string | For `video` |
| `status` | string | `pending` / `confirmed` / `completed` / `no_show` / `cancelled` |
| `start_datetime` | datetime | |
| `end_datetime` | datetime | |
| `travel_before_minutes` | number | For `at_customer` |
| `travel_after_minutes` | number | For `at_customer` |
| `currency` | string | The display currency the customer pays in |
| `total_price` | number | In `currency` |
| `payment_option` | string | `none` (no charge: Mybizz-FDA meetings and free consultations) / `full` / `deposit` / `on_the_day` / `invoice` / `package` / `membership` (Mybizz-Subs booking allowance) |
| `deposit_amount` | number | For `deposit`, in `currency` |
| `payment_status` | string | `none` / `unpaid` / `deposit_paid` / `paid` / `pay_on_day` / `invoiced` / `package` / `membership` / `refunded` / `disputed` (a lost dispute, f-036) |
| `hold_expires_at` | datetime | For `pending`: 31 minutes after creation |
| `special_requests` | string | |
| `metadata` | simpleObject | Intake form answers |
| `source` | string | Where the customer came from (blog, landing page, social, direct) |
| `source_detail` | simpleObject | `utm_source`, `utm_medium`, `utm_campaign` and referrer (f-020 rule 2) |
| `manage_token` | string | The manage link's random token (specification 1.6) |
| `needs_attention` | bool | Set when the Google event was moved or deleted (specification 1.8 step 4) |
| `reminder_24h_sent_at` | datetime | Set when sent, so it is sent once |
| `reminder_1h_sent_at` | datetime | Set when sent |
| `cancelled_at` | datetime | |
| `google_event_id` | string | The event written to the practitioner's "Mybizz bookings" Google calendar, when connected |
| `invoice_ids` | links → invoice | Invoices issued for this record |
| `payment_ids` | links → payments | Payments, refunds and chargebacks |
| `credit_note_ids` | links → credit_notes | Credit Notes |
| `created_at` | datetime | |
| `updated_at` | datetime | |

Status lifecycle: specification 1.5.

### `service_performance`
Figures per service per day, written through f-005's summary task.

| Column | Type | Notes |
|---|---|---|
| `service_id` | link → services | |
| `date` | date | By the business's time zone |
| `revenue` | number | In cents of the system currency; empty where the product takes no payments |
| `booking_count` | number | |
| `completed_count` | number | For the completion rate |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### `practitioner_performance`
Figures per practitioner per day, written through f-005's summary task.

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | |
| `date` | date | By the business's time zone |
| `revenue` | number | In cents of the system currency; empty where the product takes no payments |
| `booking_count` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## f-031.2

### `calendar_connections`
A team member's Google Calendar (f-031). Busy times block the team member's availability; bookings are written to a "Mybizz bookings" calendar in the member's Google account. Tokens are in the Vault.

| Column | Type | Notes |
|---|---|---|
| `user_id` | link → users | |
| `google_calendar_id` | string | The "Mybizz bookings" calendar Mybizz made |
| `connected` | bool | |
| `sync_token` | string | Google's incremental sync token |
| `watch_channel_id` | string | Google push-notification channel |
| `watch_expires_at` | datetime | Renewed before expiry by a scheduled task |
| `last_synced_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## f-031.3

### `group_sessions`
Sessions of a group service (f-031, UF-07).

| Column | Type | Notes |
|---|---|---|
| `service_id` | link → services | A service with `is_group` |
| `practitioner_id` | link → users | |
| `resource_id` | link → resources | Optional |
| `start_datetime` | datetime | |
| `end_datetime` | datetime | |
| `place_limit` | number | |
| `places_taken` | number | Updated in the same call as each booking and cancellation |
| `series_key` | string | Shared by the sessions of one weekly series |
| `location` | string | For an in-person session |
| `call_link` | string | For an online session |
| `status` | string | `scheduled` / `completed` / `cancelled` |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## f-031.4

### `resources`
Rooms and equipment that can be booked (f-031).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `resource_type` | string | `room` / `equipment` |
| `description` | string | |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## f-031.6

### `recurring_series`
A recurring booking's pattern (f-031).

| Column | Type | Notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `service_id` | link → services | |
| `practitioner_id` | link → users | |
| `pattern` | string | `weekly` / `fortnightly` / `monthly` |
| `start_date` | date | |
| `end_date` | date | The last date of the series, at most 12 months ahead |
| `status` | string | `active` / `ended` / `cancelled` |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md).
- **Built from:** [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md).
- **Topics:** database; bookings.
