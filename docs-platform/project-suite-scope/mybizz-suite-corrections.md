---
title: "mybizz-suite-corrections"
updated: "2026-12-28"
doc-id: "mb-5adbb3f4"
type: specification
tags: ["documents", "business"]
aliases: ["mb-5adbb3f4"]
---
# Mybizz Project Suite — Corrections

Every conflict between the existing documents and the suite design, one numbered item per subject, with the files it touches and the correction. Status is `open`, `decided` (correction fixed, waiting to be applied) or `applied`. Every applied correction is in the files named; `mybizz-schema-impact.md` lists the schema changes. Items waiting on David's intent name the question in `mybizz-suite-decisions.md`.

## 1. Payments and tax

| # | Conflict | Files | Correction | Status |
|---|---|---|---|---|
| 1.1 | A Stripe smart card reader is offered at the counter. No card readers are used. | `adr-shared-selling-module.md`, `authoritative-schema.md`, `mb-3-cs-concept.md`, `mb-3-cs-feature-list.md`, `mb-4-ecom-commerce-feature-list.md`, `mb-4-ecom-commerce-lifecycles.md`, `pol-stripe-payments-and-tax.md`, `spec-stripe-payments-and-tax.md`, `stripe-client-notices.md`, `stripe-config.md`, `stripe-explainer.md`, `stripe-reference.md` | Remove the card reader and every Stripe Terminal element (reader, location, reader tables and columns). Counter card payment is the QR code that opens Stripe Checkout on the customer's phone. | applied |
| 1.2 | Cheque is a recorded payment method. The agreed methods are online card, QR code, bank transfer and cash. | `adr-shared-selling-module.md`, `adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md`, `authoritative-schema.md`, `GLOSSARY.md`, `mb-3-cs-architecture-reference.md`, `mb-3-cs-concept.md`, `mb-3-cs-feature-list.md`, `pol-stripe-payments-and-tax.md`, `spec-accounting-implementation.md`, `spec-integration.md`, `spec-stripe-payments-and-tax.md`, `statutory-justification-register.md`, `stripe-config.md`, `stripe-explainer.md`, `stripe-reference.md`, `user-flows.md` | Remove cheque (decision 2). | applied |
| 1.3 | Stripe Tax Complete is described as "the client's own choice", and an ADR title names its delegation. Mybizz works with Stripe Tax Basic only. | `adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation.md` (title and file name), `b16-financial-realignment.md`, `mb-3-cs-concept.md` (9.5), `mybizz-stripe-research.md`, `pol-stripe-payments-and-tax.md`, `spec-stripe-payments-and-tax.md`, `statutory-justification-register.md`, `stripe-client-notices.md`, `stripe-config.md`, `stripe-explainer.md` (8), `stripe-learnings.md`, `stripe-reference.md` | "Mybizz works only with Stripe Tax Basic. Mybizz does not offer, set up or rely on Stripe Tax Complete. Tax registration, returns and payment are the client's own responsibility." (decision 3). The ADR is renamed `adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md`, and every link to it follows. | applied |
| 1.4 | Mybizz-Ecom offers credit applications, credit accounts and credit limits. Mybizz offers no credit facilities; invoice terms (for example 30 days net) are a common feature. | `mb-4-ecom-concept.md` (5, 6, 8), `mb-4-ecom-commerce-feature-list.md` (F-S05, F-S13), `mb-4-ecom-commerce-lifecycles.md`, `mb-4-ecom-architecture-report.md`, `mb-4-ecom-schema-scope.md`, `authoritative-schema.md`, `adr-shared-selling-module.md` | Remove F-S13 and its tables and columns. "Pay on invoice" at checkout uses the common invoice terms, which the client may allow per customer. | applied |
| 1.5 | Mybizz-Ecom states "the shop's own tax tables" with a tax responsibility dialog, and "two payment providers". | `mb-4-ecom-concept.md` (5, 13) | Remove both. Stripe Tax is the only tax calculation; Stripe is the only online payment provider. | applied |
| 1.6 | Mybizz-CS's cost table claims "payments through any gateway". | `mb-3-cs-concept.md` (6.2) | Replace with "no Mybizz fee on payments; Stripe's own fees only". | applied |

| 1.7 | Shipping uses two aggregators, Sendcloud (UK, EU) and Shippo (US, Canada), as a Mybizz-Ecom feature. | `mb-4-ecom-concept.md`, `mb-4-ecom-commerce-feature-list.md`, `mb-4-ecom-commerce-lifecycles.md`, `mb-4-ecom-architecture-report.md`, `mb-4-ecom-schema-scope.md`, `authoritative-schema.md` | One aggregator, Easyship, as global feature f-042, used by Mybizz-Subs and Mybizz-Ecom (decision 10). Provider values `sendcloud` / `shippo` become `easyship`. | applied |
| 1.8 | Direct Debit is not offered. | `mb-2-subs-concept.md` | Direct Debit (Bacs, SEPA, ACH, pre-authorised debit) through Stripe for recurring memberships only (decision 9). | applied |

## 2. Prices and plans

