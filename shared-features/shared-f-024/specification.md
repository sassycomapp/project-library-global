---
title: "shared-f-024-specification"
updated: "2026-12-28"
doc-id: "mb-c8be1d56"
type: feature
tags: ["website pages", "messages", "security"]
aliases: ["mb-c8be1d56"]
---
# shared-f-024 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Asking for a review (f-024.1)

1. At start-up each product feature calls `register_review_trigger(event, wait_days, related_type)`: mb-3-cs `booking_completed`, 0 days, `booking`, and `work_delivered`, 3 days, `work_order`; mb-2-subs `booking_completed` (a class), 0 days, `booking`, and `membership_joined`, 30 days, `membership`; mb-4-ecom `order_delivered`, 3 days, `order` (its adaptation).
2. f-021's `fire_event` calls f-024's `on_event(name, contact, occurrence_id, fields)`. For a registered trigger, with `config.review_requests_on` true (f-004, default true), a contact that is not a sample row (f-015) and no review requested of the contact in the last 30 days, it adds one `reviews` row with status `requested`, `trigger_reference` `{event}:{occurrence_id}` (unique, so a repeated event adds nothing), `related_type`, `related_id`, `subject` (the service, class or product name), `team_member_id` where the event has one, and `request_due_at` the event time plus the wait.
3. `send_review_requests`, hourly, sends each due request through f-018 `send_email` with `kind` `transactional` and the contact's language; f-018's stop checks apply. A stopped send sets status `not_sent`. A sent request sets `requested_at` and `token_expires_at` (60 days later).

### 1.2 The review form (f-024.1)

1. `/review/{token}` shows the business's name, the subject and the form: rating 1 to 5 and an optional comment of up to 2,000 characters, and the notice that the rating and comment may be published with the reviewer's first name and the initial of the surname, and that the review can be deleted at any time in the customer portal; the portal's form shows the same notice. The token is 32 random bytes, stored only as its SHA-256 hash.
2. `submit_review(token, rating, comment)` checks `check_rate("review:" + client IP hash, 10, 1 hour)` (f-009), that the token is valid, unexpired and unused, then sets `rating`, `comment`, `language`, `submitted_at` and status `awaiting_approval`, and clears the token. It calls f-016 `add_contact_event(contact, "review", review, {rating}, "system")` and f-021 `fire_event("review_received", contact, review_id, {rating})`.
3. A Customer signed in to the portal sees requested reviews under My Reviews and submits them there without the token (f-025); `submit_review` by `review_id` checks that the review belongs to the signed-in Customer's contact and otherwise refuses with `not_found`, as `delete_my_review` does.
4. f-005 `register_alert("reviews_awaiting", …)` shows the number of reviews awaiting approval to the Owner and Managers.
5. `register_review_form(related_type, form_fn, submit_fn)` lets a product feature replace the form for its `related_type` (Mybizz-Ecom: one rating per product of an order, its adaptation): the token page and My Reviews show `form_fn(review)`, and `submit_review` passes the answers to `submit_fn(review, answers)` after its own checks of step 2, which writes the review rows inside the same transaction; the notice of step 1 is shown unchanged.

### 1.3 Approving and showing (f-024.1)

1. Customers & Marketing → Reviews lists reviews by status. `approve_review` sets `approved` and `approved_at`; `decline_review` sets `declined`. Either can be reversed.
2. `get_public_reviews(page)` returns approved reviews, newest first, 20 a page, with the first name and the initial of the surname, and `get_review_summary()` returns the count and average of approved reviews. Beside them the public page always shows the fixed line, in the business language: "Reviews are invited from customers after a booking or purchase, and are published at the business's discretion." Sample rows are left out outside demo mode (f-015).
3. `delete_my_review` (Customer, own review) deletes the row.

### 1.4 Testimonials and the homepage (f-024.2)

