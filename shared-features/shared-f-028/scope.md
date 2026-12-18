---
title: "shared-f-028-scope"
updated: "2026-12-18"
doc-id: "mb-ee858a2a"
---
# shared-f-028 — Scope

## Purpose

Gives the client focused single-purpose pages for campaigns: a page with no site menu that turns a visitor from an advert, a post or an email into a lead, a booking or a sale, with its results counted per page.

## Rules

1. A landing page is made from one of three templates: Lead Capture (a capture form, f-020.2), Event Registration (places in one group session, in products with group sessions, f-031.3) and Video Sales Letter (a video with a call to action).
2. A landing page shows without the site menu. A slim footer line keeps the published policies and the Cookie settings link (f-026), and the referral badge when switched on (f-013).
3. The Owner and Managers create, edit, publish, unpublish, duplicate and delete landing pages; content is edited on the page itself, with the AI helper, as on the website (f-027 rule 4, decision 19).
4. Each landing page has a unique address `/landing/{slug}`. The address is fixed once the page is first published, so shared links keep working; an unpublished or deleted page answers "not found".
5. The call to action leads to a capture form on the page, or to a public route of the product (for example a service's booking, a plan's Join, a product's page), so the source stays with the visitor through the funnel (f-020 rule 2).
6. The landing page editor builds campaign links: the page address with `utm_source`, `utm_medium` and `utm_campaign`, copied with one button or shared to social media.
7. Each landing page shows its views, leads, conversion rate, customers won and revenue within 90 days of the lead, per day and for a chosen period; the figures feed the dashboard's marketing return (f-005).
8. A landing page follows every public-page rule of f-027: business language, palette, search-engine tags and sitemap, sample rows only in demo mode, "temporarily unavailable" while closed, consent before outside media, no counting cookie, WCAG 2.2 AA.

## Limits

- No A/B testing, countdown timers, pop-ups or client scripts.
- A landing page is not embedded in other websites; the capture form is (f-020.1 is the form placed on the client's own site).

## Depends on

- f-005 marketing return; f-013 badge and closed state; f-015 sample rows; f-016 contacts and leads; f-020 capture forms and sources; f-022 the `website_text` assist; f-026 policies and cookie banner; f-027 public pages, edit mode and page views; f-029 media; f-031 group sessions and booking; f-032 payments for revenue.
