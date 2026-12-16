---
title: "shared-f-016-schema"
updated: "2026-12-16"
doc-id: "mb-19da9e40"
---
# shared-f-016 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `contacts`
One record per person (f-016).

| Column | Type | Notes |
|---|---|---|
| `contact_id` | string | `C-{number}` |
| `first_name` | string | |
| `last_name` | string | |
| `email` | string | Matching key for automatic creation; may be empty for walk-ins |
| `phone` | string | |
| `company_id` | link → companies | Optional (f-017) |
| `address` | simpleObject | Shown on invoices; keys `address_line_1`, `address_line_2`, `city`, `region`, `postal_code`, `country` |
| `status` | string | `lead` / `customer` / `inactive` |
| `lifecycle_stage` | string | `new` / `active` / `at_risk` / `lost`; recalculated nightly |
| `source` | string | `booking` / `order` / `enquiry` / `landing_page` / `social` / `email` / `import` / `manual` |
| `tags` | simpleObject | List of tags |
| `total_spent` | number | In the system currency, from `payments.system_amount`; updated with each payment |
| `total_transactions` | number | |
| `average_order_value` | number | |
| `last_contact_date` | datetime | |
| `email_opt_out` | bool | Unsubscribed from marketing email |
| `internal_notes` | string | |
| `pay_on_invoice_allowed` | bool | The client lets this customer pay on invoice, with invoice terms (f-032) |
| `payment_terms_days` | number | This customer's invoice terms; empty = `business_profile.default_payment_terms_days` |
| `preferences` | simpleObject | |
| `date_added` | datetime | |
| `company` | string | |
| `language` | string | Language of the customer's messages |
| `consent` | simpleObject | Consent given at import or capture, with date and source |
| `do_not_contact` | bool | Hard Rule 4 |
| `do_not_contact_at` | datetime | |
| `email_undeliverable` | bool | Set by SES bounces and complaints |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `contact_counter`
One row: the next contact number.

| Column | Type | Notes |
|---|---|---|
| `value` | number | Read and incremented inside a transaction |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `contact_events`
The contact timeline.

| Column | Type | Notes |
|---|---|---|
| `event_id` | string | Unique id |
| `contact_id` | link → contacts | |
| `event_type` | string | `booking` / `order` / `payment` / `email` / `enquiry` / `note` / `review` / `no_show` / `quote` / `deal` |
| `event_date` | datetime | |
| `event_data` | simpleObject | |
| `related_id` | string | Id of the related row |
| `user_visible` | bool | Shown on the timeline |
| `created_at` | datetime | When the row was created |

## `segments`
Contact segments (f-016).

| Column | Type | Notes |
|---|---|---|
| `segment_id` | string | Unique id |
| `segment_name` | string | |
| `segment_type` | string | `prebuilt` / `custom` |
| `filter_criteria` | simpleObject | Rules and `all` / `any` |
| `contact_count` | number | Recalculated nightly |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## `leads`
Captured leads and the enquiry pipeline (f-016, f-020).

**Lead stages:** `stage` is the enquiry pipeline of every application; Mybizz-FDA moves it automatically, the other applications by team members.

| Column | Type | Notes |
|---|---|---|
| `lead_id` | string | Unique id |
| `email` | string | |
| `name` | string | |
| `phone` | string | |
| `source` | string | |
| `landing_page_id` | link → landing_pages | |
| `capture_id` | link → lead_captures | |
| `converted_to_contact_id` | link → contacts | Set in the same call that creates the lead |
| `status` | string | `new` / `converted` / `archived` |
| `captured_at` | datetime | |
| `stage` | string | `new_enquiry` / `responded` / `meeting_booked` / `proposal_quote` / `won` / `lost_not_fit` / `stalled` |
| `service_id` | link → services | Service of interest |
| `urgency` | string | `normal` / `high` |
| `summary` | string | One sentence |
| `assigned_to_id` | link → users | |
| `next_action` | string | |
| `next_action_at` | datetime | |
| `followup_count` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
