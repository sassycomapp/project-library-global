---
title: "mybizz-feature-register"
updated: "2026-12-13"
doc-id: "mb-f48ee3f7"
---
# Mybizz Project Suite — Feature Register

## 1. What the register is

The register is the single home of every feature number and name in the Mybizz project suite. Every concept, feature list, architecture document, schema scope and `authoritative-schema.md` cites these numbers. Which project uses which feature is in `docs-platform/mybizz-feature-list.md`.

## 2. Numbering rule

- A feature used by two or more products is a global feature, numbered `G-nn`, and defined in `project-library-global`.
- A feature used by one product only is numbered with that product's prefix and defined in that product's project library: `FDA-nn` (Mybizz-FDA), `SUB-nn` (Mybizz-Subs), `CS-nn` (Mybizz-CS), `SHOP-nn` (Mybizz-Shop).
- When a second product takes up a product feature, the feature moves to `project-library-global` and receives the next free `G-nn` number. Its old number is retired, never reused.
- A number is never reused for another feature.
- A feature that projects use in part is split into parts that each project uses whole. Each part keeps its parent's number with a dotted suffix (`G-03.1`, `G-03.2`), even when only one project uses that part, so the parts of one feature stay together.

## 3. Global features

| No. | Feature | Former numbers |
|---|---|---|
| **Foundation** | | |
| G-01 | Accounts, roles and sign-in: five roles, two-factor authentication for every team member, audit trail | CS F-01, FDA F-01 |
| G-02 | The Vault | CS F-02 |
| G-03 | Registration, onboarding and setup wizard | CS F-03, FDA F-02 |
| G-03.1 | Self-registration with the client reference number | part of G-03 |
| G-03.2 | Guided setup wizard, resumable, with a help video on every step | part of G-03 |
| G-03.3 | Setup wizard steps for brand palette, domain and payment gateway | part of G-03 |
| G-04 | Settings hub and business profile | CS F-05, FDA F-03 (profile) |
| G-05 | Dashboard and analytics | CS F-04, FDA F-16 |
| G-06 | Ease of use, tooltips, help videos and language | CS F-25, FDA F-18, FDA F-19 |
| G-07 | Help button, support tickets and feedback | CS F-32 |
| G-08 | Data, backups and history: 7 daily and 4 weekly backups in the client's R2 bucket | CS F-29, FDA F-17 |
| G-09 | Security and compliance | CS F-30 |
| G-10 | Design system | CS F-31 |
| G-11 | Hosting, with the Enterprise plan for platform applications | CS F-33, F-S Enterprise |
| G-11.1 | Hosting on a shared Mybizz application server | part of G-11 |
| G-11.2 | Enterprise hosting plan: a dedicated server | part of G-11 |
| G-12 | Mybizz management app | CS F-34, FDA F-21 |
| G-13 | Plan, billing and referrals | CS F-37, FDA F-20 |
| G-13.1 | Monthly plan, with the Plan and billing tab | part of G-13 |
| G-13.2 | Annual plan | part of G-13 |
| G-13.3 | Referrals and the referral kit | part of G-13 |
| G-14 | Demo and trial | CS F-36, FDA F-22 |
| G-14.1 | Demo app with sample data | part of G-14 |
| G-14.2 | Try app, an empty instance | part of G-14 |
| G-14.3 | Trial on Mybizz's own front desk at mybizz.live | part of G-14 |
| G-15 | Sample data | CS section 8, Shop sample set |
| **Customers and communication** | | |
| G-16 | CRM: contacts, leads and lead stages | CS F-17, FDA F-12 |
| G-17 | Sales pipeline, companies and quotes | CS F-35 |
| G-18 | Email on Amazon SES: forwarding mode and domain mailboxes with a team inbox | CS F-18, FDA F-04 |
| G-18.1 | Email forwarding mode | part of G-18 |
| G-18.2 | Email sent from the client's verified domain through Amazon SES | part of G-18 |
| G-18.3 | Domain mailboxes with a team inbox | part of G-18 |
| G-19 | Marketing email: sequences and broadcasts | CS F-18 (marketing) |
| G-20 | Lead capture forms | CS F-19, FDA F-05 |
| G-20.1 | Lead capture form, including one placed on the client's own website by one line of code | part of G-20 |
| G-20.2 | Lead capture on the client's Mybizz website and landing pages | part of G-20 |
| G-21 | Tasks, follow-up and automation | CS F-20, FDA F-14 |
| G-21.1 | Automatic follow-up of a quiet conversation | part of G-21 |
| G-21.2 | Tasks | part of G-21 |
| G-21.3 | Automation rules | part of G-21 |
| G-22 | AI layer and assists: Mybizz's keys for platform applications, the client's own key for AI solutions | CS F-26, FDA F-15 |
| G-22.1 | AI layer and assists on Mybizz's keys | part of G-22 |
| G-22.2 | AI on the client's own OpenRouter key, with a monthly spending ceiling | part of G-22 |
| G-23 | WhatsUp voice | CS F-27 |
| G-24 | Reviews and testimonials | CS F-23 |
| G-25 | Customer portal | CS F-24 |
| G-26 | Clause Builder, legal acknowledgement and consent records | CS F-22 |
| G-26.1 | Clause Builder: Privacy Policy and Terms | part of G-26 |
| G-26.2 | Legal acknowledgement at onboarding | part of G-26 |
| G-26.3 | Consent records | part of G-26 |
| G-26.4 | Cookie Policy and cookie banner | part of G-26 |
| **Public presence** | | |
| G-27 | Public website: common sections and editing; layouts per product (`CS-05`, `SUB-04`, `SHOP-12`) | CS F-06, CS F-07 |
| G-28 | Landing pages | CS F-08 |
| G-29 | Visual and media presentation | CS F-09 |
| G-30 | Blog and content | CS F-21 |
| **Scheduling** | | |
| G-31 | Booking and scheduling: one engine on Mybizz's own tables, optional Google Calendar busy-time sync per team member | CS F-11, FDA F-13 |
| G-31.1 | Appointments: free times, meeting types, confirmations and reminders | part of G-31 |
| G-31.2 | Google Calendar busy-time sync | part of G-31 |
| G-31.3 | Group sessions and classes | part of G-31 |
| G-31.4 | Rooms and equipment | part of G-31 |
| G-31.5 | Payment at booking: in full, by deposit or on the day | part of G-31 |
| G-31.6 | Recurring bookings | part of G-31 |
| **Money** | | |
| G-32 | Invoicing and payments: online card and QR code by Stripe Checkout, bank transfer and cash recorded by hand, invoice terms set by the client | CS F-15 |
| G-33 | Tax by Stripe Tax Basic: tax code per item, business tax numbers, reverse charge, inclusive or exclusive display | CS F-15 (tax), F-S10 |
| G-34 | System and display currencies | CS F-16, F-S12 (currency) |
| G-35 | Built-in accounts and accounting exports | CS F-28 |
| G-36 | Stripe disputes | F-S14 (disputes) |
| G-37 | Consumer protection rule sets | F-S14 (consumer rules) |
| **Selling module** | | |
| G-38 | Catalogue of physical and digital products | F-S01 |
| G-39 | Stock | F-S03 |
| G-40 | Orders and counter sales | F-S07 |
| G-41 | Collection and digital downloads | F-S08 (collection, downloads) |
| **Shipping** | | |
| G-42 | Shipping by Easyship: live courier rates, labels, automatic tracking, the client's own courier through Easyship or by hand | F-S08 (shipping), SHOP-05 |
| G-42.1 | Shipping labels and tracking through the client's Easyship account | part of G-42 |
| G-42.2 | Delivery options at checkout | part of G-42 |
| G-42.3 | Prepaid return labels | part of G-42 |