| # | Conflict | Files | Correction | Status |
|---|---|---|---|---|
| 2.1 | "Every client pays the same price, £119 a month". | `pol-common-aspects-for-mybizz-anvil-applications.md` (2) | State the suite price list: platform applications £119 a month or £1,190 a year; AI solutions £45 a month, no annual plan; Enterprise £299 a month or £2,990 a year. | applied |
| 2.2 | Enterprise is defined only for Mybizz-Ecom and only monthly. | `mb-4-ecom-concept.md` (7), `adr-tiers-model.md` | Enterprise becomes a suite-wide hosting plan, £299 a month or £2,990 a year, for every platform application, not AI solutions (decision 4); its definition moves to `project-library-global`. | applied |
| 2.3 | The referral concession is stated only in Mybizz-CS. | `mb-3-cs-concept.md` (F-37), `shared-features/shared-f-013/specification.md` | One suite rule in `project-library-global`: platform applications only; one free month on the next annual subscription per referred new annual client, at most 5. | applied |

## 3. Suite structure

| # | Conflict | Files | Correction | Status |
|---|---|---|---|---|
| 3.1 | The common-architecture ADR names `mb-1-edu` and `mb-5-hosp`. | `adr-common-architecture-across-mybizz-applications.md` | Suite: `mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`. | applied |
| 3.2 | The common part is "defined by the project template when Mybizz-CS is finished", and Mybizz-Ecom is built after Mybizz-CS from the template. | `mb-4-ecom-concept.md` (6, 11), `mb-4-ecom-commerce-feature-list.md`, `mb-4-ecom-schema-scope.md`, `adr-shared-selling-module.md`, `adr-common-feature-reads-trade-data.md` | The common part is defined in `project-library-global` (feature register and suite design); every product is scoped before the Mybizz-CS build resumes. | applied |
| 3.3 | Feature numbers clash: Mybizz-CS F-01 to F-37 and Mybizz-FDA F-01 to F-22 reuse numbers for different features. | All concepts, feature lists, architecture documents, schema scopes, `authoritative-schema.md` | One suite-wide feature register; every document cites register numbers. | applied |
| 3.4 | `mybizz-structure.md` calls Mybizz-FDA "principally a CRM" and gives no suite list. Outside `C:\dev`: needs David's permission. | `C:\mybizz\mybizz-os-docs\os-reference-docs\mybizz-structure.md` | "Mybizz Front Desk Assistant, an AI front desk"; suite list with states. | applied |

## 4. One feature, one design (Mybizz-FDA against Mybizz-CS)

| # | Conflict | Files | Correction | Status |
|---|---|---|---|---|
| 4.1 | Booking: Mybizz-FDA books on each team member's Google Calendar; Mybizz-CS books on its own availability tables, with no calendar sync. | `mb-1-fda-concept.md` (F-13), `mb-1-fda-architecture-*.md`, `mb-3-cs-concept.md` (F-11), `mb-3-cs-architecture-reference.md`, `authoritative-schema.md` | One booking engine on Mybizz's own tables, with optional Google Calendar busy-time sync per team member, in every product that books. Mybizz-FDA uses the reduced form (meetings only). | applied |
| 4.2 | AI: Mybizz-CS routes AI through Mgmt on Mybizz's keys (Groq); Mybizz-FDA uses the client's own OpenRouter key. | `mb-1-fda-concept.md` (F-15), `mb-1-fda-architecture-*.md`, `mb-1-fda-feature-list.md`, `legal-policies.md`, `mb-3-cs-architecture-reference.md`, `authoritative-schema.md` | One AI layer in the application code. Platform applications use Mybizz's keys, reached through Mgmt, within fair-use limits; AI solutions use the client's own OpenRouter key, held in the client's Vault, through the same layer; voice transcription runs on Mybizz's Groq account in both (decision 1). | applied |
| 4.3 | Email: Mybizz-FDA receives forwarded mail at a unique address and may send without a client domain; Mybizz-CS runs full mailboxes on the client's own domain. | `mb-1-fda-concept.md` (F-04), `mb-3-cs-concept.md` (F-18), architecture documents | One email feature on Amazon SES with two inbound modes: forwarding (Mybizz-FDA) and domain mailboxes (platform applications). | applied |
| 4.4 | Sign-in: Mybizz-FDA requires two-factor authentication for every team member; Mybizz-CS asks for it only at the Vault. Mybizz's standard is 2FA throughout. | `mb-3-cs-concept.md` (F-01), `mb-3-cs-architecture-reference.md` | Two-factor authentication for every team member in every product. | applied |
| 4.5 | Support: Mybizz-FDA support is by email; Mybizz-CS has a Help button that opens a ticket in Mgmt. | `mb-1-fda-concept.md` (12) | One support feature: the Help button and Mgmt tickets, in every product. | applied |
| 4.6 | Backups: Mybizz-FDA keeps nightly backups; Mybizz-CS keeps 7 daily and 4 weekly. | `mb-1-fda-concept.md` (F-17) | One rule: 7 daily and 4 weekly backups in the client's R2 bucket. | applied |
| 4.7 | Clause Builder: Mybizz-FDA supplies fixed notice wording in the setup wizard. Every client sets its own policies. | `mb-1-fda-concept.md` (F-02, 12), `mb-1-fda-feature-list.md`, `mb-1-fda-architecture-*.md`, `mb-1-fda-schema-scope.md` | Mybizz-FDA applies the Clause Builder; the client's Privacy Policy and Terms are published on the instance's own public pages and linked from the web form and webchat. | applied |

## 5. Minor

| # | Conflict | Files | Correction | Status |
|---|---|---|---|---|
| 5.1 | Example prices in rand (R450, R3,500). | `mb-3-cs-concept.md` (F-10) | Examples in GBP. | applied |

## Links

- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (the decisions that settle corrections); [[[default:docs-platform/project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-design.md) (the suite design); [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (feature numbers).
- **Topics:** documents; business.
