---
title: "mybizz-features-matrix"
updated: "2026-12-11"
doc-id: "mb-1dabf323"
---
# Mybizz Project Suite — Features Matrix

## 1. Purpose

This matrix lists every feature of the Mybizz project suite and shows which application uses it. It is a working document of the project suite scoping. A resolved aspect moves to its final home: `docs-platform` in `project-library-global` for a shared aspect, or `docs-local` in the project library of the one application it belongs to.

## 2. Sources

- `mb-1-fda-concept.md` (Mybizz-FDA features F-01 to F-22).
- `mb-3-cs-concept.md` (Mybizz-CS features F-01 to F-37).
- `mb-4-ecom-concept.md` and `mb-4-ecom-commerce-feature-list.md` (Mybizz-Shop features F-S01 to F-S16, and the common features Mybizz-Shop uses).
- `adr-shared-selling-module.md` (the selling module shared by Mybizz-CS and Mybizz-Shop).
- Mybizz-Subs has no documents.

## 3. Key

| Mark | Meaning |
|---|---|
| ✔ | Uses the feature |
| ◐ | Uses a reduced form of the feature |
| ✖ | Does not use the feature |
| ? | The documents do not decide |
| — | Not scoped |

Feature numbers in the Mybizz-FDA column are those of `mb-1-fda-concept.md`. Cells marked ✔ quote the documents. Cells marked ◐ and the "Proposed home" column are a reading of feature names and short descriptions, to be checked against the full feature texts.

## 4. Matrix

