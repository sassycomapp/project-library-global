---
title: "shared-f-028-specification"
updated: "2026-12-28"
doc-id: "mb-3545481a"
type: feature
tags: ["marketing", "website pages", "reports"]
aliases: ["mb-3545481a"]
---
# shared-f-028 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Templates

| Template | `template_type` | Sections (f-027 common sections) | Call to action |
|---|---|---|---|
| Lead Capture | `lead_capture` | hero, features, the capture form, testimonials | The form (`capture_id`, an active f-020.2 form) |
| Event Registration | `event_registration` | hero, the session's date, time, place and places left, text, testimonials | Book, into f-031's booking of `group_session_id`; offered only where the product has f-031.3 |
| Video Sales Letter | `vsl` | video, text, call to action | The capture form or a route (`cta_route`) |

1. A section with no content is hidden (f-027 specification 1.2 step 4). A full or past group session shows "This session is full" or "This session has taken place" and no Book button.
2. `cta_route` takes only a route registered with f-027 `register_public_page`, so a call to action never leads outside the client's site.

### 1.2 The editor and the page

1. Content & Website → Landing Pages lists the pages with status, address and the last 30 days' views, leads and conversion rate. LandingPageEditorForm sets the template, title, slug (generated from the title, unique), SEO title and description, the capture form, session or route of the call to action, and the campaign links (rule 6).
2. The content is edited on the page itself: each template hosts f-027's EditModeComponent with `landing_pages.config`, and `save_page_edits` saves it (f-027 specification 1.3). f-028 registers its templates as host pages of the `website_text` assist (f-022 `register_assist`).
3. `publish_landing_page` checks that the call to action is valid (an active capture form, an open group session or a registered route), sets `status` `published`, `published_at` and, the first time, `first_published_at`; from then on `slug` cannot change. `unpublish_landing_page` sets `draft`. `duplicate_landing_page` copies a page as a draft with a new slug. `delete_landing_page` removes the page and keeps its figures' rows for the period already counted.
4. f-028 registers `/landing/:slug` with f-027 `register_public_page(route, "f-028", title_fn, in_menu=False)`; a published page is in the sitemap.
5. The page uses the blank layout: no header or menu, and the slim footer line of rule 2.

6. f-028 registers `register_image_place("f-028", "landing_pages", "config")` (f-029).

### 1.3 Sources and campaign links

1. The page passes its address's `utm_*` values and the referring page to the capture form, and to the route of the call to action as query values, so f-020 records them with the lead and f-031 or the product's join or order flow keeps them (f-020 rule 2).
2. A lead from the page has `source` `landing_page` and `landing_page_id` set (f-016).
3. The campaign link builder writes `https://{domain}/landing/{slug}?utm_source=…&utm_medium=…&utm_campaign=…`; the client chooses the three values; Share opens the platform share windows as f-030's Share panel does.

### 1.4 Figures

1. Views are f-027's `page_views` of the route `/landing/{slug}` (f-027 specification 1.6 step 3); the page row is never written by a view.
2. f-028 registers `register_summary("f-028", summarise_landing_pages, "landing_page_metrics")` with f-005. For each landing page and day it writes the views, the leads with that `landing_page_id` created that day, the customers won that day (those leads' contacts becoming `customer`, f-016), and the revenue within 90 days of the lead: the payments recorded that day (f-032) from contacts whose lead came from the page, where the payment falls within 90 days of that lead's creation. A payment after the window is not credited to the page.
3. Conversion rate is leads divided by views for the period, computed when read.
4. The `marketing_return` view of f-005 reads `landing_page_metrics` for its landing page rows.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_landing_pages` | Owner, Manager | Period | Pages with figures | — |
| `save_landing_page` | Owner, Manager | Page fields | Page | `invalid`, `slug_taken`, `slug_locked` |
| `publish_landing_page`, `unpublish_landing_page`, `duplicate_landing_page`, `delete_landing_page` | Owner, Manager | Page | Page | `invalid_cta`, `not_found` |
| `get_landing_page_figures` | Owner, Manager | Page, period | Daily figures | — |
| `get_public_landing_page` | Anyone | Slug | Content and meta | `not_found`, `unavailable` |

Server-only: `summarise_landing_pages` (f-005 summary task).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `landing_pages` | Editor, public route | Editor, edit mode |
| `landing_page_metrics` | Editor figures, f-005 `marketing_return` | f-005 summary task |
| `page_views` (f-027) | Summary | f-027 |
| `leads`, `contacts` (f-016) | Summary | f-020 |
| Payments (f-032) | Summary | f-032 |

## 4. Integrations

None of its own; outside media follow f-027 and f-029.

## 5. Security

- Every editing function checks the Owner or Manager role on the server (decision 19).
- `cta_route` accepts only registered routes; campaign link values are URL-encoded and shown as text.
- The public function returns published pages only, and never sample rows outside demo mode.

## 6. Text and languages

Landing pages show in the business language (f-006). The templates' fixed texts ("This session is full", "This session has taken place", button labels) exist in the five languages.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/client/navigation/routing/parameters]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/parameters.md) (landing page addresses and campaign values); [[[default:anvil-docs/client/forms/layouts/_index]]](C:/dev/project-library-global/anvil-docs/client/forms/layouts/_index.md) (the blank layout without menu); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (edit mode, routes and page views); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (capture forms and sources); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (session booking); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (summaries and marketing return); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (leads and contacts); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (revenue from payments); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md) (image places); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) (share windows); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md); [[[default:shared-features/shared-f-028/shared-f-028-schema]]](C:/dev/project-library-global/shared-features/shared-f-028/shared-f-028-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-028/tests]]](C:/dev/project-library-global/shared-features/shared-f-028/tests.md).
- **Topics:** marketing; website pages; reports.