## 4. Mybizz-FDA features

| No. | Feature | Former numbers |
|---|---|---|
| FDA-01 | Knowledge, FAQs and saved replies | FDA F-03 (knowledge) |
| FDA-02 | Webchat channel | FDA F-06 |
| FDA-03 | Voice in webchat | FDA F-07 |
| FDA-04 | WhatsApp channel | FDA F-08 |
| FDA-05 | SMS channel | FDA F-09 |
| FDA-06 | Enquiry handling | FDA F-10 |
| FDA-07 | Approval modes and action queue | FDA F-11 |

## 5. Mybizz-Subs features

| No. | Feature | Former numbers |
|---|---|---|
| SUB-01 | Membership plans | — |
| SUB-02 | Recurring billing by Stripe Billing, with Direct Debit for memberships | — |
| SUB-03 | Member access | — |
| SUB-04 | Website layouts for membership businesses | — |

## 6. Mybizz-CS features

| No. | Feature | Former numbers |
|---|---|---|
| CS-01 | Service catalogue | CS F-10 |
| CS-02 | Orders for delivered work | CS F-12 |
| CS-03 | Session packages | CS F-13 |
| CS-04 | Time tracking | CS F-14 |
| CS-05 | Website layouts for consulting and service businesses | CS F-07 |

## 7. Mybizz-Shop features

| No. | Feature | Former numbers |
|---|---|---|
| SHOP-01 | Pricing and price lists | F-S02 |
| SHOP-02 | Cart | F-S04 |
| SHOP-03 | Checkout | F-S05 |
| SHOP-04 | Storefront | F-S06 |
| SHOP-06 | Returns and refunds of shipped goods | F-S09 |
| SHOP-07 | Discounts | F-S11 |
| SHOP-08 | Delivery zones | F-S12 (zones) |
| SHOP-09 | Product feeds | F-S15 |
| SHOP-10 | Gift cards | F-S16 |
| SHOP-11 | Returns Policy and Delivery Policy clauses | F-S14 (policies) |
| SHOP-12 | Website layouts for shops | — |

## 8. Retired numbers

| Former number | Reason |
|---|---|
| F-S13 Credit accounts | Mybizz offers no credit facilities. Invoice terms are part of G-32. |
| SHOP-05 Shipping and courier providers | Taken up by Mybizz-Subs for subscription boxes; now G-42. |
