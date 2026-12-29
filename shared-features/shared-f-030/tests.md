---
title: "shared-f-030-tests"
updated: "2026-12-28"
doc-id: "mb-b1e57629"
type: test
tags: ["website pages", "testing"]
aliases: ["mb-b1e57629"]
---
# shared-f-030 — Acceptance tests

Shared by every product that uses f-030. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-030-AT-01 | Blog switched off | Open `/blog` and the feed | Both answer "not found"; no Blog menu entry | 1 | LG |
| f-030-AT-02 | A Manager | Draft a post with `blog_draft`, add a featured image from the library, publish | The post is live at `/blog/{slug}` | 2, 3 | LG |
| f-030-AT-03 | An Admin | Call `save_post` | Refused | 2 | SC |
| f-030-AT-04 | A published post | Change its slug | Refused as `slug_locked` | 3 | BR |
| f-030-AT-05 | A post scheduled for 10:00 | Run the task at 10:14 | The post is published | 4 | LG |
| f-030-AT-06 | An archived post | Open its address; read the sitemap and feed | "Not found"; not listed | 4 | BR |
| f-030-AT-07 | 25 published posts, list view `list` | Open `/blog` and a category page | 12 per page in list view; the category page lists its posts only | 5 | LG |
| f-030-AT-08 | — | Read `/blog/feed.xml` | Valid RSS 2.0 with the 20 newest published posts | 5 | LG |
| f-030-AT-09 | Comments on | Post a comment as a visitor | The form shows the email notice and the Privacy Policy link beside its submit button; the comment is pending and not shown; the dashboard card counts it | 6 | LG |
| f-030-AT-10 | A pending comment containing `<b>hi</b>` | Approve it | It shows as plain text with name and date; no email address | 6 | SC |
| f-030-AT-11 | — | Post 6 comments in an hour from one address; post one with the hidden field filled | The sixth is `rate_limited`; the trapped one is not stored | 6 | SC |
| f-030-AT-12 | A commenter asks for erasure (f-009) | Run the erasure | The comment shows as "Anonymous"; name and email are gone | 6 | DM |
| f-030-AT-13 | A post just published | Open Share | Four captions in the business language, editable; Regenerate replaces them | 7 | LG |
| f-030-AT-14 | AI unavailable | Publish and open Share | Each caption is the title and excerpt | 7 | BR |
| f-030-AT-15 | On a phone | Tap Facebook, then Instagram | The caption is copied and Facebook's share window opens; Instagram opens the share menu with the image | 7 | LG |
| f-030-AT-16 | — | Search the database and settings for a social media token | None exists | 7 | SC |
| f-030-AT-17 | A post page | Use the reader Copy link | The copied link is the post address with `utm_source=link`, `utm_medium=social`, `utm_campaign=blog` | 8, 9 | LG |
| f-030-AT-18 | A shared LinkedIn link | Open it, then fill in a capture form | The post's LinkedIn visits rise by one; the lead's source holds `linkedin`, `social`, `blog` | 9 | IN |
| f-030-AT-19 | A post shared to Facebook | Fetch the link as Facebook's crawler does | The first response carries the title, description and `og:image` from `/_/api/blog-image/{slug}` | 10 | LG |
| f-030-AT-20 | — | Request `/_/api/blog-image/{slug}` of a draft | 404 | 10 | SC |
| f-030-AT-21 | Content saved with a `<script>` and an `onclick` attribute | Open the post | Neither survives | 2 | SC |
| f-030-AT-22 | A post with a YouTube video, first visit | Open it | The placeholder shows until consent | 10 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md); [[[default:shared-features/shared-f-030/specification]]](C:/dev/project-library-global/shared-features/shared-f-030/specification.md).
- **Topics:** website pages; testing.
