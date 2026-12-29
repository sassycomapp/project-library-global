---
title: "shared-f-030-scope"
updated: "2026-12-28"
doc-id: "mb-c3daf7a2"
type: feature
tags: ["website pages", "marketing"]
aliases: ["mb-c3daf7a2"]
---
# shared-f-030 — Scope

## Purpose

Gives the client a blog on its own website that search engines find and people share: posts written with AI help, published now or on a schedule, read in three layouts, commented on with moderation, and shared to social media in one tap from the client's own accounts.

## Rules

1. The blog is on when the business switches it on (`blog_enabled`, f-004); switched off, its pages, feed and menu entries are gone.
2. The Owner and Managers write, publish, schedule, archive and share posts (decision 19). New posts are written in the blog editor, with the `blog_draft` assist (f-022); published posts are corrected on the page itself in edit mode (f-027).
3. A post has a title, a fixed address once first published, an excerpt, content, a featured image and other images from the media library (f-029), an optional video or audio address (f-029), a category, tags, a layout (classic, two-column with sidebar, full-width), an optional pullquote, and its search-engine title and description.
4. A post is `draft`, `scheduled`, `published` or `archived`. A scheduled post publishes itself at its time. Only published posts are public, in the sitemap and in the feed; an archived post's address answers "not found".
5. The public blog lists posts in the grid or list view the client chooses (`blog_list_view`, f-004), with category and tag pages and an RSS feed.
6. Comments are on when the client switches them on (`enable_comments`, f-004). A visitor gives a name, an email address and the comment; every comment waits for the client's approval, is shown as plain text, and the email address is never shown. The comment form follows f-026 rule 11, and beside the email field it states that the address is used only to moderate the comment and to handle the commenter's data requests, and is never shown or emailed. The client approves, marks as spam or deletes.
7. Sharing posts: a Share button on each published post opens one caption per platform for Facebook, LinkedIn, WhatsApp and Instagram, written by the `social_captions` assist (f-022) in the business language and editable. Each tap copies the caption and opens the platform's own share window or the device's share menu. Mybizz holds no social media account, password or token.
8. Readers share posts from the post page to Facebook, LinkedIn, WhatsApp, or by copying the link.
9. Every shared link carries `utm_source` (the platform), `utm_medium` `social` and `utm_campaign` `blog`, so visits per platform and every lead from them are counted against the post (f-020 rule 2).
10. A post follows every public-page rule of f-027: business language, search-engine and sharing tags, sample rows only in demo mode, "temporarily unavailable" while closed, consent before outside media, no counting cookie, WCAG 2.2 AA.

## Limits

- No posting to social media by the system itself, no social accounts connected, no comment replies by email, no multi-author approval workflow, no paid or members-only posts (a product adaptation may add them, as `mb-2-subs` f-052 does).

## Depends on

- f-004 switches and settings; f-005 cards; f-009 personal data and rate limits; f-013 closed state; f-015 sample rows; f-016 contacts; f-020 sources; f-022 assists; f-023 voice; f-026 consent and form notices; f-027 public pages, edit mode, page views; f-029 media.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 19).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (switches and settings); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (cards); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data and rate limits); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (closed state); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (sources); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (assists); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (voice); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (consent and form notices); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (public pages, edit mode, page views); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md) (media).
- **Tested by:** [[[default:shared-features/shared-f-030/tests]]](C:/dev/project-library-global/shared-features/shared-f-030/tests.md).
- **Topics:** website pages; marketing.
