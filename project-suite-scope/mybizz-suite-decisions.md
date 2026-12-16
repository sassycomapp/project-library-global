---
title: "mybizz-suite-decisions"
updated: "2026-12-16"
doc-id: "mb-e350d0b2"
---
# Mybizz Project Suite — Decisions of Intent

Questions of intent for David, each with Claude's recommended answer and reason. David's answer is recorded under each question; the corrections it settles are named.

## 1. Who pays for AI

**Question:** Mybizz-CS runs AI on Mybizz's own keys, paid by Mybizz through Mgmt. Mybizz-FDA makes the client bring and pay for its own OpenRouter key. Is that difference intended, by price: platform applications include AI, AI solutions do not?

**Recommended:** yes. One AI layer serves every product. Platform applications (£119) use Mybizz's keys through Mgmt, inside fair-use limits. AI solutions (£45) use the client's own key through the same layer, because AI use is the product's main cost and £45 cannot carry it. Voice transcription stays on Mybizz's Groq account in both.

**Settles:** correction 4.2.

**Answer:** Agreed, 2026-12-11.

## 2. Cheque payments

**Question:** the documents record cheque as a payment method. The agreed list is online card, QR code, bank transfer and cash. Is cheque removed?

**Recommended:** removed. Cheques are fading in every target market, and one short list keeps one rule.

**Settles:** correction 1.2.

**Answer:** Agreed, 2026-12-11.

## 3. Stripe Tax Complete

**Question:** the client owns its Stripe account, so Mybizz cannot stop it buying Stripe Tax Complete from Stripe. What do the documents say?

**Recommended:** "Mybizz works only with Stripe Tax Basic. Mybizz does not offer, set up or rely on Stripe Tax Complete. Tax registration, returns and payment are the client's own responsibility." Nothing in Mybizz depends on Tax Complete, and the client is never steered to it.

**Settles:** correction 1.3.

**Answer:** Agreed, 2026-12-11.

## 4. Enterprise hosting

**Question:** the Enterprise plan (£299 a month, £2,990 a year, a dedicated Hetzner server) is defined only for Mybizz-Ecom. Which products may a client take it on?

**Recommended:** every platform application (Mybizz-CS, Mybizz-Subs, Mybizz-Ecom); not AI solutions. A large consulting practice or subscription business can outgrow a shared server as a shop can; Mybizz-FDA's load is small.

**Settles:** correction 2.2.

**Answer:** Agreed, 2026-12-11.

## 5. What Mybizz-Subs is for

**Question:** Mybizz-Subs takes the recurring billing that Mybizz-CS and Mybizz-Ecom leave out. Which businesses does Mybizz-Subs serve?

**Recommended:** businesses whose income is recurring memberships and subscriptions: gyms and studios with memberships, clubs and associations, membership communities and online courses, subscription boxes, and retainer-based services. Mybizz-Subs takes recurring payments through Stripe Billing on the client's own Stripe account, manages members and their access, and shares the common part and the website with its own layouts.

**Settles:** the Mybizz-Subs concept.

**Answer:** Agreed, 2026-12-11.

## 6. Schema changes after go-live

**Question:** the common-aspects policy allows one kind of schema change after go-live: new tables and new optional columns, added through App 3 and carried by the next release. Removing, renaming or retyping is blocked. You stated that no schema change is possible after go-live. Which rule applies?

**Recommended:** keep the policy's rule: additive changes only, as a safety valve, with the design aiming for none. A new tax or legal duty may need a new column one day; forbidding every change would leave no lawful way to meet it. Breaking changes stay impossible.

**Settles:** section 4 of `mybizz-suite-design.md`.

**Answer:** Decided by Claude at David's request, 2026-12-11: additive changes only.

**Reason.** Each client instance's App Server applies App 3's table definitions to that client's own database when its container starts on a new release.

