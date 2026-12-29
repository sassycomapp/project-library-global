---
title: "mybizz-feature-register"
updated: "2026-12-28"
doc-id: "mb-f48ee3f7"
type: specification
tags: ["documents", "business"]
aliases: ["mb-f48ee3f7"]

---

# Mybizz Project Suite — Feature Register

The single home of every feature's base number, name and folder, and of which project uses or adapts it. Every other document cites these numbers. Numbering, folders and the content of a feature folder follow [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md).

- ✔: the project uses the feature, or the part, whole.
- A: the project uses the feature and adapts it, in its `{slug}-f-nnn-a` folder.
- Empty: the project does not use it.
- A feature split into parts shows its use on its parts' rows. The parts' content is in the parent's folder.
- A project has a column here once it uses a feature.
- ◆ after a number: the feature still has to be scoped. The symbol is removed when the feature is scoped.

## 1. Shared features

Folders in `C:\dev\project-library-global\shared-features\`.

### Foundation

| No.       | Feature                                                                                                  | Folder         | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| --------- | -------------------------------------------------------------------------------------------------------- | -------------- | -------- | --------- | ------- | --------- | --------- |
| f-001     | Accounts, roles and sign-in: five roles, two-factor authentication for every account holder, audit trail | `shared-f-001` | ✔        | ✔         | ✔       | ✔         | A         |
| f-002     | The Vault: encrypted store for the client's keys                                                         | `shared-f-002` | ✔        | ✔         | ✔       | ✔         | A         |
| f-003     | Registration, onboarding and setup wizard                                                                | `shared-f-003` |          |           |         |           |           |
| f-003.1   | Self-registration with the client reference number                                                       | `shared-f-003` | ✔        | ✔         | ✔       | ✔         | ✔         |
| f-003.2   | Guided setup wizard, resumable, with a help video on every step                                          | `shared-f-003` | ✔        | ✔         | ✔       | ✔         |           |
| f-003.3   | Setup wizard steps for brand palette, domain and payment gateway                                         | `shared-f-003` |          | ✔         | ✔       | ✔         |           |
| f-004     | Settings hub and business profile                                                                        | `shared-f-004` | ✔        | ✔         | ✔       | ✔         |           |
| f-005     | Dashboard and analytics                                                                                  | `shared-f-005` | ✔        | ✔         | ✔       | A         |           |
| f-006     | Ease of use, tooltips, help videos and language                                                          | `shared-f-006` |          |           |         |           |           |
| f-006.1   | Tooltips                                                                                                 | `shared-f-006` | ✔        | ✔         | ✔       | ✔         | A         |
| f-006.2   | Tooltip switch                                                                                           | `shared-f-006` | ✔        | ✔         | ✔       | ✔         | A         |
| f-006.3   | Help videos                                                                                              | `shared-f-006` | ✔        | ✔         | ✔       | ✔         | A         |
| f-006.4   | App language                                                                                             | `shared-f-006` | ✔        | ✔         | ✔       | ✔         |           |
| f-007     | Help button, support tickets and feedback                                                                | `shared-f-007` | ✔        | ✔         | ✔       | ✔         |           |
| f-008     | Data, backups and history: 7 daily and 4 weekly backups in the client's R2 bucket; export and exit       | `shared-f-008` | ✔        | ✔         | ✔       | ✔         |           |
| f-009     | Security and compliance                                                                                  | `shared-f-009` | ✔        | ✔         | ✔       | ✔         | ✔         |
| f-010     | Design system: palettes, light and dark mode, the `layouts` package and the shared components no other feature describes                                                | `shared-f-010` | ✔        | ✔         | ✔       | ✔         | A         |
| f-011     | Hosting, with the Enterprise plan for platform applications                                              | `shared-f-011` |          |           |         |           |           |
| f-011.1   | Hosting on a shared Mybizz application server                                                            | `shared-f-011` | ✔        | ✔         | ✔       | ✔         |           |
| f-011.2   | Enterprise hosting plan: a dedicated server                                                              | `shared-f-011` |          | ✔         | ✔       | ✔         |           |
| f-012     | Mybizz management app (`mb-5-mgmt`) looks after the instance                                             | `shared-f-012` | ✔        | ✔         | ✔       | ✔         |           |
| f-013     | Plan, billing and referrals                                                                              | `shared-f-013` |          |           |         |           |           |
| f-013.1   | Monthly plan, with the Plan and billing tab                                                              | `shared-f-013` | ✔        | ✔         | ✔       | ✔         |           |
| f-013.2   | Annual plan                                                                                              | `shared-f-013` |          | ✔         | ✔       | ✔         |           |
| f-013.3   | Referrals and the referral kit                                                                           | `shared-f-013` |          | ✔         | ✔       | ✔         |           |
| f-014     | Demo and trial                                                                                           | `shared-f-014` |          |           |         |           |           |
| f-014.1   | Demo app with sample data (`demo-{product}.mybizz.live`)                                                 | `shared-f-014` |          | ✔         | ✔       | ✔         |           |
| f-014.2   | Trial on Mybizz's own front desk at `mybizz.live`                                                        | `shared-f-014` | ✔        |           |         |           |           |
| f-015     | Sample data                                                                                              | `shared-f-015` |          |           |         |           |           |
| f-015.1   | Sample data                                                                                              | `shared-f-015` |          | ✔         | ✔       | ✔         |           |
| f-015.2   | Sample data banner                                                                                       | `shared-f-015` |          | ✔         | ✔       | ✔         |           |
| f-015.3   | Clear sample data                                                                                        | `shared-f-015` |          | ✔         | ✔       | ✔         |           |

### Customers and communication

| No.        | Feature                                                                                                                | Folder         | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| ---------- | ---------------------------------------------------------------------------------------------------------------------- | -------------- | -------- | --------- | ------- | --------- | --------- |
| f-016      | CRM: contacts, leads and lead stages                                                                                   | `shared-f-016` | A        | ✔         | ✔       | ✔         |           |
| f-017      | Sales pipeline, companies and quotes                                                                                   | `shared-f-017` |          | ✔         | ✔       | ✔         |           |
| f-018      | Email on Amazon SES: forwarding mode and domain mailboxes with a team inbox                                            | `shared-f-018` |          |           |         |           |           |
| f-018.1    | Email forwarding mode: enquiries forwarded to a unique inbound address                                                 | `shared-f-018` | ✔        | ✔         | ✔       | ✔         |           |
| f-018.2    | Email sent from the client's verified domain through Amazon SES                                                        | `shared-f-018` | ✔        | ✔         | ✔       | ✔         | ✔         |
| f-018.3    | Domain mailboxes with a team inbox                                                                                     | `shared-f-018` |          | ✔         | ✔       | ✔         |           |
| f-019      | Marketing email: sequences and broadcasts                                                                              | `shared-f-019` |          | ✔         | ✔       | ✔         |           |
| f-020      | Lead capture forms                                                                                                     | `shared-f-020` |          |           |         |           |           |
| f-020.1    | Lead capture form, including one placed on the client's own website by one line of code                                | `shared-f-020` | ✔        | ✔         | ✔       | ✔         |           |
| f-020.2    | Lead capture on the client's Mybizz website and landing pages                                                          | `shared-f-020` |          | ✔         | ✔       | ✔         |           |
| f-021      | Tasks, follow-up and automation                                                                                        | `shared-f-021` |          |           |         |           |           |
| f-021.1    | Automatic follow-up of a quiet conversation, stopping on reply, opt-out or the set number of attempts                  | `shared-f-021` | ✔        | ✔         | ✔       | ✔         |           |
| f-021.2    | Tasks                                                                                                                  | `shared-f-021` |          | ✔         | ✔       | ✔         |           |
| f-021.3    | Automation rules                                                                                                       | `shared-f-021` |          | ✔         | ✔       | ✔         |           |
| f-022      | AI layer and assists: Mybizz's keys for platform applications, the client's own key for AI solutions                   | `shared-f-022` |          |           |         |           |           |
| f-022.1    | AI on Mybizz's keys                                                                                                    | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.2    | AI on the client's own OpenRouter key, with a monthly spending ceiling                                                 | `shared-f-022` | ✔        |           |         |           |           |
| f-022.3    | AI helper                                                                                                              | `shared-f-022` | ✔        | ✔         | ✔       | ✔         |           |
| f-022.4    | Assist menu                                                                                                            | `shared-f-022` | ✔        | ✔         | ✔       | ✔         |           |
| f-022.5    | Assist preselection                                                                                                    | `shared-f-022` | ✔        | ✔         | ✔       | ✔         |           |
| f-022.6    | Copy result                                                                                                            | `shared-f-022` | ✔        | ✔         | ✔       | ✔         |           |
| f-022.7    | Insert result                                                                                                          | `shared-f-022` | ✔        | ✔         | ✔       | ✔         |           |
| f-022.8    | Bio/profile writer                                                                                                     | `shared-f-022` | ✔        | ✔         | ✔       | ✔         |           |
| f-022.9    | Service description generator                                                                                          | `shared-f-022` | ✔        | ✔         | ✔       |           |           |
| f-022.10   | FAQ generator                                                                                                          | `shared-f-022` | ✔        | ✔         | ✔       | ✔         |           |
| f-022.11   | Quote generator                                                                                                        | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.12   | Blog post drafts                                                                                                       | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.13   | Email response suggestions                                                                                             | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.14   | Invoice message generator                                                                                              | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.15   | Terms and conditions plain language explainer                                                                          | `shared-f-022` | ✔        | ✔         | ✔       | ✔         |           |
| f-022.16   | Customer sentiment summary                                                                                             | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.17   | Booking insights                                                                                                       | `shared-f-022` |          | ✔         | ✔       |           |           |
| f-022.18   | Availability insights                                                                                                  | `shared-f-022` |          | ✔         | ✔       |           |           |
| f-022.19   | Website text                                                                                                           | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.20   | Shorter text                                                                                                           | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.21   | Warmer text                                                                                                            | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.22   | Professional text                                                                                                      | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.23   | Text translation                                                                                                       | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.24   | First website text                                                                                                     | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.25   | Social captions                                                                                                        | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.26   | AI usage records                                                                                                       | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.27   | AI usage warning                                                                                                       | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.28   | AI usage limit                                                                                                         | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.29   | AI rate limit                                                                                                          | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-022.30   | Product description generator                                                                                          | `shared-f-022` |          | ✔         | ✔       | ✔         |           |
| f-023      | WhatsUp voice                                                                                                          | `shared-f-023` |          |           |         |           |           |
| f-023.1    | WhatsUp                                                                                                                | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.2    | WhatsUp shortcut                                                                                                       | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.3    | WhatsUp sidebar button                                                                                                 | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.4    | Voice input                                                                                                            | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.5    | Spoken result                                                                                                          | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.6    | Voice tasks                                                                                                            | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.7    | Booking questions                                                                                                      | `shared-f-023` |          | ✔         | ✔       |           |           |
| f-023.8    | Payment questions                                                                                                      | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.9    | Revenue questions                                                                                                      | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.10   | Invoice questions                                                                                                      | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.11   | Task questions                                                                                                         | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.12   | Customer questions                                                                                                     | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.13   | Open by voice                                                                                                          | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.14   | Voice booking form                                                                                                     | `shared-f-023` |          | ✔         | ✔       |           |           |
| f-023.15   | Voice contact form                                                                                                     | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.16   | Voice invoice form                                                                                                     | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.17   | Voice task form                                                                                                        | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.18   | Voice quote form                                                                                                       | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.19   | Revenue by service                                                                                                     | `shared-f-023` |          | ✔         | ✔       |           |           |
| f-023.20   | Revenue comparison                                                                                                     | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.21   | Cancellations by service                                                                                               | `shared-f-023` |          | ✔         | ✔       |           |           |
| f-023.22   | Average booking value                                                                                                  | `shared-f-023` |          |           | ✔       |           |           |
| f-023.23   | Top customers                                                                                                          | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.24   | Lapsed customers                                                                                                       | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.25   | Customer retention                                                                                                     | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.26   | Lead sources                                                                                                           | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.27   | Lead count                                                                                                             | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.28   | Campaign results                                                                                                       | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.29   | Blog post count                                                                                                        | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.30   | Revenue progress                                                                                                       | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.31   | Busiest days                                                                                                           | `shared-f-023` |          | ✔         | ✔       |           |           |
| f-023.32   | Popular time slots                                                                                                     | `shared-f-023` |          | ✔         | ✔       |           |           |
| f-023.33   | Availability advice                                                                                                    | `shared-f-023` |          | ✔         | ✔       |           |           |
| f-023.34   | Morning briefing                                                                                                       | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.35   | Briefing bookings                                                                                                      | `shared-f-023` |          | ✔         | ✔       |           |           |
| f-023.36   | Briefing invoices                                                                                                      | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.37   | Briefing tasks                                                                                                         | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.38   | Briefing leads                                                                                                         | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.39   | Briefing flagged items                                                                                                 | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.40   | Briefing switch                                                                                                        | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.41   | Follow-up questions                                                                                                    | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.42   | Natural-sounding voice                                                                                                 | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.43   | Backup voice                                                                                                           | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-023.44   | Answer switch                                                                                                          | `shared-f-023` |          | ✔         | ✔       | ✔         |           |
| f-024      | Reviews and testimonials                                                                                               | `shared-f-024` |          | ✔         | ✔       | A         |           |
| f-025      | Customer portal                                                                                                        | `shared-f-025` |          | ✔         | ✔       | ✔         |           |
| f-026      | Clause Builder, legal acknowledgement and consent records                                                              | `shared-f-026` |          |           |         |           |           |
| f-026.1    | Clause Builder: the client's own policies and clauses, with Mybizz's suggested clauses, on the instance's public pages | `shared-f-026` | ✔        | ✔         | ✔       | ✔         |           |
| f-026.2    | Legal acknowledgement at onboarding                                                                                    | `shared-f-026` | ✔        | ✔         | ✔       | ✔         |           |
| f-026.3    | Consent records                                                                                                        | `shared-f-026` | ✔        | ✔         | ✔       | ✔         |           |
| f-026.4    | Cookie Policy and cookie banner                                                                                        | `shared-f-026` |          | ✔         | ✔       | ✔         |           |

### Public presence

| No.   | Feature                                     | Folder         | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| ----- | ------------------------------------------- | -------------- | -------- | --------- | ------- | --------- | --------- |
| f-027 | Public website: common sections and editing | `shared-f-027` |          | ✔         | ✔       | ✔         |           |
| f-028 | Landing pages                               | `shared-f-028` |          | ✔         | ✔       | ✔         |           |
| f-029 | Visual and media presentation               | `shared-f-029` |          | ✔         | ✔       | ✔         |           |
| f-030 | Blog and content                            | `shared-f-030` |          | ✔         | ✔       | ✔         |           |

### Scheduling

| No.     | Feature                                                                                                            | Folder         | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| ------- | ------------------------------------------------------------------------------------------------------------------ | -------------- | -------- | --------- | ------- | --------- | --------- |
| f-031   | Booking and scheduling: one engine on Mybizz's own tables, optional Google Calendar busy-time sync per team member | `shared-f-031` |          |           |         |           |           |
| f-031.1 | Appointments: free times per team member, meeting types, confirmations, and reminders 24 hours and 1 hour before   | `shared-f-031` | ✔        | ✔         | ✔       |           |           |
| f-031.2 | Google Calendar busy-time sync per team member                                                                     | `shared-f-031` | ✔        | ✔         | ✔       |           |           |
| f-031.3 | Group sessions and classes                                                                                         | `shared-f-031` |          | ✔         | ✔       |           |           |
| f-031.4 | Rooms and equipment booked with a booking                                                                          | `shared-f-031` |          | ✔         | ✔       |           |           |
| f-031.5 | Payment at booking: in full, by deposit or on the day, or by invoice                                                              | `shared-f-031` |          | ✔         | ✔       |           |           |
| f-031.6 | Recurring bookings                                                                                                 | `shared-f-031` | ✔        |           | ✔       |           |           |

### Money

| No.   | Feature                                                                                                                                      | Folder         | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| ----- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------- | -------- | --------- | ------- | --------- | --------- |
| f-032 | Invoicing and payments: online card and QR code by Stripe Checkout, bank transfer and cash recorded by hand, invoice terms set by the client | `shared-f-032` |          | ✔         | ✔       | ✔         |           |
| f-033 | Tax by Stripe Tax Basic: tax code per item, business tax numbers, reverse charge, inclusive or exclusive display                             | `shared-f-033` |          | ✔         | ✔       | ✔         |           |
| f-034 | System and display currencies                                                                                                                | `shared-f-034` |          | ✔         | ✔       | ✔         |           |
| f-035 | Built-in accounts and accounting exports                                                                                                     | `shared-f-035` |          | ✔         | ✔       | ✔         |           |
| f-036 | Stripe disputes                                                                                                                              | `shared-f-036` |          | ✔         | ✔       | ✔         |           |
| f-037 | Consumer protection rule sets                                                                                                                | `shared-f-037` |          | ✔         | ✔       | ✔         |           |

### Selling module

| No.   | Feature                                    | Folder         | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| ----- | ------------------------------------------ | -------------- | -------- | --------- | ------- | --------- | --------- |
| f-038 | Catalogue of physical and digital products | `shared-f-038` |          | ✔         | ✔       | ✔         |           |
| f-039 | Stock                                      | `shared-f-039` |          | ✔         | ✔       | ✔         |           |
| f-040 | Orders and counter sales                   | `shared-f-040` |          | ✔         | ✔       | ✔         |           |
| f-041 | Collection and digital downloads           | `shared-f-041` |          | ✔         | ✔       | ✔         |           |

### Shipping

| No.     | Feature                                                                                                                    | Folder         | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| ------- | -------------------------------------------------------------------------------------------------------------------------- | -------------- | -------- | --------- | ------- | --------- | --------- |
| f-042   | Shipping by Easyship: live courier rates, labels, automatic tracking, the client's own courier through Easyship or by hand | `shared-f-042` |          |           |         |           |           |
| f-042.1 | Shipping labels through the client's Easyship account, with tracking emailed and shown in the customer portal              | `shared-f-042` |          | ✔         |         | ✔         |           |
| f-042.2 | Delivery options at checkout: live courier rates, flat rates, weight bands, free over a set value                          | `shared-f-042` |          | ✔         |         | ✔         |           |
| f-042.3 | Prepaid return labels                                                                                                      | `shared-f-042` |          |           |         | ✔         |           |

### Front desk

| No.   | Feature                                                       | Folder         | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| ----- | ------------------------------------------------------------- | -------------- | -------- | --------- | ------- | --------- | --------- |
| f-043 | Knowledge, FAQs and saved replies                             | `shared-f-043` | ✔        | ✔         | ✔       | ✔         |           |
| f-044 | Webchat channel                                               | `shared-f-044` | ✔        | ✔         | ✔       | ✔         |           |
| f-045 | Voice in webchat                                              | `shared-f-045` | ✔        | ✔         | ✔       | ✔         |           |
| f-046 | WhatsApp channel                                              | `shared-f-046` | ✔        | ✔         | ✔       | ✔         |           |
| f-047 | SMS channel                                                   | `shared-f-047` | ✔        | ✔         | ✔       | ✔         |           |
| f-048 | Enquiry handling: every channel in one place, replies drafted | `shared-f-048` | ✔        | ✔         | ✔       | ✔         |           |
| f-049 | Approval modes and action queue                               | `shared-f-049` | ✔        | ✔         | ✔       | ✔         |           |

## 2. Project features

Folders in `C:\dev\dev-{slug}\{slug}-project-library\features\`.

| No.   | Feature                                                                | Folder            | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom | mb-5-mgmt |
| ----- | ---------------------------------------------------------------------- | ----------------- | -------- | --------- | ------- | --------- | --------- |
| f-050 | Membership plans                                                       | `mb-2-subs-f-050` |          | ✔         |         |           |           |
| f-051 | Recurring billing by Stripe Billing, with Direct Debit for memberships | `mb-2-subs-f-051` |          | ✔         |         |           |           |
| f-052 | Member access                                                          | `mb-2-subs-f-052` |          | ✔         |         |           |           |
| f-053 | Website layouts for membership businesses                              | `mb-2-subs-f-053` |          | ✔         |         |           |           |
| f-054 | Service catalogue                                                      | `mb-3-cs-f-054`   |          |           | ✔       |           |           |
| f-055 | Orders for delivered work                                              | `mb-3-cs-f-055`   |          |           | ✔       |           |           |
| f-056 | Session packages                                                       | `mb-3-cs-f-056`   |          |           | ✔       |           |           |
| f-057 | Time tracking                                                          | `mb-3-cs-f-057`   |          |           | ✔       |           |           |
| f-058 | Website layouts for consulting and service businesses                  | `mb-3-cs-f-058`   |          |           | ✔       |           |           |
| f-059 | Pricing and price lists                                                | `mb-4-ecom-f-059` |          |           |         | ✔         |           |
| f-060 | Cart                                                                   | `mb-4-ecom-f-060` |          |           |         | ✔         |           |
| f-061 | Checkout                                                               | `mb-4-ecom-f-061` |          |           |         | ✔         |           |
| f-062 | Storefront                                                             | `mb-4-ecom-f-062` |          |           |         | ✔         |           |
| f-063 | Returns and refunds of shipped goods                                   | `mb-4-ecom-f-063` |          |           |         | ✔         |           |
| f-064 | Discounts                                                              | `mb-4-ecom-f-064` |          |           |         | ✔         |           |
| f-065 | Delivery zones                                                         | `mb-4-ecom-f-065` |          |           |         | ✔         |           |
| f-066 | Product feeds to Google Shopping, Facebook, Instagram and TikTok       | `mb-4-ecom-f-066` |          |           |         | ✔         |           |
| f-067 | Gift cards                                                             | `mb-4-ecom-f-067` |          |           |         | ✔         |           |
| f-068 | Returns Policy and Delivery Policy clauses                             | `mb-4-ecom-f-068` |          |           |         | ✔         |           |
| f-069 | Website layouts for shops                                              | `mb-4-ecom-f-069` |          |           |         | ✔         |           |
| f-070 | Client registry and Mybizz's records                                   | `mb-5-mgmt-f-070` |          |           |         |           | ✔         |
| f-071 | Client lifecycle: new client, suspension, removal and exit             | `mb-5-mgmt-f-071` |          |           |         |           | ✔         |
| f-072 | Releases                                                               | `mb-5-mgmt-f-072` |          |           |         |           | ✔         |
| f-073 | Health monitoring and the status endpoint                              | `mb-5-mgmt-f-073` |          |           |         |           | ✔         |
| f-074 | Servers, capacity and platform access keys                             | `mb-5-mgmt-f-074` |          |           |         |           | ✔         |
| f-075 | Fair-use limits                                                        | `mb-5-mgmt-f-075` |          |           |         |           | ✔         |
| f-076 | Subscription billing and referrals by Paddle                           | `mb-5-mgmt-f-076` |          |           |         |           | ✔         |
| f-077 | Platform notifications and settings pushed to instances                | `mb-5-mgmt-f-077` |          |           |         |           | ✔         |
| f-078 | Support tickets and feedback                                           | `mb-5-mgmt-f-078` |          |           |         |           | ✔         |
| f-079 | AI and voice gateway                                                   | `mb-5-mgmt-f-079` |          |           |         |           | ✔         |
| f-080 | Audit record, incident record and messages to the developer            | `mb-5-mgmt-f-080` |          |           |         |           | ✔         |
| f-081 | Company operations                                                     | `mb-5-mgmt-f-081` |          |           |         |           | ✔         |

## Links

- **Governs:** [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) (numbering and folders).
- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-design.md) (the suite these features make up); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (the decisions of intent behind features); the shared features: [[[default:shared-features/shared-f-001/scope|f-001]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-002/scope|f-002]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-003/scope|f-003]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-004/scope|f-004]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-005/scope|f-005]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-006/scope|f-006]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-007/scope|f-007]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md); [[[default:shared-features/shared-f-008/scope|f-008]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-009/scope|f-009]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-010/scope|f-010]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md); [[[default:shared-features/shared-f-011/scope|f-011]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-012/scope|f-012]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-013/scope|f-013]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-014/scope|f-014]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-015/scope|f-015]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-016/scope|f-016]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-017/scope|f-017]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-018/scope|f-018]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-019/scope|f-019]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md); [[[default:shared-features/shared-f-020/scope|f-020]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-021/scope|f-021]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-022/scope|f-022]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-023/scope|f-023]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-024/scope|f-024]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md); [[[default:shared-features/shared-f-025/scope|f-025]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md); [[[default:shared-features/shared-f-026/scope|f-026]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-027/scope|f-027]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md); [[[default:shared-features/shared-f-028/scope|f-028]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md); [[[default:shared-features/shared-f-029/scope|f-029]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-030/scope|f-030]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md); [[[default:shared-features/shared-f-031/scope|f-031]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-032/scope|f-032]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-033/scope|f-033]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-034/scope|f-034]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-035/scope|f-035]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md); [[[default:shared-features/shared-f-036/scope|f-036]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md); [[[default:shared-features/shared-f-037/scope|f-037]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-038/scope|f-038]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md); [[[default:shared-features/shared-f-039/scope|f-039]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-040/scope|f-040]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-041/scope|f-041]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-042/scope|f-042]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md); [[[default:shared-features/shared-f-043/scope|f-043]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md); [[[default:shared-features/shared-f-044/scope|f-044]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-045/scope|f-045]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md); [[[default:shared-features/shared-f-046/scope|f-046]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-047/scope|f-047]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md); [[[default:shared-features/shared-f-048/scope|f-048]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-049/scope|f-049]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md).
- **Topics:** documents; business.
