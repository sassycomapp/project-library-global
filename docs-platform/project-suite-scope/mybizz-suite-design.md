---
title: "mybizz-suite-design"
updated: "2026-12-28"
doc-id: "mb-d1fbfa7e"
type: specification
tags: ["business", "documents"]
aliases: ["mb-d1fbfa7e"]
---
# Mybizz Project Suite — Design

## 1. The suite

| Slug | Product | Serves | Kind | Price |
|---|---|---|---|---|
| `mb-1-fda` | Mybizz-FDA, Mybizz Front Desk Assistant | Consulting and service businesses: an AI front desk that answers every enquiry, books the meeting and follows up | AI solution | £45 a month; no annual plan |
| `mb-2-subs` | Mybizz-Subs, Mybizz Subscriptions Platform | Businesses whose income is recurring memberships and subscriptions | Platform application | £119 a month or £1,190 a year |
| `mb-3-cs` | Mybizz-CS, Mybizz Consulting and Services | Consulting and service businesses: the whole business in one system | Platform application | £119 a month or £1,190 a year |
| `mb-4-ecom` | Mybizz-Ecom, Mybizz e-commerce platform | Businesses that sell goods online and at the counter | Platform application | £119 a month or £1,190 a year |

- **Enterprise plan:** a client of any platform application whose load outgrows a shared server moves to a dedicated Hetzner server, at £299 a month or £2,990 a year, running the same release image with no custom features.
- **Referral concession:** a client of a platform application who refers a new client that signs up for an annual subscription receives one free month on the referring client's next annual subscription, per referred client, up to 5 referred clients. Not for AI solutions or the Enterprise plan.
- **Selling to clients:** Mybizz-Live sells every subscription through Paddle.com. Clients never sell through Paddle.com.

## 2. How the products relate

1. **Four separate applications.** Each product is its own application, with its own design, its own five apps, its own client instances and its own release image. No application takes design, architecture or code from another, and the built applications share nothing at runtime.
2. **One design.** Every feature, its number and its folder follow [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md); the feature register, [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md), records which product uses or adapts each. A shared feature is designed once in `project-library-global/shared-features`. A product that uses it builds that one design, whole or in the parts the register gives it. A product's own features, and its adaptation of a shared feature, are in that product's library, in `features`. An adaptation holds only what the product adds, and becomes shared only when two or more products need it.
3. **Common part and trade part.** In every product, the global features form the common part and the product's own features form the trade part. The trade part may use the common part; the common part never uses the trade part, and no common table links to a trade table.
4. **Mybizz-FDA and Mybizz-CS.** Mybizz-FDA builds the global features it shares with Mybizz-CS (accounts, CRM, pipeline stages, email, lead capture, follow-up, booking, AI, Clause Builder) from their designs in `project-library-global`, in reduced form. The front desk features (f-043 to f-049: knowledge and saved replies, webchat, voice in webchat, WhatsApp, SMS, enquiry handling, approval modes and the action queue) are shared by all four products (decision 17). Because both build the same designs, a Mybizz-FDA client that moves to Mybizz-CS finds the same contacts, pipeline, booking and policies, and its data moves by the standard export and import.
5. **The selling module** (f-038 to f-041: catalogue, stock, orders and counter sales, collection and downloads) is used by Mybizz-Subs, Mybizz-CS and Mybizz-Ecom. **Shipping** (f-042) is used by Mybizz-Subs (subscription boxes) and Mybizz-Ecom. Carts, the storefront and the other Ecom-only features stay in Mybizz-Ecom.
6. **Recurring billing** belongs to Mybizz-Subs alone (f-051). Mybizz-CS and Mybizz-Ecom sell services, packages, orders and quotes, never subscriptions.

## 3. Build method

1. **One PDLF instance per application.** Each application is built by its own PDLF run in its own Claude session. A session writes only to its own application's repositories.
2. **One build at a time, in number order.** The applications are built one after another: `mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`, then `mb-5-mgmt`. One at a time keeps every build reviewable by David and within the token budget.
3. **Order of scoping and building.** Work runs in seven stages, each complete before the next starts:
   1. The four products (`mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`) are scoped and designed, each in its own project library.
   2. `mb-5-mgmt` is scoped as fully as possible, including how it works with each of the four products, because many global features serve Mgmt.
   3. Every global feature is designed once in `project-library-global`, in the Projects-Global workspace, with its shared acceptance tests, and the one schema (section 4) is completed.
   4. The four products are built, one at a time in number order, each from the global designs.
   5. A standards audit in the Projects-Global workspace checks each product against the global designs and the shared acceptance tests, and checks the four products against each other.
   6. `mb-5-mgmt`'s scope is adjusted from the audit findings, then `mb-5-mgmt` is built.
   7. All five applications are set up and tested together. Marketing starts only when all five work.
4. **Every application builds from the global designs.** Each application builds every global feature it uses from that feature's one design in `project-library-global`, in its own App 1, in the form its concept states. No design or code passes from one application to another.
5. **One home for every global change.** A build that finds a global design must change writes the change to `project-library-global` first (feature register, suite design, schema), as one change at a time, then applies it to its own application. Every other application takes the change at its next release. Once any client instance is live, schema changes are additive only (section 4).
6. **Commits.** Each session leaves its repositories at a clean stopping point; David runs `commit-all.sh` only while no session is writing.

## 4. One schema