1. `save_testimonial` and `delete_testimonial` keep `testimonials`; the photo is stored in `testimonials.photo`.
2. `set_homepage_selection(items)` saves an ordered list of up to 10 approved reviews and testimonials into `show_on_homepage` and `homepage_order`; more than 10, or a review that is not approved, is refused. A review that stops being approved leaves the selection.
3. `get_homepage_testimonials()` returns the selection for f-027's testimonials section; a testimonial carries the label "Provided by the business".

### 1.5 Personal data

1. At start-up f-024 calls f-016 `register_contact_link("reviews", "contact_id")` and f-009 `register_personal_data("reviews", find_fn, "delete")`, found through the contact; on erasure the review rows of the contact are deleted.
2. A testimonial's name and photo are given by the business; the business is responsible for having the person's permission.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_review_form` | Anyone with the token | `token` | Business name, subject | `not_found`, `expired`, `used` |
| `submit_review` | Anyone with the token; Customer in the portal | `token` or `review_id`, `rating`, `comment` | — | `not_found`, `expired`, `used`, `invalid`, `rate_limited` |
| `list_reviews` | Owner, Manager | Status, page | Reviews | — |
| `approve_review`, `decline_review` | Owner, Manager | `review_id` | — | `not_found` |
| `get_public_reviews`, `get_review_summary`, `get_homepage_testimonials` | Anyone | Page | Reviews, summary | — |
| `delete_my_review` | Customer, own | `review_id` | — | `not_found` |
| `save_testimonial`, `delete_testimonial` | Owner, Manager | Fields | Row | `invalid` |
| `set_homepage_selection` | Owner, Manager | Ordered list | — | `too_many`, `not_approved` |

Server-only: `register_review_trigger` and `register_review_form` (product features at start-up), `register_portal_section("my_reviews", …)` (f-025, at start-up: My Reviews, with requested reviews as its dashboard summary; [[[default:shared-features/shared-f-025/specification]]](C:/dev/project-library-global/shared-features/shared-f-025/specification.md) 1.2), `on_event` (f-021 `fire_event`), `send_review_requests` (scheduled, hourly).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `reviews` | Reviews screen, public pages, portal | `on_event`, `send_review_requests`, `submit_review`, approval |
| `testimonials` | Homepage editor, public pages | Owner, Manager |
| `contact_events` (f-016) | — | `submit_review` |
| `config.review_requests_on` (f-004) | `on_event` | Settings |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Amazon SES, through f-018 | The request email | f-018 retries; `not_sent` on a stop check |
| Cloudflare R2 | Not used: testimonial photos are stored in `testimonials.photo` | — |

## 5. Security

- The review link is a single-use token, stored hashed, expiring after 60 days; the form is rate-limited per address.
- The public functions return only approved, non-sample reviews and the selected testimonials, with no email or full surname.
- Comments are shown as plain text, never as HTML.

## 6. Text and languages

Every screen, email and label of f-024 exists in English, French, German, Spanish and Italian; the request email is in the contact's language. A review shows as written.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (public functions, roles and rate limits); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-injection-unsafe-input]]](C:/dev/project-library-global/security-global/threat-models/sec-injection-unsafe-input.md) (review comments shown as plain text); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (emails and forms in five languages).
- **Uses:** [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (sending due review requests hourly); [[[default:anvil-docs/client/navigation/routing/_index]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/_index.md) (the review link address); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (review written in one transaction); [[[default:shared-features/shared-f-021/specification]]](C:/dev/project-library-global/shared-features/shared-f-021/specification.md) (the business events); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (the request email); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (timeline and contact link); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (My Reviews in the portal); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the reviews_awaiting alert); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits and erasure); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (the testimonials section); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md).
- **Built from:** [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md); [[[default:shared-features/shared-f-024/shared-f-024-schema]]](C:/dev/project-library-global/shared-features/shared-f-024/shared-f-024-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-024/tests]]](C:/dev/project-library-global/shared-features/shared-f-024/tests.md).
- **Topics:** website pages; messages; security.
