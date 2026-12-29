---
title: "shared-f-028-tests"
updated: "2026-12-28"
doc-id: "mb-ae416715"
type: test
tags: ["testing", "marketing"]
aliases: ["mb-ae416715"]
---
# shared-f-028 — Acceptance tests

Shared by every product that uses f-028. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-028-AT-01 | An active capture form | Create a Lead Capture page with it and publish | The page shows at `/landing/{slug}` with the form | 1 | LG |
| f-028-AT-02 | A group session with places | Create an Event Registration page for it and publish; open it and Book | The session's details show; Book opens the booking of that session | 1 | LG |
| f-028-AT-03 | mb-4-ecom | Open the template choice | Event Registration is not offered | 1 | BR |
| f-028-AT-04 | A published Event Registration page; the session becomes full | Open the page | "This session is full"; no Book button | 1 | BR |
| f-028-AT-05 | Privacy Policy published | Open a landing page | No site menu; the slim footer line shows the policy link and Cookie settings | 2 | LG |
| f-028-AT-06 | A Manager signed in | Edit the headline with the AI helper and Save | The new headline is live | 3 | LG |
| f-028-AT-07 | An Admin signed in | Call `save_landing_page` | Refused | 3 | SC |
| f-028-AT-08 | A published page | Change its slug | Refused as `slug_locked` | 4 | BR |
| f-028-AT-09 | A page unpublished | Open its address | "Not found" | 4 | BR |
| f-028-AT-10 | — | Save a page with a slug already used | Refused as `slug_taken` | 4 | BR |
| f-028-AT-11 | A VSL page whose call to action is a service's booking route | Arrive with `utm_campaign=spring` and book | The booking's lead or contact source holds `spring` | 5 | LG |
| f-028-AT-12 | — | Set `cta_route` to an outside address | Refused as `invalid_cta` | 5 | SC |
| f-028-AT-13 | A Lead Capture page whose form is inactive | Publish | Refused as `invalid_cta` | 5 | BR |
| f-028-AT-14 | — | Build a campaign link with three values and copy it | The link is the page address with the three `utm_*` values | 6 | LG |
| f-028-AT-15 | 10 views and 2 leads today, 1 lead became a customer and paid 100 | Run the summary; open the page's figures | 10 views, 2 leads, 20% conversion, 1 customer won, revenue within 90 days of the lead 100 | 7 | LG |
| f-028-AT-16 | A lead from the page created 100 days ago; its contact pays 50 today | Run the summary | Today's revenue for the page is 0 | 7 | BR |
| f-028-AT-17 | Figures written for the page | Open f-005's marketing return | The landing page row shows the same figures | 7 | IN |
| f-028-AT-18 | Visitors loading a page continuously | A Manager saves an edit | The save succeeds; the page row is not written by views | 7 | BR |
| f-028-AT-19 | `account_state.public` `closed` | Open a landing page | "Temporarily unavailable" with status 503 | 8 | BR |
| f-028-AT-20 | A sample landing page, outside demo mode | Open its address and the sitemap | Not shown, not listed | 8 | BR |
| f-028-AT-21 | A published page | Fetch the page's HTML | Title, description and Open Graph tags are set; the page is in the sitemap | 8 | LG |
| f-028-AT-22 | A heading saved as `<script>alert(1)</script>` | Open the page | It shows as text | 3 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md); [[[default:shared-features/shared-f-028/specification]]](C:/dev/project-library-global/shared-features/shared-f-028/specification.md).
- **Topics:** testing; marketing.
