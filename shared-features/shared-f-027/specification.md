---
title: "shared-f-027-specification"
updated: "2026-12-28"
doc-id: "mb-0f8675ba"
type: feature
tags: ["website pages", "screens", "security"]
aliases: ["mb-0f8675ba"]
---
# shared-f-027 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Routing and pages

1. Public pages are served through Anvil Routing. Fixed routes: `/` (Home), `/about`, `/contact`, `/legal/:slug` (f-026), `/reviews` (f-024), `/p/:slug` for the client's own pages; each product feature registers its own routes (for example `/services`, `/blog`, `/shop`).
2. `pages` holds Home, About, Contact and the client's own pages. Content & Website → Pages lists them with name, SEO title, address, published state and menu position; `create_page(name)` adds a page with a hero and a text section; `set_page_published`, `save_page` (the name, menu name, SEO title and description), `set_menu_order` and `delete_page` manage them (Home, About and Contact cannot be deleted).
3. `register_public_page(route, feature, title_fn, in_menu)` is called at start-up by each feature with public pages, so the menu, the sitemap and the meta tags cover them.
4. `register_access_guard(fn)` is called at start-up by a product feature that restricts content to some customers. Every public render of a page or of a record of a registered route calls `fn(contact, record_type, record)` on the server; a refused record renders the teaser the feature returns (title, excerpt and how to gain access), never its content, and its full view carries `robots` `noindex`. With no guard registered, every published page and record is public.

### 1.2 Sections and the homepage

1. A page's content is `pages.components`: an ordered list of sections, each with its type, visibility and its editable elements keyed by element id. Section types: `hero`, `text`, `features` (up to 5 items), `showcase` (1 to 6 services or products, from the product's feature), `testimonials` (f-024 `get_homepage_testimonials`), `video`, `audio`, `gallery` (f-029), `cta`, `map`, `contact` (the f-020.1 enquiry form). A product feature adds its own section types with `register_section_type(type, feature, label_key, data_fn)`; `data_fn(section, visitor)` runs on the server and returns only public data; a registered type appears in the section picker of edit mode and can be placed on any page.
2. The Home page's layout comes from `business_profile.homepage_template` (f-004), whose values and section orders are set by the product's layouts feature; changing the layout keeps every section's content.
3. Content & Website → Pages → Homepage chooses the layout and switches optional sections on or off; content is edited on the page (1.3).
4. A section whose content is empty is not shown to visitors.

5. f-027 registers `register_image_place("f-027", "pages", "components")` (f-029).

### 1.3 Editing in place

1. For a signed-in Owner or Manager, every public page shows the Edit button (EditModeComponent). The host form registers its editable elements and the record they belong to: `pages.components` here, and `landing_pages.config` (f-028) and `blog_posts.content` (f-030) where those features host it.
2. In edit mode each registered text, image and video element is editable in place; selecting a text offers the `website_text` assist, which f-027 registers with f-022 `register_assist`; an image is chosen or uploaded through f-029's media library; a video takes an address.
3. `save_page_edits(record, changes, loaded_at)` checks the role on the server, refuses with `changed_elsewhere` when the record changed after `loaded_at`, saves every change in one transaction and writes one audit row (f-001). Cancel discards in the browser.

### 1.4 Header and footer

1. The header shows the logo (f-004), the menu of published pages in their order, and the product's call to action (for example Book, Join or Shop), in the style of `theme_config.header_style`.
2. The footer shows the business's address, phone, email and social links (f-004), the links of f-026 `get_published_policies()`, the Cookie settings link (f-026), the map when `business_profile.google_maps_embed_url` is set, and the referral badge when `referral_badge_on` is true (f-013), and the line "Report abuse: abuse@mybizz.live", which the client cannot remove (`adr-fair-use-limits`). On the Home page the referral pop-up shows once per page load when `referral_popup_on` is true, with nothing stored on the visitor's device (f-013 specification 1.7).
3. Settings → Theme (Owner, Manager) sets `header_style`: `standard`, `centered` or `minimal`, with a live preview; colours and type come only from f-010.

### 1.5 Search engines and sharing

