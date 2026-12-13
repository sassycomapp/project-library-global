---
title: "mybizz-feature-list"
updated: "2026-12-13"
doc-id: "mb-b7e33870"
---
# Mybizz — Feature List

Every feature of the four Mybizz projects, and which project uses it. A ✔ marks a project that uses the whole feature; an empty cell marks a project that does not use it. `mb-5-mgmt`, the Mybizz management app, is not a project clients subscribe to and is not listed.

Reference numbers are those of the feature register, [[[default:project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/project-suite-scope/mybizz-feature-register.md), the single home of every feature number and name: `G-nn` is a feature two or more projects use; `FDA-nn`, `SUB-nn`, `CS-nn` and `SHOP-nn` belong to one project. A feature that projects use in part is split into parts that each project uses whole, numbered with a dotted suffix on the parent's number (`G-03.1`, `G-03.2`), so the parts of one feature stay together.

## 1. Accounts, security and data

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-01 | Accounts, roles and sign-in: five roles, two-factor authentication | ✔ | ✔ | ✔ | ✔ |
| G-02 | The Vault: encrypted store for the client's keys | ✔ | ✔ | ✔ | ✔ |
| G-08 | Data, backups and history: 7 daily and 4 weekly backups in the client's R2 storage; export and exit | ✔ | ✔ | ✔ | ✔ |
| G-09 | Security and compliance | ✔ | ✔ | ✔ | ✔ |

## 2. Getting started, plans and trials

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-03.1 | Self-registration with the client reference number | ✔ | ✔ | ✔ | ✔ |
| G-03.2 | Guided setup wizard, resumable, with a help video on every step | ✔ | ✔ | ✔ | ✔ |
| G-03.3 | Setup wizard steps for brand palette, domain and payment gateway |  | ✔ | ✔ | ✔ |
| G-13.1 | Monthly plan, with the Plan and billing tab | ✔ | ✔ | ✔ | ✔ |
| G-13.2 | Annual plan |  | ✔ | ✔ | ✔ |
| G-13.3 | Referrals and the referral kit |  | ✔ | ✔ | ✔ |
| G-14.1 | Demo app with sample data (`demo.mybizz.live`) |  | ✔ | ✔ | ✔ |
| G-14.2 | Try app, an empty instance (`try.mybizz.live`) |  | ✔ | ✔ | ✔ |
| G-14.3 | Trial on Mybizz's own front desk at `mybizz.live` | ✔ |  |  |  |
| G-15 | Sample data |  | ✔ | ✔ | ✔ |

## 3. Running the app

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-04 | Settings hub and business profile | ✔ | ✔ | ✔ | ✔ |
| G-05 | Dashboard and analytics | ✔ | ✔ | ✔ | ✔ |
| G-06 | Ease of use, tooltips, help videos and language | ✔ | ✔ | ✔ | ✔ |
| G-07 | Help button, support tickets and feedback | ✔ | ✔ | ✔ | ✔ |
| G-10 | Design system: palettes, light and dark mode | ✔ | ✔ | ✔ | ✔ |
| G-11.1 | Hosting on a shared Mybizz application server | ✔ | ✔ | ✔ | ✔ |
| G-11.2 | Enterprise hosting plan: a dedicated server |  | ✔ | ✔ | ✔ |
| G-12 | Mybizz management app (`mb-5-mgmt`) looks after the instance | ✔ | ✔ | ✔ | ✔ |

## 4. Customers and sales

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-16 | CRM: contacts, leads and lead stages | ✔ | ✔ | ✔ | ✔ |
| G-17 | Sales pipeline, companies and quotes |  | ✔ | ✔ | ✔ |
| G-25 | Customer portal |  | ✔ | ✔ | ✔ |

## 5. Enquiries and messaging

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-18.1 | Email forwarding mode: enquiries forwarded to a unique inbound address | ✔ | ✔ | ✔ | ✔ |
| G-18.2 | Email sent from the client's verified domain through Amazon SES | ✔ | ✔ | ✔ | ✔ |
| G-18.3 | Domain mailboxes with a team inbox |  | ✔ | ✔ | ✔ |
| FDA-02 | Webchat channel | ✔ |  |  |  |
| FDA-03 | Voice in webchat | ✔ |  |  |  |
| FDA-04 | WhatsApp channel | ✔ |  |  |  |
| FDA-05 | SMS channel | ✔ |  |  |  |
| FDA-06 | Enquiry handling: every channel in one place, replies drafted | ✔ |  |  |  |
| FDA-07 | Approval modes and action queue | ✔ |  |  |  |

## 6. Automation and AI

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-21.1 | Automatic follow-up of a quiet conversation, stopping on reply, opt-out or the set number of attempts | ✔ | ✔ | ✔ | ✔ |
| G-21.2 | Tasks |  | ✔ | ✔ | ✔ |
| G-21.3 | Automation rules |  | ✔ | ✔ | ✔ |
| G-22.1 | AI layer and assists on Mybizz's keys |  | ✔ | ✔ | ✔ |
| G-22.2 | AI on the client's own OpenRouter key, with a monthly spending ceiling | ✔ |  |  |  |
| G-23 | WhatsUp voice |  | ✔ | ✔ | ✔ |
| FDA-01 | Knowledge, FAQs and saved replies | ✔ |  |  |  |

## 7. Website and marketing

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-19 | Marketing email: sequences and broadcasts |  | ✔ | ✔ | ✔ |
| G-20.1 | Lead capture form, including one placed on the client's own website by one line of code | ✔ | ✔ | ✔ | ✔ |
| G-20.2 | Lead capture on the client's Mybizz website and landing pages |  | ✔ | ✔ | ✔ |
| G-24 | Reviews and testimonials |  | ✔ | ✔ | ✔ |
| G-27 | Public website: common sections and editing |  | ✔ | ✔ | ✔ |
| G-28 | Landing pages |  | ✔ | ✔ | ✔ |
| G-29 | Visual and media presentation |  | ✔ | ✔ | ✔ |
| G-30 | Blog and content |  | ✔ | ✔ | ✔ |
| CS-05 | Website layouts for consulting and service businesses |  |  | ✔ |  |
| SUB-04 | Website layouts for membership businesses |  | ✔ |  |  |
| ECOM-12 | Website layouts for shops |  |  |  | ✔ |
| ECOM-09 | Product feeds to Google Shopping, Facebook, Instagram and TikTok |  |  |  | ✔ |

## 8. Bookings and services

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-31.1 | Appointments: free times per team member, meeting types, confirmations, and reminders 24 hours and 1 hour before | ✔ | ✔ | ✔ |  |
| G-31.2 | Google Calendar busy-time sync per team member | ✔ | ✔ | ✔ |  |
| G-31.3 | Group sessions and classes |  | ✔ | ✔ |  |
| G-31.4 | Rooms and equipment booked with a booking |  | ✔ | ✔ |  |
| G-31.5 | Payment at booking: in full, by deposit or on the day |  |  | ✔ |  |
| G-31.6 | Recurring bookings | ✔ |  | ✔ |  |
| CS-01 | Service catalogue |  |  | ✔ |  |
| CS-02 | Orders for delivered work |  |  | ✔ |  |
| CS-03 | Session packages |  |  | ✔ |  |
| CS-04 | Time tracking |  |  | ✔ |  |

## 9. Memberships

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| SUB-01 | Membership plans |  | ✔ |  |  |
| SUB-02 | Recurring billing by Stripe Billing, with Direct Debit for memberships |  | ✔ |  |  |
| SUB-03 | Member access |  | ✔ |  |  |

## 10. Money

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-32 | Invoicing and payments: Stripe Checkout, QR code, bank transfer and cash |  | ✔ | ✔ | ✔ |
| G-33 | Tax by Stripe Tax Basic |  | ✔ | ✔ | ✔ |
| G-34 | System and display currencies |  | ✔ | ✔ | ✔ |
| G-35 | Built-in accounts and accounting exports |  | ✔ | ✔ | ✔ |
| G-36 | Stripe disputes |  | ✔ | ✔ | ✔ |

## 11. Products and selling

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-38 | Catalogue of physical and digital products |  | ✔ | ✔ | ✔ |
| G-39 | Stock |  | ✔ | ✔ | ✔ |
| G-40 | Orders and counter sales |  | ✔ | ✔ | ✔ |
| G-41 | Collection and digital downloads |  | ✔ | ✔ | ✔ |
| ECOM-01 | Pricing and price lists |  |  |  | ✔ |
| ECOM-02 | Cart |  |  |  | ✔ |
| ECOM-03 | Checkout |  |  |  | ✔ |
| ECOM-04 | Storefront |  |  |  | ✔ |
| ECOM-07 | Discounts |  |  |  | ✔ |
| ECOM-10 | Gift cards |  |  |  | ✔ |

## 12. Delivery and returns

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-42.1 | Shipping labels through the client's Easyship account, with tracking emailed and shown in the customer portal |  | ✔ |  | ✔ |
| G-42.2 | Delivery options at checkout: live courier rates, flat rates, weight bands, free over a set value |  |  |  | ✔ |
| G-42.3 | Prepaid return labels |  |  |  | ✔ |
| ECOM-06 | Returns and refunds of shipped goods |  |  |  | ✔ |
| ECOM-08 | Delivery zones |  |  |  | ✔ |

## 13. Legal

| Reference number | Feature name | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|
| G-26.1 | Clause Builder: Privacy Policy and Terms on the instance's public pages | ✔ | ✔ | ✔ | ✔ |
| G-26.2 | Legal acknowledgement at onboarding | ✔ | ✔ | ✔ | ✔ |
| G-26.3 | Consent records | ✔ | ✔ | ✔ | ✔ |
| G-26.4 | Cookie Policy and cookie banner |  | ✔ | ✔ | ✔ |
| G-37 | Consumer protection rule sets |  | ✔ | ✔ | ✔ |
| ECOM-11 | Returns Policy and Delivery Policy clauses |  |  |  | ✔ |
---

*End of `mybizz-feature-list`*