- An added table or optional column is created in every client's database. Existing rows keep their data and hold an empty value in the new column. A rollback to the previous release still runs, because the previous code ignores the extra columns.
- A removed, renamed or retyped column would, at the next container start, either destroy that column's data in every client's database (recoverable only from each client's backup), or stop the instances starting. Either outcome reaches every client at once.

The table-change check therefore stays: additive changes only, never breaking ones (`spec-deployment.md`, section 5). The design still aims for a schema that needs no change after go-live.

## 7. When Mybizz-Subs is built

**Answer:** the order in which products are built or launched is a business decision, held in no development document. It never makes one product depend on another (`projects-learnings.md`, L14).

## 8. Subscription boxes sent by post

**Question:** you agreed that Mybizz-Subs serves subscription boxes. A box sent by post needs shipping and courier labels, which today belong to Mybizz-Ecom alone (ECOM-05). Does Mybizz-Subs send boxes by post?

**Recommended:** yes. Shipping and courier providers become a global feature (f-042), used by Mybizz-Subs and Mybizz-Ecom in one design. Mybizz-Ecom already leaves "subscriptions and repeat orders" to a separate Mybizz business, so posted boxes belong in Mybizz-Subs. `mb-2-subs-concept.md` (sections 3, 6 and 8) and the register follow.

**Settles:** the Mybizz-Subs scope; register entries ECOM-05 and f-042.

**Answer:** Agreed, 2026-12-11. David adds: shipping runs through one common shipping aggregator, if one exists, that operates in all four client zones (UK, EU, US, Canada). See decision 10.

## 9. Direct Debit for memberships

**Question:** the agreed payment methods are online card, QR code, bank transfer and cash. In the UK and much of Europe, memberships are normally paid by Direct Debit (Bacs in the UK, SEPA in the EU). Stripe Checkout offers Direct Debit on the client's own account, with lower fees and fewer failed payments than cards. Does Mybizz-Subs offer Direct Debit for recurring memberships?

**Recommended:** yes, for recurring memberships only, as part of f-051: Bacs Direct Debit in the UK, SEPA Direct Debit in the EU, ACH in the US and pre-authorised debit in Canada, all through Stripe. Every other sale in every product keeps the agreed four methods.

**Settles:** f-051 in `mb-2-subs-concept.md`.

**Answer:** Agreed, 2026-12-11.

## 10. One shipping aggregator

**Question:** which one shipping aggregator, on the client's own account, serves clients established in the UK, the EU, the US and Canada, in place of Sendcloud (UK and EU) and Shippo (US and Canada)?

**Recommended:** Easyship, on the client's own Easyship account, through the Easyship API, with the client's API token held in the Vault.

**Reason (research of 2026-12-11).**

- Easyship states that it serves more than 50 origin countries, including the US, Canada, the UK and Europe, with discounted pre-negotiated courier rates for businesses in the US, Canada, the UK, France, Germany, Italy, the Netherlands and Spain.
- Its free plan has no monthly fee and needs no card; it is pay-as-you-go.
- Sendcloud ships only from European countries. Shippo is US-based, and its UK and EU coverage is carrier by carrier. EasyPost serves US and Canadian shippers. ShipStation API's carrier offers cover the US, Canada, the UK, France and Germany, but fewer EU countries than Easyship.
- A client in an EU country without Easyship's discounted rates links its own courier account, which needs Easyship's paid Plus plan (stated as about £22 a month), paid by the client.

**How Easyship works in Mybizz (recommended design).**

1. **Built in, ready to use.** The Easyship integration is part of the application, in every client instance of Mybizz-Subs and Mybizz-Ecom. The client installs nothing.
2. **The client's own account.** The client opens a free Easyship account in its own name, creates an API token, and pastes it into Settings once; the token is held in the Vault. Mybizz tests the connection and shows Ready. Mybizz never opens, holds or pays for a client's shipping account, as with Stripe.
3. **Labels and rates.** Checkout shows live courier rates from Easyship; a team member buys and prints the label from the order.
4. **Tracking.** Easyship sends tracking updates to the client's instance; the shipment's status updates, the customer receives the tracking link by email, and the customer portal shows the parcel's progress.
5. **The client's own courier, two ways:**
   - **Through Easyship:** the client links its own courier account (its own negotiated rates) inside Easyship, on Easyship's paid Plus plan. Labels, rates and tracking then work in Mybizz exactly as above, with nothing else to set up.
   - **By hand:** for a courier Easyship does not reach (a local courier or the client's own van), a team member types the courier name and tracking number on the shipment; the customer receives the tracking link by email.
6. **No direct courier integrations.** Mybizz connects to Easyship only, never to individual couriers, so one design serves every client in every zone.

**To verify in an Easyship test account before any build starts, Mybizz-CS included:** the free plan's per-call charges, the API endpoints the free plan includes, the own-courier labelling fee, and the tracking webhooks. The sources disagree on the first three points.

**Settles:** f-042 Shipping and courier providers.

**Answer:** Design accepted, 2026-12-11.

## 11. Mybizz-Subs concept

**Question:** Is `mb-2-subs-concept.md` approved, so the Mybizz-Subs features (f-050 to f-053) and Mybizz-Subs's use of the global features are settled?

**Settles:** f-050 to f-053; the Mybizz-Subs column of the feature register.

**Answer:** Approved, 2026-12-13.

## 12. Practitioner and provider

**Question:** "Provider" named both an outside service a client connects (Stripe, Stripe Tax, Easyship, Cloudflare) and the team member who delivers a service. Which term keeps which meaning?

**Settles:** the glossary terms Provider and Practitioner; the columns `practitioner_id`, `users.is_practitioner`, `services.practitioners` and the table `practitioner_performance`, renamed from the `provider` names before release.

**Answer:** Provider means only an outside service; the person who delivers a service is a practitioner, 2026-12-13.

## 13. Recurring meetings in Mybizz-FDA

**Question:** Which projects offer recurring bookings (f-031.6)?

**Settles:** f-031.6; `recurring_series` in `mb-1-fda-schema-scope.md`.

**Answer:** Mybizz-CS and Mybizz-FDA, 2026-12-13.

## 14. Order of the scoping operation

**Question:** In what order are the products, `mb-5-mgmt` and the features scoped?

**Recommended:** the four products first, starting with `mb-3-cs`; then `mb-5-mgmt`, because many shared features serve it; then every shared feature, designed once; then each product's own features, because they build on the shared features. One product or one feature per session.

**Settles:** the stages of `planned-work/scoping-operation.md`.

**Answer:** Agreed, 2026-12-16.

## 15. mb-3-cs starts PDLF again

**Question:** `mb-3-cs`'s first PDLF run (Steps 3 and 11 to 22) was made before the feature organisation standard. Is it re-run from Step 12, or started again as a new run?

**Recommended:** started again as a new run, when the build stage begins. A re-run never repeats Step 11, which must line the library up with the changed project template, and every step from 12 onwards would be rewritten in any case. The first run's material is retired to Git history in stage 1 of the scoping operation.

**Settles:** `mb-3-cs` in stage 1 of `planned-work/scoping-operation.md`; open issue 5 there.

**Answer:** Agreed, 2026-12-16 (David's own view; Claude concurs).
