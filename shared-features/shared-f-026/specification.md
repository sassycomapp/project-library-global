---
title: "shared-f-026-specification"
doc-id: "mb-cb15091a"
updated: "2026-12-28"
type: feature
tags: ["personal data and law", "website pages", "security"]
aliases: ["mb-cb15091a"]
---
# shared-f-026 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Policies and clauses (f-026.1)

1. Settings → Legal pages lists the client's policies with their status (draft, published, version) and the standard policies the client has not made yet. `create_policy(policy_key, name)` adds a `policies` row: `policy_key` is `privacy`, `terms`, `cookies`, a product's own key (`returns`, `delivery` in mb-4-ecom) or `custom`; a custom policy's page address is made from its name. A product's own standard policy is registered at start-up by its feature with `register_standard_policy(policy_key, name_phrase, values_fn)`: the list shows it by its phrase in the five languages, and `values_fn()` returns the placeholder values its suggestions fill.
2. The policy editor (`PolicyEditorForm`) shows the policy's clauses by category, and beside them the suggested clauses of `clause_library` for that `policy_key`, in the business language. `add_suggested_clause(policy, library_key)` copies the suggestion into `policy_clauses`, filling its placeholders from the business profile, the services in use and the policy's registered `values_fn`; `save_clause`, `set_clause_active`, `reorder_clauses` and `delete_clause` change the client's own clauses. Nothing here changes the public page.
3. `clause_library` rows ship with each product's App 2 release, one row per suggestion, with its text in the five languages. The common suggestions are those of Appendices A and B; a product's own suggestions are named in its design documents (for example `mb-1-fda` `legal-policies.md` section 7; mb-4-ecom f-068 for returns and delivery). A release never changes a `policy_clauses` row.
4. When a feature with a `feature_key` (`maps`, `video`, `payments`, `webchat`) is in use and the client's Cookie Policy has no clause with that key, the editor shows the matching suggestion at the top, marked as suggested for a feature in use; the client adds it or leaves it.
5. The editor registers the `terms_explained` assist with f-022 `register_assist`: a team member selects a clause and reads a plain-language explanation of it in the user's language; the assist never changes a clause.

### 1.2 Publishing and the public pages (f-026.1)

1. `publish_policy(policy_id)` (Owner, Manager) renders the active clauses, in order, as HTML; raises `version` by one; stores the HTML in `published_html` with `published_at`; and writes the same HTML to the client's private bucket at `legal/{policy_key or slug}/v{version}.html` (f-008). The write to the bucket and the row update succeed together, or the publish is refused with `storage_failed`.
2. `PolicyPage` shows one published policy at `/legal/{slug}` from `published_html`, with its version date. `unpublish_policy` takes the page and every link to it down; its kept copies stay.
3. The public footer (f-027) and every acceptance box and form link show only published policies, through `get_published_policies()`.
4. Kept copies are never changed or deleted while the client's data exists, and are part of the client's data at exit.
5. Publishing stores in `values_hash` a SHA-256 fingerprint of the policy's current placeholder values (the common ones and its `values_fn`). f-026 registers f-005 `register_alert("policy_values_changed", "f-026", check_fn)`: `check_fn` returns each published policy whose values' fingerprint now differs, for the Owner and Managers to review and publish again; publishing clears it.

### 1.3 Legal acknowledgement (f-026.2)