| # | Feature | Mybizz-FDA | Mybizz-Subs | Mybizz-CS | Mybizz-Shop | Proposed home |
|---|---|---|---|---|---|---|
| **Common part** | | | | | | |
| 1 | Accounts, roles, sign-in | ✔ F-01 | — | ✔ F-01 | ✔ | Global |
| 2 | The Vault | ✔ (not numbered) | — | ✔ F-02 | ✔ | Global |
| 3 | Registration, onboarding, setup | ◐ F-02 setup wizard | — | ✔ F-03 | ✔ | Global |
| 4 | Dashboard and analytics | ✔ F-16 | — | ✔ F-04 | ✔ | Global |
| 5 | Settings hub | ◐ F-03 business profile | — | ✔ F-05 | ✔ | Global |
| 6 | Public website | ? | — | ✔ F-06 | ✔ | Global |
| 7 | Homepage templates | ? | — | ✔ F-07 | ? | Global |
| 8 | Landing pages | ? | — | ✔ F-08 | ✔ | Global |
| 9 | Visual and media presentation | ? | — | ✔ F-09 | ✔ | Global |
| 10 | CRM and contacts | ✔ F-12 | — | ✔ F-17 | ✔ | Global |
| 11 | Email | ◐ F-04 email channel | — | ✔ F-18 | ✔ | Global |
| 12 | Lead capture and marketing funnel | ◐ F-05 web form | — | ✔ F-19 | ✔ sequences | Global |
| 13 | Tasks and automation | ◐ F-14 follow-up | — | ✔ F-20 | ? | Global |
| 14 | Blog and content | ✖ | — | ✔ F-21 | ✔ | Global |
| 15 | Clause Builder (legal documents) | ? | — | ✔ F-22 | ✔ adds 2 policies | Global |
| 16 | Reviews | ✖ | — | ✔ F-23 | ✔ | Global |
| 17 | Customer portal | ✖ (customers never sign in) | — | ✔ F-24 | ✔ | Global |
| 18 | Sales pipeline, companies, quotes | ◐ pipeline view | — | ✔ F-35 | ? | ? |
| 19 | Ease of use, in-app help, language | ✔ F-18, F-19 | — | ✔ F-25 | ✔ | Global |
| 20 | AI assistance | ✔ F-15 (client's own key) | — | ✔ F-26 | ✔ | Global |
| 21 | WhatsUp voice | ✖ | — | ✔ F-27 | ✔ | Global |
| 22 | Data, backups, history | ✔ F-17 | — | ✔ F-29 | ✔ | Global |
| 23 | Security and compliance | ✔ (not numbered) | — | ✔ F-30 | ✔ | Global |
| 24 | Design system | ✔ (not numbered) | — | ✔ F-31 | ✔ | Global |
| 25 | Help, support tickets, feedback | ◐ F-18 | — | ✔ F-32 | ✔ | Global |
| 26 | Hosting | ✔ | — | ✔ F-33 | ✔ | Global |
| 27 | Mybizz management app | ✔ F-21 | — | ✔ F-34 | ✔ | Global |
| 28 | Demo apps | ◐ F-22 Mybizz's own front desk | — | ✔ F-36 | ✔ sample data | Global |
| 29 | Plan, billing, referrals | ◐ F-20 (no referral) | — | ✔ F-37 | ✔ | Global |
| **Money** | | | | | | |
| 30 | Invoicing and payments | ✖ | — | ✔ F-15 | ✔ | Global |
| 31 | System and display currencies | ✖ | — | ✔ F-16 | ✔ F-S12 | Global |
| 32 | Built-in accounts | ✖ | — | ✔ F-28 | ✔ | Global |
| **Selling module (Mybizz-CS and Mybizz-Shop)** | | | | | | |
| 33 | Catalogue | ✖ | — | ✔ | ✔ F-S01 | Global |
| 34 | Stock | ✖ | — | ✔ | ✔ F-S03 | Global |
| 35 | Orders and counter sales | ✖ | — | ✔ | ✔ F-S07 | Global |
| 36 | Collection and digital downloads | ✖ | — | ✔ | ✔ F-S08 (part) | Global |
| **Mybizz-CS trade part** | | | | | | |
| 37 | Service catalogue | ✖ | — | ✔ F-10 | ✖ | Mybizz-CS |
| 38 | Bookings and scheduling | ◐ F-13 meeting booking | — | ✔ F-11 | ✖ | ? |
| 39 | Orders for delivered work | ✖ | — | ✔ F-12 | ✖ | Mybizz-CS |
| 40 | Session packages | ✖ | — | ✔ F-13 | ✖ | Mybizz-CS |
| 41 | Time tracking | ✖ | — | ✔ F-14 | ✖ | Mybizz-CS |
| **Mybizz-FDA only** | | | | | | |
| 42 | Webchat, voice in webchat, WhatsApp, SMS channels | ✔ F-06 to F-09 | — | ✖ | ✖ | Mybizz-FDA |
| 43 | Enquiry handling | ✔ F-10 | — | ✖ | ✖ | Mybizz-FDA |
| 44 | Approval modes and action queue | ✔ F-11 | — | ✖ | ✖ | Mybizz-FDA |
| **Mybizz-Shop only** | | | | | | |
| 45 | Pricing, cart, checkout, storefront | ✖ | — | ✖ | ✔ F-S02, F-S04 to F-S06 | Mybizz-Shop |
| 46 | Shipping and courier providers | ✖ | — | ✖ | ✔ F-S08 (part) | Mybizz-Shop |
| 47 | Returns and refunds | ✖ | — | ✖ | ✔ F-S09 | Mybizz-Shop |
| 48 | Tax, zones | ✖ | — | ? | ✔ F-S10, F-S12 | ? |
| 49 | Discounts, product feeds, gift cards | ✖ | — | ✖ | ✔ F-S11, F-S15, F-S16 | Mybizz-Shop |
| 50 | Credit accounts (pay on terms) | ✖ | — | ? | ✔ F-S13 | ? |
| 51 | Legal terms and disputes | ✖ | — | ? | ✔ F-S14 | ? |

## 5. Findings

1. **Feature numbers clash.** Mybizz-CS numbers F-01 to F-37 and Mybizz-FDA numbers F-01 to F-22, so one number names different features (F-12 is "Orders for delivered work" in Mybizz-CS and "Contacts and leads" in Mybizz-FDA). Mybizz-Shop numbers F-S01 to F-S16. **Recommended fix:** one suite-wide feature register in `project-library-global`, giving each feature one number and one name in every application.
2. **The common part is decided in the wrong place.** `mb-4-ecom-concept.md` states that the common part "is defined by the project template when Mybizz CS is finished". The common part is defined in `project-library-global`, and Mybizz-Shop is fully scoped before the Mybizz-CS build continues. No document lists the common part as such. **Recommended fix:** a common-part definition in `project-library-global/docs-platform`, and `mb-4-ecom-concept.md` corrected to point to it.
3. **Undecided cells.** Thirteen cells are marked "?". **Recommended fix:** each is decided by the developer and recorded in this matrix.
4. **Booking described twice.** Mybizz-FDA F-13 (booking) and Mybizz-CS F-11 (bookings and scheduling) are one feature. **Recommended fix:** one shared booking design in `project-library-global`, with Mybizz-FDA using a reduced form.
5. **Payment terms split.** `mybizz-structure.md` states that any client may offer its customers terms (30 days on invoice). Mybizz-Shop places terms in F-S13 credit accounts, marked as Mybizz-Shop only. **Recommended fix:** payment terms on invoice become a common money feature; credit applications and credit limits stay in Mybizz-Shop.
6. **Mybizz-Subs has no documents.** **Recommended fix:** its column is completed when Mybizz-Subs is scoped.
