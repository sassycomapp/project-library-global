---
title: "shared-f-027-tests"
updated: "2026-12-28"
doc-id: "mb-9b777312"
type: test
tags: ["testing", "website pages"]
aliases: ["mb-9b777312"]
---
# shared-f-027 — Acceptance tests

Shared by every product that uses f-027. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-027-AT-01 | A live instance, business language Spanish | Open the site on a phone and a PC | The site is on the client's domain, in Spanish, in the client's palette, and fits both screens | 1 | LG |
| f-027-AT-02 | — | Open Home, About, Contact | Each shows; Contact holds the enquiry form | 2 | LG |
| f-027-AT-03 | — | Add a page "Our team", publish it and put it second in the menu | It shows at `/p/our-team`, second in the menu | 2 | LG |
| f-027-AT-04 | — | Delete the About page | Refused as `protected_page` | 2 | BR |
| f-027-AT-05 | Home with an empty video section | Open Home | The video section is not shown | 3 | LG |
| f-027-AT-06 | Homepage layout A with edited hero text | Change to layout B | The hero text is kept | 3 | BR |
| f-027-AT-07 | A Manager signed in | Edit a heading, ask the AI helper to rewrite a paragraph, Save | Both are live at once; one audit row | 4 | LG |
| f-027-AT-08 | A Manager in edit mode | Change a text and Cancel | Nothing changes | 4 | LG |
| f-027-AT-09 | An Admin signed in | Open a public page; call `save_page_edits` | No Edit button; the call is refused | 4 | SC |
| f-027-AT-10 | Two Managers editing the same page | The second saves after the first | The second is refused as `changed_elsewhere` | 4 | BR |
| f-027-AT-11 | Privacy Policy published; referral badge on | Open any page | The footer holds contact details, the policy link, Cookie settings and the badge | 5 | LG |
| f-027-AT-12 | Referral pop-up on | Open Home twice | The pop-up shows each time; nothing is stored in the browser | 5 | SC |
| f-027-AT-13 | — | Fetch a page's HTML | Title, description, Open Graph tags and canonical address are set | 6 | LG |
| f-027-AT-14 | A draft page and a published page | Fetch `/sitemap.xml` and `/robots.txt` | Only the published page is listed; the admin area, portal and token pages are disallowed | 6 | SC |
| f-027-AT-15 | Sample data present, outside demo mode | Open every public page and the sitemap | No sample record shows | 7 | BR |
| f-027-AT-16 | `account_state.public` `closed` | Open any public page | "Temporarily unavailable" with status 503 and `Retry-After: 86400` | 8 | BR |
| f-027-AT-17 | A first visit, map set | Open Contact and inspect cookies | The map placeholder shows; no cookie is set by f-027 | 9 | SC |
| f-027-AT-18 | A page holding a capture form | Open it | The page's `page_views` row for today and the form's views rise by one; no cookie is set | 9 | LG |
| f-027-AT-19 | Visitors loading a page continuously | A Manager saves an edit to that page; a crawler loads it | The save succeeds without `changed_elsewhere`; the crawler's view is not counted | 9 | BR |
| f-027-AT-20 | — | Run an accessibility check on Home and Contact | WCAG 2.2 AA passes | 10 | LG |
| f-027-AT-21 | A heading saved as `<script>alert(1)</script>` | Open the page | It shows as text | 4 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md); [[[default:shared-features/shared-f-027/specification]]](C:/dev/project-library-global/shared-features/shared-f-027/specification.md).
- **Topics:** testing; website pages.