1. Every route sets its title, description and Open Graph tags on the server through the Routing dependency's `Route.meta`, from the page's SEO title and description or the registering feature's `title_fn`.
2. `/sitemap.xml` lists every published page and every published record the features register, leaving out sample rows outside demo mode; `/robots.txt` allows the public pages, names the sitemap and disallows the admin area, the portal and token pages (`/review/`, `/quote/`, `/portal/`). In demo mode both forbid indexing.
3. Every page has one `h1`, semantic landmarks, alternative text on every image (f-029) and a canonical address on the client's domain.

### 1.6 States and counts

1. While `account_state.public` is `closed` (f-013 specification 1.8), every public route returns the "temporarily unavailable" page with status 503 and the header `Retry-After: 86400`, so search engines keep the pages indexed while the closure lasts.
2. Every public function leaves out sample rows outside demo mode (f-015).
3. A page view adds one to the `page_views` row of the route and the local date, never to the page's own row, so counting never conflicts with an edit save. Requests whose user agent is a known crawler are not counted. A view of a page holding a capture form also adds to f-020's `capture_metrics.views` (f-020 specification 1.3). No cookie or browser storage is used for counting.
4. f-027 registers its daily figure with f-005 `register_summary("f-027", fn, "daily_summary")`: the day's views of the public website.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_public_page` | Anyone | Route | Page content and meta | `not_found`, `unavailable` |
| `list_pages`, `create_page`, `set_page_published`, `set_menu_order`, `delete_page`, `save_page` | Owner, Manager | Page fields | Pages | `invalid`, `protected_page` |
| `set_homepage_layout`, `set_section_visible` | Owner, Manager | Layout, section | — | `invalid` |
| `save_page_edits` | Owner, Manager | Record, changes, `loaded_at` | — | `not_allowed`, `changed_elsewhere`, `invalid` |
| `get_theme`, `save_theme` | Owner, Manager | `header_style` | — | `invalid` |

Server-only: `register_public_page`, `register_access_guard` and `register_section_type` (features at start-up); the `/sitemap.xml` and `/robots.txt` routes.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `pages` | Public routes, Pages screen | Pages screen, edit mode |
| `theme_config` | Header | Settings → Theme |
| `business_profile` (f-004): logo, contact details, social links, `homepage_template`, `google_maps_embed_url`, `referral_badge_on`, `referral_popup_on` | Header, footer, Home | f-004, f-013 |
| `page_views` | f-005's daily summary | Each counted page view |
| `activity_log` (f-001) | — | Each save |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Google Maps embed | Optional map | The placeholder of f-026 stays; the address shows as text |

## 5. Security

- Edit mode and every page-management function check the Owner or Manager role on the server (decision 19).
- Saved text is stored as plain text or sanitised rich text and escaped on output; no client script is accepted.
- Public functions return only published content and never sample rows outside demo mode.

## 6. Text and languages

The website shows in the business language (f-006). Fixed texts (menus, buttons, the closed page, form labels) exist in the five languages; the client's own texts are written in the business language.

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (page rules and theme styles); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-injection-unsafe-input]]](C:/dev/project-library-global/security-global/threat-models/sec-injection-unsafe-input.md) (saved page text escaped); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the report-abuse footer line); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/client/navigation/routing/quickstart]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/quickstart.md) (public pages served by Anvil Routing); [[[default:anvil-docs/client/navigation/routing/router]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/router.md) (route definitions and Route.meta); [[[default:anvil-docs/client/navigation/routing/parameters]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/parameters.md) (addresses with a slug); [[[default:anvil-docs/deployment/custom-domains]]](C:/dev/project-library-global/anvil-docs/deployment/custom-domains.md) (the site on the client's domain); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (homepage layout and contact details); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the page views figure); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (closed state and referral badge); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the website_text assist); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md) (testimonials section); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (published policies and cookie settings); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md) (image places and media); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md); [[[default:shared-features/shared-f-027/shared-f-027-schema]]](C:/dev/project-library-global/shared-features/shared-f-027/shared-f-027-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-027/tests]]](C:/dev/project-library-global/shared-features/shared-f-027/tests.md).
- **Topics:** website pages; screens; security.