1. Each table belongs to one feature and is defined once, in that feature's `{folder}-schema.md` ([[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md)). `authoritative-schema.md` holds the rules every table follows, the column types and the tables no feature owns.
2. Each product applies every table of each feature and part the register gives it, whole, with all of its columns. A table is identical in every product that applies it.
3. The schema is complete before any application is built. After go-live, a release may only add tables and optional columns; it never removes, renames or retypes a table or column, because each client's App Server applies the change to that client's own database at the next start, and a breaking change would destroy data or stop every instance at once (decision 6, `spec-deployment.md` section 5). The design aims for a schema that needs no change after go-live.

## 5. Common design rules

### 5.1 Payments and tax

1. Stripe Payments is the only online payment provider, on the client's own Stripe account, through a restricted key held in the Vault. Stripe Connect is never used.
2. The ways a customer pays: online by credit or debit card on Stripe Checkout; at the counter by a QR code that opens Stripe Checkout on the customer's own phone; by bank transfer to the client's own bank account; in cash. Bank transfers and cash are recorded by a team member. No card readers.
3. The client may give any invoice terms (for example 30 days net), with overdue reminders. Mybizz offers no credit applications, credit accounts or credit limits.
4. Tax is worked out by Stripe Tax Basic only. Every sale is recorded in Stripe Tax exactly once. Mybizz does not offer, set up or rely on Stripe Tax Complete. Tax registration, returns and payment are the client's own responsibility.
5. Mybizz-FDA takes no payments.

### 5.2 AI

One AI layer in the application code serves every product. Platform applications use Mybizz's keys through Mgmt's AI and voice gateway (`mb-5-mgmt` f-079), which holds the keys, within fair-use limits; no Mybizz AI or voice key is held in a client instance. AI solutions use the client's own OpenRouter key, held in the client's Vault. Voice transcription runs on Mybizz's Groq account in every product. No product's core work depends on the AI.

**Voice (decisions 21, 26 and 50).** Every spoken answer, in every product, is given in the listener's language: WhatsUp (f-023) speaks the team member's own language, and the website chat (f-045) speaks the language the reply is written in: English, French, German, Spanish or Italian. Groq Whisper understands the speech; Amazon Polly's neural voices, in Mybizz's Amazon account in `eu-west-1`, speak the answer: the client's chosen voice speaks the business language, and each other language has its own standard voice. Polly is reached the same way as Groq in each product and paid by Mybizz. If Polly does not answer, or the client's AI and voice cap is reached, the device's own voice speaks the answer in the same language. No voice is ever cloned or imitated.

### 5.3 Email

One email feature on Amazon SES, paid by Mybizz, with two inbound modes:

- **Forwarding** (every product): the client keeps its existing mailbox and forwards enquiries to a unique inbound address; replies go from the client's verified domain, or from a product address with the client's reply address. In Mybizz-FDA, one to one only (decision 16).
- **Domain mailboxes** (platform applications): the client moves its domain's mail record to Amazon SES and gets unlimited addresses on its own domain, a team inbox, and marketing email. Each client of a platform application uses forwarding or domain mailboxes, as it chooses.

### 5.4 Booking

One booking engine on Mybizz's own tables: services or meeting types, availability rules and exceptions, bookings, and reminders. Each team member may connect a Google Calendar, whose busy times block availability; bookings are written to a "Mybizz bookings" calendar made in that Google account. Mybizz-FDA uses the reduced form: meetings only.

### 5.5 Website

Mybizz-Subs, Mybizz-CS and Mybizz-Ecom share one website feature: the page sections, on-page editing, landing pages, blog and media. Each product has its own layouts and templates (`f-053`, `f-058`, `f-069`). Mybizz-FDA serves no client website: its web form and webchat are placed on the client's own website.

### 5.6 Legal

Every product applies the Clause Builder. The client is solely responsible for its own policies and acknowledges this at onboarding; Mybizz supplies the clause library and never dictates policy. Mybizz-FDA publishes the client's Privacy Policy and Terms on the instance's own public pages, linked from the web form and webchat.

### 5.7 Shipping

1. Shipping runs through one aggregator, Easyship, built into every instance that ships. The client opens its own free Easyship account and pastes its API token into Settings once; the token is held in the Vault. Mybizz never opens, holds or pays for a client's shipping account.
2. Checkout shows live courier rates; a team member buys and prints the label from the order; Easyship's tracking updates reach the instance, the customer receives the tracking link by email, and the customer portal shows the parcel's progress.
3. A client uses its own courier account by linking it inside Easyship, or, for a courier Easyship does not reach, by typing the courier name and tracking number by hand. Mybizz connects to no courier directly.

### 5.8 Sign-in, support and backups

- Accounts, roles, sign-in and the audit trail follow f-001 in every product.
- The Help button opens a support ticket or feedback in Mgmt, in every product.
- 7 daily and 4 weekly backups in the client's own R2 bucket, in every product.

## 6. Where documents live

| Content | Home |
|---|---|
| Shared features, one folder each | `project-library-global/shared-features` |
| The suite design, the register, the schema, and specifications, ADRs and policies that span several features | `project-library-global` |
| A product's own features and its adaptations of shared features, one folder each | That product's project library, `features` |
| A product's concept, architecture documents, and decisions about the product as a whole | That product's project library, `docs-local` and `adr-local` |
| Help files that travel with the application | The code repository's `theme/assets/docs` |
| Business and marketing documents | `C:\data-mybizz-mgt` |

## Links

- **Governs:** [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (prices and plans); [[[default:adr-global/adr-common-architecture-across-mybizz-applications]]](C:/dev/project-library-global/adr-global/adr-common-architecture-across-mybizz-applications.md) (common aspects); [[[default:adr-global/adr-common-and-trade-modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md) (common and trade parts); [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) (where feature facts live).
- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (every feature and its products); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decisions of intent); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (the one schema).
- **Topics:** business; documents.