1. The onboarding step `legal` (f-003) shows the acknowledgement text, the data governance statement (what Mybizz holds about the business in its management application, f-012, and that the business's operational data stays in its own instance) and one switch. `acknowledge_legal()` (Owner) sets `business_profile.legal_ack_accepted`, `legal_ack_accepted_at`, `data_governance_ack_accepted` and `data_governance_ack_accepted_at` (f-004) once, writes the audit row (f-001) and pushes `legal_acknowledged` with the time to Mgmt (f-012). A second call is refused with `already_acknowledged`.
2. Settings → Legal acknowledgement shows the record, read-only (f-004 tab `legal_ack`).

### 1.4 Acceptance and notices (f-026.3)

1. Each agreement point calls `acceptance_box()` for its form: with both the Terms and the Privacy Policy published, the box reads "I accept the Terms and Conditions and have read the Privacy Policy"; with only one published, the box names that one; with neither, no box shows. Both links open the published pages.
2. On submit, the agreement's server function calls `record_acceptance(contact, shown)` in the same transaction as the agreement: one `consents` row per policy named in the box, choice `accepted`, with the published version. Without the ticked box the agreement is refused with `acceptance_needed`.
3. Each product lists its agreement points in its design documents, typically a booking, an order, a purchase, an online payment, joining a plan, Customer account creation and accepting a quote.
4. At a Customer's portal sign-in (f-025), `pending_acceptance(contact)` compares the contact's last accepted versions with the published ones; when either is newer, the portal shows the box before anything else.
5. Every form that collects personal details shows "See our Privacy Policy" beside its submit button while the Privacy Policy is published, and its server function calls `record_notice(contact, "privacy")`, writing a `shown` row.

### 1.5 Cookie banner and consent cookie (f-026.4)

1. Cookie categories:

| Category | Consent | What it holds |
|---|---|---|
| Necessary | Not needed | Sign-in session, security, payment fraud checks by the payment services, the consent cookie, the webchat conversation key (f-044), held for 30 days after the last message, the shopping cart key, held for 30 days after the cart's last change |
| Embedded content | Needed | Cookies set by embedded maps and videos from outside services |

   No Mybizz product uses advertising or analytics cookies; a feature that would bring another category is a policy change, decided before it is built.
2. The banner shows on the first visit to any public page, at the bottom of the screen, without blocking it. Text: "This site uses cookies. Some are needed for the site to work. Others, from embedded maps and videos, are used only if you accept." Buttons Accept all, Refuse all and, while a Cookie Policy is published, More info, which opens it. Accept all and Refuse all have the same size, style and position weight. Closing without choosing sets nothing optional, and the banner shows again on the next page. The text is in the business language.
3. The first-party necessary cookie `mb_consent` holds the consent number, the choice (`accepted` or `refused`), the Cookie Policy version shown (0 when none is published) and the date. It lasts 12 months; the banner shows again when it is missing, older than 12 months or holds a version lower than the published one.
4. Before a choice and after Refuse all, each embedded map or video shows a placeholder naming the service with a Load button; Load loads that item for that page view and records `item:{service}` without changing the banner choice. After Accept all, embedded content loads with no further click.
5. The Cookie settings link in the footer of every public page opens the banner again and shows the consent number.
6. Each product keeps a cookie register in its security document: one row per cookie source, with its category, the feature that brings it, its use, its duration and its suggested clause. A row and its suggestion are added when the feature is built (rule 16).
7. Help videos are stored once per language in Mybizz's R2 bucket published at `media.mybizz.live` and play as direct video addresses; no Cloudflare feature that sets cookies is enabled on that address.

### 1.6 The consent record (f-026.3)

1. `record_acceptance`, `record_notice` and `record_cookie_choice(consent_id, choice, version)` write `consents` rows; nothing in the browser writes one.
2. The last 30 days stay in the table. f-008's nightly task moves older rows to the client's private bucket in `consents/{policy_key}/{year}/{month}/` and deletes files past their retention: 2 years under `consents/cookies/`, 10 years under the folders of f-037's keys (`renewal_terms`, `early_start`, `early_access`), 7 years under every other folder. The moved files are part of the client's data at exit.
3. A cookie record is found by the consent number; an acceptance record by the contact, matched to the kept copy of the version accepted.
4. f-026 calls f-016 `register_contact_link("consents", "contact_id")` and f-009 `register_personal_data("consents", …)` with erase mode keep and `keep_for` 7 years (10 years for the rows of f-037's keys), since an acceptance record proves the agreement; the person's other data is erased as f-009 sets out.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_policies` | Owner, Manager | — | Policies and status | — |
| `create_policy` | Owner, Manager | `policy_key`, `name` | Row | `exists`, `invalid` |
| `get_policy_editor` | Owner, Manager | `policy_id` | Clauses, suggestions | `not_found` |
| `add_suggested_clause`, `save_clause`, `set_clause_active`, `reorder_clauses`, `delete_clause` | Owner, Manager | Clause fields | Clause | `not_found`, `invalid` |
| `publish_policy`, `unpublish_policy` | Owner, Manager | `policy_id` | Version | `not_found`, `empty_policy`, `storage_failed` |
| `delete_policy` | Owner, Manager | `policy_id` | — | `published` (unpublish first) |
| `acknowledge_legal` | Owner | — | — | `already_acknowledged` |
| `get_published_policies`, `get_policy_page` | Anyone | Slug | Policy HTML | `not_found` |
| `acceptance_box` | Anyone | — | Box text and links, or none | — |
| `record_cookie_choice` | Anyone | `consent_id`, `choice`, `version` | — | `invalid`, `rate_limited` |
| `get_pending_acceptance`, `accept_pending` | Customer | — | Versions to accept | — |
| `get_legal_acknowledgement` | Owner, Manager | — | `legal_ack_accepted_at`, `data_governance_ack_accepted_at` | `not_allowed` |

Server-only: `record_acceptance`, `record_notice` (agreement points and forms), `pending_acceptance` (f-025), `register_standard_policy` (a product feature, at start-up).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `policies`, `policy_clauses` | Editor, public pages, acceptance box | Owner, Manager |
| `clause_library` | Editor | Releases only |
| `consents` | Proof; f-008 history | Agreement points, forms, banner |
| `business_profile.legal_ack_*`, `data_governance_ack_*` (f-004) | Settings | `acknowledge_legal` |
| Private bucket `legal/`, `consents/` | Proof, exit | Publish, nightly task |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Cloudflare R2, client's private bucket | Kept copies and moved consent records | Publish refused with `storage_failed`; the nightly move retries next night |
| Mgmt event push (f-012) | The acknowledgement time | Retried by f-012 |

## 5. Security

- Consent rows are written only by server functions. `record_cookie_choice` is limited by `check_rate("cookie:" + client IP hash, 30, 1 hour)` (f-009) and stores no IP address.
- Published HTML is rendered from plain-text clauses, with every clause escaped.
- Only the Owner acknowledges; only the Owner and Managers edit and publish.

## 6. Text and languages

Every screen, suggested clause, banner and notice of f-026 exists in English, French, German, Spanish and Italian. Suggestions are copied in the business language, and policies show in it.

---

## Appendix A — Suggested Cookie Policy clauses

These are the suggested Cookie Policy clauses of `clause_library`. The client picks, changes or leaves each one, and is responsible for the published content (rule 1). `{business_name}` and `{contact_email}` are filled from the business profile, `{policy_date}` from the date of publication, `{payment_services}` from the payment services the client has switched on, and `{provider_policy_links}` from the outside services in use. Each outside service's cookie-policy link is checked when the feature that brings it is built.

| # | Category | Title | `feature_key` |
|---|---|---|---|
| 1 | About cookies | What cookies are | — |
| 2 | About cookies | Who sets cookies on this site | — |
| 3 | Cookies we use | Cookies the site needs | — |
| 4 | Cookies we use | Embedded maps | `maps` |
| 5 | Cookies we use | Embedded videos | `video` |
| 6 | Cookies we use | Payment services | `payments` |
| 7 | Cookies we use | Webchat | `webchat` |
| 8 | Cookies we use | Similar technologies | — |
| 9 | Cookies we use | No advertising or tracking | — |
| 10 | Your choices | Your choices | — |
| 11 | Your choices | Records of your choice | — |
| 12 | Your choices | Outside services' own policies | — |
| 13 | About this policy | Changes and contact | — |

**1. What cookies are.** Cookies are small text files that a website stores in your browser when you visit it. They let the site remember things, such as that you are signed in, and let embedded services, such as a map or a video, work. Some cookies last only until you close your browser; others stay for a set time.

**2. Who sets cookies on this site.** This site is run by {business_name}. Some cookies are set by this site itself. Others are set by outside services that this site embeds or uses, such as a map, a video or a payment service. Those services are named below, and their own policies apply to the cookies they set.

**3. Cookies the site needs.** Some cookies are needed for the site to work, and are set without asking you. They keep you signed in while you use the site, protect the site and its forms against misuse, and remember your cookie choice. You can block them in your browser, but parts of the site, such as signing in, will then not work.

**4. Embedded maps.** Our Contact page and footer show a map from Google Maps. Google sets cookies when the map loads, to provide the map and to protect the service. The map loads only if you accept cookies, or if you click Load on the map.

**5. Embedded videos.** Some pages show videos from YouTube, Vimeo or Dailymotion. These services set cookies when a video loads, to play the video and to measure its use. A video loads only if you accept cookies, or if you click Load on the video. The help videos inside the site set no cookies.

**6. Payment services.** When you pay online, the payment is handled by {payment_services}. These services set cookies on the payment pages to process the payment securely and to prevent fraud. These cookies are needed to make a payment and are set without asking you.

**7. Webchat.** The chat on this site is provided by {business_name}'s own system. When you send a first message in the chat, your browser stores a random key so that you can see the conversation again when you come back. Nothing is stored before you send a message. The key is needed for the chat to work and is set without asking you; it is removed after 30 days without a message, and you can delete it in your browser at any time.

**8. Similar technologies.** This site may also store small amounts of information in your browser's own storage, in the same way as cookies, for example to remember your cookie choice. This policy covers that storage in the same way as cookies.

**9. No advertising or tracking.** This site does not use advertising cookies, does not use cookies to track you across other websites, and does not sell any information about your visit.

**10. Your choices.** When you first visit, you can accept or refuse the cookies that are not needed for the site to work. You can change your choice at any time through the Cookie settings link at the bottom of every page. You can also block or delete cookies in your browser's settings; your browser's help pages explain how.

**11. Records of your choice.** To show that we respect your choice, we record it with a random consent number, the date and time, and the version of this policy you were shown. The record does not include your name, email address or IP address. We keep it for 2 years. Your consent number is shown in Cookie settings.

**12. Outside services' own policies.** The outside services named in this policy are responsible for the cookies they set: {provider_policy_links}.

**13. Changes and contact.** We may update this policy when the site changes. When we do, the date below changes and you are asked for your choice again. If you have a question about cookies on this site, contact us at {contact_email}. Last updated: {policy_date}.

## Appendix B — Suggested Privacy Policy and Terms clauses

The topics of the common suggested clauses of `clause_library`; each product's design documents add its own. The client picks, changes or leaves each one (rule 1).

| Policy | Category | Title | What the suggestion says |
|---|---|---|---|
| Privacy | About us | Who we are | The business, its contact details, and that it is responsible for the personal data it holds |
| Privacy | What we collect | Bookings, orders and payments | Details given to book, buy or pay, and why they are needed |
| Privacy | What we collect | Forms and enquiries | Details sent through the website's forms and chat; a hashed form of the sender's network address, kept briefly to stop misuse (f-020) |
| Privacy | What we collect | Email confirmation | That signing up for news sends one email to confirm the address, and nothing more is sent until it is confirmed (f-016, f-020) |
| Privacy | How we use it | Emails we send | Service emails about bookings, orders and invoices; marketing email only with consent, with an unsubscribe link in every one (f-018, f-019) |
| Privacy | How we use it | Link clicks in our emails | That marketing emails record which link was clicked and when, to see what interests readers; no email opens are tracked (f-019, decision 31) |
| Privacy | How we use it | AI assistance | That replies and texts may be drafted with the help of artificial intelligence, checked by the business, that past messages with the business may be summarised by artificial intelligence for its team, and that speech in the website chat is turned into text and replies read aloud by AI services; no message or recording is used to train AI; the service that reads replies aloud holds their text only to provide the speech, and no other AI service keeps a copy (f-022, f-045) |
| Privacy | Who we share it with | Service providers | The kinds of provider that process data for the business: hosting, email, payment, AI, messaging (WhatsApp, SMS), delivery and calendar services, each only where the business uses it |
| Privacy | Your rights | Your rights | Access, correction, erasure, objection and complaint to the regulator, and how to ask, including from the customer portal (f-009, f-025) |
| Privacy | Keeping data | How long we keep it | Records needed for tax and contracts kept as the law requires; the rest kept only while needed |
| Privacy | About this policy | Changes and contact | How changes are announced, and the contact address |
| Terms | Using our services | Bookings and orders | How a booking or order is made and confirmed |
| Terms | Payment | Prices and payment | Prices, taxes, deposits and when payment is due |
| Terms | Changes | Cancellations and changes | How the customer and the business cancel or change, and any charge |
| Terms | Responsibility | Liability | The limits of the business's liability, as far as the law allows |
| Terms | General | Governing law and contact | The law that applies, and how to contact the business |

## Links

- **Governs:** [[[default:shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture]]](C:/dev/project-library-global/shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md) (who is responsible for text); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (cookie consent and record retention); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (suggested clauses in five languages).
- **Uses:** [[[default:anvil-docs/client/navigation/routing/parameters]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/parameters.md) (the policy page address by slug); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the legal setup step); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (business profile values and tab); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the changed-values alert); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (published copies and history in the bucket); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (the legal_acknowledged event); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the terms_explained assist); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (footer and public pages); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md).
- **Built from:** [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-026/shared-f-026-schema]]](C:/dev/project-library-global/shared-features/shared-f-026/shared-f-026-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-026/tests]]](C:/dev/project-library-global/shared-features/shared-f-026/tests.md).
- **Topics:** personal data and law; website pages; security.
