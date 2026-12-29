---
title: "mybizz-suite-redesign-brief"
updated: "2026-12-28"
doc-id: "mb-73dd9fce"
type: specification
tags: ["business", "documents"]
aliases: ["mb-73dd9fce"]
---
# Mybizz Project Suite Redesign — Brief

## 1. Task

Claude is the engineer, designer and architect of the Mybizz project suite. Claude designs the four applications and how they fit together as Claude judges they should work, following David's intent as set out in his documents and decisions. Claude gives one engineered design, never options, and asks David only about intent; David welcomes questions of intent.

The task includes rectifying every document in every project library, and in `project-library-global`, to support the new scopes. Write permission covers the whole of `C:\dev`. A correction needed outside `C:\dev` (for example `C:\mybizz\mybizz-os-docs\os-reference-docs\mybizz-structure.md`) is listed for David's permission, never made unasked.

At the end of this task all four products are fully scoped and ready to build.

The following task is the development of the applications through PDLF. Claude decides the method: several PDLF instances may run at once, each in its own Claude session, and a product may wait while another is built. The method is set in section 3 of `mybizz-suite-design.md` at the end of phase (d).

Claude may create the `mb-2-subs-project-library` git repository when it is needed.

## 2. The suite

| Slug | Name | State |
|---|---|---|
| `mb-1-fda` | Mybizz-FDA, Mybizz Front Desk Assistant (AI front desk) | Scoped. |
| `mb-2-subs` | Mybizz-Subs, Mybizz Subscriptions Platform | Not started; scoped from nothing. |
| `mb-3-cs` | Mybizz-CS, Mybizz Consulting and Services | In development. |
| `mb-4-ecom` | Mybizz-Ecom, Mybizz e-commerce platform | Partly scoped. |

`mb-1-edu` was replaced by `mb-1-fda`. `mb-5-hosp` is discontinued.

Every product is fully scoped before the Mybizz-CS build continues, so that the common part and the one schema are designed and finalised first.

## 3. Fixed rules

1. Four separate verticals, four separate applications. The built applications share nothing. `project-library-global` is guidance only: it holds what is common; each project library holds only what is unique to its application.
2. One feature, one design. No different versions of the same thing across products.
3. One authoritative schema for all four applications. Each application selects only the tables and columns it uses, recorded in its schema scope file. After go-live no schema change is possible in any client instance, so the schema is complete before the build resumes.
4. Five-app structure, never multi-tenant; one database and one R2 bucket per client. App 4 holds no code.
5. The only documents that travel with an application are those in its code repository's `theme/assets/docs` (help files). Every project-library document describes the application, mandates specifications, records decisions, or guides the PDLF build.
6. Prices. Platform applications (Mybizz-CS, Mybizz-Subs, Mybizz-Ecom): £119 a month or £1,190 a year. AI solutions (Mybizz-FDA): £45 a month, no annual plan. Enterprise (upgraded Hetzner hosting): £299 a month or £2,990 a year.
7. Referral concession. A subscriber to a platform application who refers a new client that signs up for an annual subscription receives one free month on the subscriber's next annual subscription, per referred client, up to 5 referred clients (at most 5 free months). Not for AI solutions or Enterprise.
8. Mybizz-Live sells subscriptions to its clients through Paddle.com. Clients never sell through Paddle.com.
9. Client instances use Stripe Payments and Stripe Tax Basic only: no Stripe Connect, no Stripe Tax Complete. The documented Stripe research is applied exactly (`docs-platform/stripe-*.md`, `mybizz-stripe-research.md`, the Stripe ADRs, policy and specification). This subject is delicate.
10. Payment methods: online credit or debit card; QR code at the point of sale (Stripe Checkout on the customer's phone); bank transfer to the client's own account; cash. No card readers. The client may offer invoice terms (for example 30 days net). No credit applications, credit accounts or credit limits.
11. Mybizz-FDA takes no payments.
12. The Clause Builder applies to all four products, Mybizz-FDA included: each client sets its own policies for its own customers; Mybizz never dictates them.
13. Website and landing pages are common to Mybizz-CS, Mybizz-Ecom and Mybizz-Subs, with layouts and templates of their own for each business. Mybizz-FDA has no client website.
14. Brand, five languages, security target (`test-suite/ts-method.md` section 1) and the `m3-custom-theme` rules apply unchanged.

## 4. Sources

- `C:\mybizz\mybizz-os-docs\os-reference-docs\mybizz-structure.md`.
- Concept and scoping documents of each project library (`docs-local`).
- `project-library-global`: `adr-global`, `policy-global`, `specifications-global`, `docs-platform` (`authoritative-schema.md` first). Excluded: `anvil-docs`, `test-suite`, `rules-cupcake-global` and everything PDLF.

## 5. Deliverables

Working documents, in `project-library-global/docs-platform/project-suite-scope/`:

1. `mybizz-features-matrix.md` — every feature against every product, every cell decided.
2. `mybizz-feature-register.md` — one suite-wide feature numbering: one number, one name, one home per feature.
3. `mybizz-suite-design.md` — the suite as one design: each product's purpose, the common part, each trade part, how the products relate.
4. `mybizz-schema-impact.md` — the changes to `authoritative-schema.md` and each product's selection.
5. `mybizz-suite-corrections.md` — one numbered item per conflicting document, with its correction and its status.
6. `mybizz-suite-decisions.md` — numbered questions of intent for David, each with Claude's recommended answer and reason.

Resolved aspects then move to their final homes: `docs-platform` and the other folders of `project-library-global` for what is common, `docs-local` of the one project library for what is unique. The Mybizz-Subs concept is written as `mb-2-subs-concept.md` in `mb-2-subs-project-library/docs-local`.

## 6. Method

1. A backup tag, `backup-pre-suite-redesign-2026-12-11`, locks the state of every `C:\dev` repository on GitHub before any redesign work.
2. Phases, each ending with a short report to David: (a) read and list conflicts; (b) feature register, matrix and suite design; (c) Mybizz-Subs concept; (d) schema impact, corrections applied to every project library, decisions.
3. Every fact is validated at its source file. GBrain is advisory.
4. Lowercase kebab-case names, except where that causes a functional problem. Speech-to-text errors are corrected silently.
5. No commits or pushes by Claude; David runs them in WSL while Claude is idle.

## Links

- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-design.md) (the design that results); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (David's decisions); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (the one schema).
- **Topics:** business; documents.
