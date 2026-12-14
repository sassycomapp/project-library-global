---
title: "mybizz-suite-design"
updated: "2026-12-14"
doc-id: "mb-d1fbfa7e"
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

1. **Four separate applications.** Each product is its own application, with its own five apps, its own client instances and its own release image. The built applications share nothing at runtime.
2. **One design.** `project-library-global` defines every global feature (`G-nn`) once. A product that uses a global feature builds that one design, in full or in the reduced form the features matrix states. A product's own features (`FDA-nn`, `SUB-nn`, `CS-nn`, `SHOP-nn`) are defined in that product's project library.
3. **Common part and trade part.** In every product, the global features form the common part and the product's own features form the trade part. The trade part may use the common part; the common part never uses the trade part, and no common table links to a trade table.
4. **Mybizz-FDA is the minimum viable product of Mybizz-CS.** Mybizz-FDA is built from the global features Mybizz-CS also uses (accounts, CRM, pipeline stages, email, lead capture, follow-up, booking, AI, Clause Builder), in reduced form, plus its own channel and approval features. A Mybizz-FDA client that moves to Mybizz-CS finds the same contacts, pipeline, booking and policies, and its data moves by the standard export and import.
5. **The selling module** (G-38 to G-41: catalogue, stock, orders and counter sales, collection and downloads) is used by Mybizz-Subs, Mybizz-CS and Mybizz-Ecom. **Shipping** (G-42) is used by Mybizz-Subs (subscription boxes) and Mybizz-Ecom. Carts, the storefront and the other shop-only features stay in Mybizz-Ecom.
6. **Recurring billing** belongs to Mybizz-Subs alone (SUB-02). Mybizz-CS and Mybizz-Ecom sell services, packages, orders and quotes, never subscriptions.

## 3. Order of work and build method

1. **Scoping.** All four products are scoped in full, and the one schema is completed, before the Mybizz-CS build resumes.
2. **Build.** Mybizz-CS is built to completion and shelved. Mybizz-FDA is built alongside it, taking each global feature's design, and the proven code of Mybizz-CS's App 1, as its starting point (section 3.1).
3. **Then:** Mybizz-Ecom is developed, then Mybizz-Subs.
4. **App 5** (`mb-5-mgmt`) is built after the four projects, by its own PDLF run.
5. **Launch.** No client is taken on until the four projects and App 5 are built and tested together in the live environment.

### 3.1 Build method

1. **One PDLF instance per application.** Each application is built by its own PDLF run in its own Claude session. A session writes only to its own application's repositories.
2. **At most two builds at once:** Mybizz-CS and Mybizz-FDA. Two keeps every build reviewable by David and within the token budget.
3. **Mybizz-CS resumes first.** It re-runs its PDLF run from Step 12, because the Step 12 to 22 outputs predate the suite design: David reopens `concept-locked` and `domain-locked`, and the orchestrator re-runs Steps 12 to 22 by the re-run procedure of PDLF Step 1 (`a01-reference.md`, section 6); Step 11 stands. After Step 22 it applies its schema migration (`schema-migration-log.md`, rows of 2026-12-08, 2026-12-11 and 2026-12-13, as the re-run left them; `master-task-list.md`, mb-3-cs task 2), then continues at Step 23. Each global feature it finishes, with its tests passing, becomes the reference code for that feature.
4. **Mybizz-FDA runs alongside.** It enters PDLF at Step 3 and builds its own features (FDA-01 to FDA-07) at once, because they depend on no other application. It builds each global feature after Mybizz-CS has finished that feature, by copying Mybizz-CS's code into its own App 1 and reducing it to the form `mb-1-fda-concept.md` states. No code is shared at runtime.
5. **Mybizz-Ecom starts when Mybizz-CS is complete**, taking the common part and the selling module from Mybizz-CS's code in the same way. **Mybizz-Subs starts when Mybizz-Ecom is complete**, because it also takes shipping (G-42) from Mybizz-Ecom.
6. **One home for every global change.** A build that finds a global design must change writes the change to `project-library-global` first (feature register, suite design, schema), as one change at a time, then applies it to its own application. Every other application takes the change at its next release. Once any client instance is live, schema changes are additive only (section 4).
7. **Commits.** Each session leaves its repositories at a clean stopping point; David runs `commit-all.sh` only while no session is writing.

## 4. One schema

