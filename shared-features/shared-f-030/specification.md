---
title: "shared-f-030-specification"
updated: "2026-12-28"
doc-id: "mb-aaab2e4a"
type: feature
tags: ["website pages", "marketing", "messages"]
aliases: ["mb-aaab2e4a"]
---
# shared-f-030 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Writing and publishing

1. Content & Website → Blog lists posts by status with their views for the last 30 days. BlogEditorForm writes a new post: a rich text editor (headings, lists, links, quotes, images from f-029), the excerpt, featured image, video or audio address, category, tags, layout, pullquote, search-engine title, description and keywords, and the slug (from the title, unique). The `blog_draft` assist (f-022) drafts or rewrites the post from a topic and notes.
2. `save_post` stores the content as sanitised HTML: only the editor's elements and attributes are kept, links get `rel="noopener"`, and no script, style or frame survives.
3. `publish_post` sets `published`, `published_at` and, the first time, `first_published_at`; from then on the slug cannot change. `schedule_post(post, at)` sets `scheduled`; the task `publish_scheduled_posts` runs every 15 minutes and publishes each post whose `scheduled_at` has passed. `archive_post` sets `archived`.
4. On first publishing, the `social_captions` assist writes the captions (1.4); the Share button then shows on the post in the editor and the list.
5. A published post is corrected on its own page in edit mode (f-027 specification 1.3), with `blog_posts.content` as the record. Each layout template hosts EditModeComponent.
6. f-030 registers the `blog_draft` and `social_captions` assists (f-022 `register_assist`), the `blog_post_count` insight (f-023 `register_insight`), the screen `blog_editor` (f-023 `register_voice_screen`), its routes with f-027 `register_public_page` (`/blog`, `/blog/:slug`, `/blog/category/:slug`, `/blog/tag/:tag`, `/blog/feed.xml`), and its image places (`blog_posts.featured_image`, `blog_posts.content`) with f-029 `register_image_place`.

### 1.2 The public blog

1. `/blog` lists published posts, newest first, 12 to a page, in `blog_list_view` (`tiled` or `list`), with each post's featured image, title, excerpt, category and date. Category and tag pages list the same way.
2. `/blog/:slug` shows the post, after f-027's access guard (f-027 specification 1.1 step 4), in its layout, with the author's name, the date, the video or audio through f-029's components, the reader share buttons (1.5) and, when comments are on, the approved comments and the comment form.
3. `/blog/feed.xml` is an RSS 2.0 feed of the 20 newest published posts, leaving out sample rows outside demo mode and posts the access guard restricts; `/blog` lists a restricted post with its title, excerpt and a lock mark.
4. Every post route sets its tags on the server through `Route.meta` (f-027 specification 1.5): `title` and `description` (the search-engine fields, else the title and excerpt), `og:title`, `og:description`, `og:image`, `og:url` on the client's domain, `og:type` `article`, `twitter:card` `summary_large_image`.
5. The server endpoint `/_/api/blog-image/{slug}` serves a published post's featured image, or the business logo when it has none, so `og:image` has a permanent address; any other request answers 404.
6. Views are f-027's `page_views` of the post's route (f-027 specification 1.6 step 3).

### 1.3 Comments

1. `post_comment(post, name, email, text)` checks that comments are on and the post is published, rejects a filled hidden field (a bot trap), counts against `check_rate("comment:"+IP hash, 5, 1 hour)` (f-009), limits the text to 2,000 characters, and stores the comment as `pending`. The form follows f-026 rule 11 (the published Privacy Policy linked beside its submit button, and its showing recorded), and beside the email field it states that the address is used only to moderate the comment and to handle the commenter's data requests, and is never shown or emailed.
2. f-030 registers a dashboard card "Comments awaiting approval" for the Owner and Managers (f-005 `register_card`).
3. Blog → Comments approves, marks as spam or deletes; a comment is shown only when `approved`, always as plain text, with the name and date only.
4. f-030 registers `blog_comments` with f-009 `register_personal_data`: found by `commenter_email`; erase mode removes the name and email and keeps the text as "Anonymous"; comments marked spam or deleted are removed after 30 days.

### 1.4 Sharing by the client

1. The Share panel shows the post's preview (featured image, title, excerpt) and one editable caption per platform from `share_captions`, with Regenerate. An edited caption is saved on the post.

