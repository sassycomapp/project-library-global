---
title: "shared-f-016-schema"
updated: "2026-12-28"
doc-id: "mb-19da9e40"
type: feature
tags: ["database", "contacts"]
aliases: ["mb-19da9e40"]
---
# shared-f-016 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `contacts`
One record per person (rule 1).

| Column | Type | Notes |
|---|---|---|
| `contact_id` | string | `C-{number}` |
| `first_name` | string | |
| `last_name` | string | |
| `email` | string | Trimmed, lowercase; the first matching key (rule 2); may be empty for walk-ins |
| `phone` | string | E.164; the second matching key (rule 2) |
| `company_id` | link → companies | Optional (f-017) |
| `address` | simpleObject | Shown on invoices; keys `address_line_1`, `address_line_2`, `city`, `region`, `postal_code`, `country` |
| `status` | string | `lead` / `customer` / `inactive` (rule 3) |
| `lifecycle_stage` | string | `new` / `active` / `at_risk` / `lost`, for customers only; recalculated nightly (rule 3) |
| `source` | string | `booking` / `order` / `enquiry` / `landing_page` / `social` / `email` / `whatsapp` / `sms` / `webchat` / `membership` / `cart` / `import` / `manual` |
| `tags` | simpleObject | List of tags |
| `total_spent` | number | In the system currency, from `payments.system_amount`; updated with each payment |
| `total_transactions` | number | |
| `average_order_value` | number | |
| `last_contact_date` | datetime | The latest message to or from the contact |
| `email_opt_out` | bool | Unsubscribed from marketing email |
| `internal_notes` | string | One standing note shown at the top of the contact; dated notes are timeline events |
| `pay_on_invoice_allowed` | bool | The client lets this customer pay on invoice, with invoice terms (f-032) |
| `payment_terms_days` | number | This customer's invoice terms; empty = `business_profile.default_payment_terms_days` |
| `preferences` | simpleObject | |
| `company` | string | Company name as given, in a product without f-017 companies |
| `referred_by_id` | link → contacts | Optional; the contact who referred this person (f-023.15); shown on the contact form |
| `language` | string | Language of the customer's messages |
| `consent` | simpleObject | `{"marketing": bool, "given_at": ..., "source": ..., "pending_since": ..., "confirmed_at": ...}`; `marketing` is true only once consent is confirmed (rule 4) |
| `do_not_contact` | bool | Stops every automated and marketing message (rule 4) |
| `do_not_contact_at` | datetime | |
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
| `event_type` | string | `contact_created` / `update_suggested` / `booking` / `no_show` / `order` / `payment` / `refund` / `membership` / `quote` / `review` / `note` / `stage_move` / `consent` / `contacts_merged` / `checkin` / `work_order` / `package` / `email_bounced` / `email_complained` |
| `event_date` | datetime | |
| `event_data` | simpleObject | |
| `related_id` | string | Id of the related row |
| `user_visible` | bool | Shown on the timeline |
| `actor` | string | `user` / `ai` / `system` |
| `author_id` | link → users | The user, when `actor` is `user` |
| `created_at` | datetime | When the row was created |

## `segments`
Contact segments (rule 13).

| Column | Type | Notes |
|---|---|---|
| `segment_id` | string | Unique id |
| `segment_name` | string | |
| `segment_type` | string | `prebuilt` (cannot be edited or deleted) / `custom` |
| `filter_criteria` | simpleObject | Rules and `all` / `any` |
| `contact_count` | number | Recalculated nightly |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

## `leads`
One enquiry of one contact (rule 11).

| Column | Type | Notes |
|---|---|---|
| `lead_id` | string | Unique id |
| `email` | string | As the enquiry gave it |
| `name` | string | As the enquiry gave it |
| `phone` | string | As the enquiry gave it |
| `source` | string | |
| `landing_page_id` | link → landing_pages | |
| `capture_id` | link → lead_captures | |
| `source_detail` | simpleObject | `utm_source`, `utm_medium`, `utm_campaign`, referrer and page of a form submission (f-020 rule 2) |
| `converted_to_contact_id` | link → contacts | Set in the same call that creates the lead |
| `status` | string | `open` / `archived`; an archived lead leaves the pipeline view |
| `captured_at` | datetime | |
| `stage` | string | `new_enquiry` / `responded` / `meeting_booked` / `proposal_quote` / `won` / `lost_not_fit` / `stalled` |
| `service_key` | string | Service of interest: the service's `service_id` value (f-031), held as text with no link |
| `urgency` | string | `normal` / `urgent` |
| `summary` | string | One sentence |
| `assigned_to_id` | link → users | |
| `next_action` | string | |
| `next_action_at` | datetime | The team's next action |
| `followup_due_at` | datetime | When the next follow-up is due (f-021.1); empty when none |
| `followup_count` | number | |
| `value` | number | Expected sale value in the system currency (f-017) |
| `expected_close_date` | date | (f-017) |
| `company_id` | link → companies | Optional (f-017) |
| `lost_reason` | string | For `lost_not_fit` (f-017 rule 3) |
| `closed_at` | datetime | When the lead reached `won` or `lost_not_fit` |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table); [[[default:adr-global/adr-single-contacts-table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md) (one contacts table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-017/shared-f-017-schema]]](C:/dev/project-library-global/shared-features/shared-f-017/shared-f-017-schema.md) (the companies table); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md).
- **Built from:** [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md).
- **Topics:** database; contacts.