1. `authoritative-schema.md` holds every table and column of every product. Each table belongs to one global feature or one product feature, named in the schema by its register number.
2. Each product selects the tables and columns it uses, in its own `docs-local/{slug}-schema-scope.md`. A table is identical in every product that selects it.
3. The schema is complete before the Mybizz-CS build resumes. After go-live, a release may only add tables and optional columns; it never removes, renames or retypes a table or column, because each client's App Server applies the change to that client's own database at the next start, and a breaking change would destroy data or stop every instance at once (decision 6, `spec-deployment.md` section 5). The design aims for a schema that needs no change after go-live.

## 5. Common design rules

### 5.1 Payments and tax

1. Stripe Payments is the only online payment provider, on the client's own Stripe account, through a restricted key held in the Vault. Stripe Connect is never used.
2. The ways a customer pays: online by credit or debit card on Stripe Checkout; at the counter by a QR code that opens Stripe Checkout on the customer's own phone; by bank transfer to the client's own bank account; in cash. Bank transfers and cash are recorded by a team member. No card readers.
3. The client may give any invoice terms (for example 30 days net), with overdue reminders. Mybizz offers no credit applications, credit accounts or credit limits.
4. Tax is worked out by Stripe Tax Basic only. Every sale is recorded in Stripe Tax exactly once. Mybizz does not offer, set up or rely on Stripe Tax Complete. Tax registration, returns and payment are the client's own responsibility.
5. Mybizz-FDA takes no payments.

### 5.2 AI

One AI layer in the application code serves every product. Platform applications use Mybizz's keys, reached through App 5, within fair-use limits. AI solutions use the client's own OpenRouter key, held in the client's Vault. Voice transcription runs on Mybizz's Groq account in every product. No product's core work depends on the AI.

### 5.3 Email

One email feature on Amazon SES, paid by Mybizz, with two inbound modes:

- **Domain mailboxes** (platform applications): unlimited addresses on the client's own domain, a team inbox, and marketing email.
- **Forwarding** (Mybizz-FDA): the client forwards enquiries to a unique inbound address; replies go from the client's verified domain, or from a Mybizz-FDA address with the client's reply address. One to one only.

### 5.4 Booking

One booking engine on Mybizz's own tables: services or meeting types, availability rules and exceptions, bookings, and reminders. Each team member may connect a Google Calendar, whose busy times block availability and to which bookings are written. Mybizz-FDA uses the reduced form: meetings only.

### 5.5 Website

Mybizz-Subs, Mybizz-CS and Mybizz-Ecom share one website feature: the page sections, on-page editing, landing pages, blog and media. Each product has its own layouts and templates (`SUB-04`, `CS-05`, `ECOM-12`). Mybizz-FDA serves no client website: its web form and webchat are placed on the client's own website.

### 5.6 Legal

Every product applies the Clause Builder. The client is solely responsible for its own policies and acknowledges this at onboarding; Mybizz supplies the clause library and never dictates policy. Mybizz-FDA publishes the client's Privacy Policy and Terms on the instance's own public pages, linked from the web form and webchat.

### 5.7 Shipping

1. Shipping runs through one aggregator, Easyship, built into every instance that ships. The client opens its own free Easyship account and pastes its API token into Settings once; the token is held in the Vault. Mybizz never opens, holds or pays for a client's shipping account.
2. Checkout shows live courier rates; a team member buys and prints the label from the order; Easyship's tracking updates reach the instance, the customer receives the tracking link by email, and the customer portal shows the parcel's progress.
3. A client uses its own courier account by linking it inside Easyship, or, for a courier Easyship does not reach, by typing the courier name and tracking number by hand. Mybizz connects to no courier directly.

### 5.8 Sign-in, support and backups

- Two-factor authentication for every team member in every product.
- The Help button opens a support ticket or feedback in App 5, in every product.
- 7 daily and 4 weekly backups in the client's own R2 bucket, in every product.

## 6. Where documents live

| Content | Home |
|---|---|
| Global feature definitions, the suite design, the register, the schema, common specifications, ADRs and policies | `project-library-global` |
| A product's concept, own features, schema scope, architecture documents and product ADRs | That product's project library, `docs-local` and `adr-local` |
| Help files that travel with the application | The code repository's `theme/assets/docs` |
| Business and marketing documents | `C:\data-mybizz-mgt` |