| Platform | Caption | What opens |
|---|---|---|
| Facebook | 2 to 3 sentences, friendly, with a call to read the post | `https://www.facebook.com/sharer/sharer.php?u={link}` |
| LinkedIn | 3 to 5 sentences, professional, one key point and a call to read | `https://www.linkedin.com/sharing/share-offsite/?url={link}` |
| WhatsApp | 1 to 2 sentences, personal | `https://wa.me/?text={caption and link}` |
| Instagram | 2 to 4 sentences with 3 to 5 hashtags, ending "Link in bio" and the post's address | The device share menu (`navigator.share`) with the featured image and the caption |

2. Each tap copies the caption (`navigator.clipboard.writeText` through `anvil.js`), opens the address in a new tab, and confirms "Caption copied — paste it into your post." On a computer, or where the browser cannot share the image (`navigator.canShare`), Instagram downloads the featured image, copies the caption and says "Open Instagram on your phone and post this image with the caption."
3. `{link}` is the post's address with `utm_source={platform}&utm_medium=social&utm_campaign=blog`.
4. When the AI helper is unavailable, each caption is the post's title and excerpt, so sharing still works.

### 1.5 Readers sharing and the share figures

1. ReaderShareComponent shows Facebook, LinkedIn, WhatsApp and Copy link on every post page, with the same addresses and `utm_*` values and no caption; Copy link uses `utm_source=link`.
2. A view of a post whose address carries `utm_medium=social` also adds one to the `post_share_visits` row of the post, the platform and the day (`other` for `link` or any other value).
3. A lead from such a visit carries the `utm_*` values (f-020 rule 2) and the source `social` (f-016).
4. The post's figures in the editor: views, visits per platform, and leads per platform.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_posts`, `get_post` | Owner, Manager | Status, post | Posts | — |
| `save_post` | Owner, Manager | Post fields | Post | `invalid`, `slug_taken`, `slug_locked` |
| `publish_post`, `schedule_post`, `archive_post` | Owner, Manager | Post, time | Post | `invalid` |
| `save_captions`, `regenerate_captions` | Owner, Manager | Post, captions | Captions | — |
| `list_comments`, `set_comment_status` | Owner, Manager | Status, comment | Comments | — |
| `save_category`, `delete_category` | Owner, Manager | Category | Category | `in_use` |
| `get_public_posts`, `get_public_post` | Anyone | Page, category, tag, slug | Posts | `not_found`, `unavailable` |
| `post_comment` | Anyone | Post, name, email, text | — | `comments_off`, `invalid`, `rate_limited` |

Server-only: `publish_scheduled_posts` (every 15 minutes); the endpoints `/_/api/blog-image/{slug}` and `/blog/feed.xml`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `blog_posts`, `blog_categories` | Editor, public routes, feed | Editor, edit mode, the scheduled task |
| `blog_comments` | Post page, Comments screen | `post_comment`, moderation |
| `post_share_visits` | The post's figures | Post views with `utm_medium=social` |
| `page_views` (f-027) | The post's figures | f-027 |
| `business_profile` (f-004): `blog_list_view`, `enable_comments`, `business_logo`; `config` `blog_enabled` | Public blog | f-004 |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Facebook, LinkedIn, WhatsApp share addresses; the device share menu | Opened in the client's or reader's browser; no account, key or token | The caption stays copied; the link can be pasted by hand |

## 5. Security

- Editing and moderation check the Owner or Manager role on the server.
- Post content is sanitised on save; comments are plain text with a bot trap and a rate limit.
- No social media credential exists anywhere in the system.
- The image endpoint serves published posts' images only.

## 6. Text and languages

Posts, captions and comments are in the business language (decision 26). The blog's fixed texts, the Share panel and the comment form exist in the five languages. The Share panel's tooltip opens a help video showing one share to each platform.

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (components of the public pages); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (publishing scheduled posts); [[[default:anvil-docs/client/navigation/routing/router]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/router.md) (post routes and their meta tags); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the blog image endpoint); [[[default:anvil-docs/client/customisation/javascript/accessing-javascript]]](C:/dev/project-library-global/anvil-docs/client/customisation/javascript/accessing-javascript.md) (clipboard and device share menu); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md).
- **Built from:** [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md); [[[default:shared-features/shared-f-030/shared-f-030-schema]]](C:/dev/project-library-global/shared-features/shared-f-030/shared-f-030-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-030/tests]]](C:/dev/project-library-global/shared-features/shared-f-030/tests.md).
- **Topics:** website pages; marketing; messages.
