---
title: "mybizz-suite-decisions"
updated: "2026-12-28"
doc-id: "mb-e350d0b2"
type: specification
tags: ["business", "documents"]
aliases: ["mb-e350d0b2"]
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

**Recommended:** started again as a new run, when the build stage begins. A re-run never repeats Step 11, which must line the library up with the standard folder list, and every step from 12 onwards would be rewritten in any case. The first run's material is retired to Git history in stage 1 of the scoping operation.

**Settles:** `mb-3-cs` in stage 1 of `planned-work/scoping-operation.md`; open issue 5 there.

**Answer:** Agreed, 2026-12-16 (David's own view; Claude concurs).

## 16. Email forwarding in the platform applications

**Question:** email forwarding mode (f-018.1) is given to Mybizz-FDA only. A platform application's team inbox needs the client's domain mail record moved to Amazon SES, which moves all of the domain's email away from Google Workspace or Microsoft 365. Do the platform applications also offer forwarding?

**Recommended:** yes, in Mybizz-Subs, Mybizz-CS and Mybizz-Ecom, one rule for all three. A client that keeps its existing mailbox forwards enquiries into the team inbox; a client that moves its mail record uses domain mailboxes. Both modes build the one f-018 design.

**Settles:** the register's f-018.1 row; suite design sections 2.4 and 5.3.

**Answer:** Agreed, 2026-12-17 (David's own view; Claude concurs).

## 17. The front desk features in the platform applications

**Question:** knowledge and saved replies, webchat, voice in webchat, WhatsApp, SMS, enquiry handling, and approval modes with the action queue (f-043 to f-049) are Mybizz-FDA's own features. Do the platform applications have them too?

**Recommended:** yes, in Mybizz-Subs, Mybizz-CS and Mybizz-Ecom, one rule for all three. A Mybizz-FDA client that moves to a platform application keeps its front desk, and a shop receives enquiries on every channel as a service business does. The seven features become shared features under `docstd-feature-organisation` section 8, keeping their numbers; what is Mybizz-FDA's alone goes to its adaptation folders. In the platform applications the AI runs on Mybizz's keys (f-022.1).

**Settles:** the register's f-043 to f-049 rows; suite design section 2.4.

**Answer:** Agreed, 2026-12-17 (David's own view; Claude concurs).

## 18. Delivery options in Mybizz-Subs

**Question:** Mybizz-Subs ships subscription boxes with shipping labels (f-042.1). Does it also take delivery options at checkout (f-042.2) and prepaid return labels (f-042.3)?

**Recommended:** delivery options yes, because a box sign-up must charge for delivery; return labels no, because returns handling is Mybizz-Ecom's own feature and a box return is handled by hand.

**Settles:** the register's f-042.2 and f-042.3 rows.

**Answer:** Agreed, 2026-12-17 (David's own view; Claude concurs).

## 19. Who edits the public website

**Question:** front-end editing (f-027) is open to the Owner and the Manager. Do other roles edit the public website?

**Recommended:** no. Admin and Staff run the daily work; the public website is a management decision. The server enforces the roles.

**Settles:** f-027.

**Answer:** Agreed, 2026-12-17.

## 20. WhatsUp voice and Mybizz-FDA

**Question:** WhatsUp voice (f-023), the team's voice control of the business system, is used by the platform applications only. Does Mybizz-FDA use it?

**Recommended:** no. Most of its work (tasks, invoices, revenue, quotes, form filling) acts on parts Mybizz-FDA does not have, and it runs on Mybizz's AI keys, which belong to the platform applications. A Mybizz-FDA owner approves drafted replies with one tap; a client who wants voice control of the whole business moves to a platform application.

**Settles:** the register's f-023 row.

**Answer:** Agreed, 2026-12-17.

## 21. Spoken answers in the client's language

**Question:** Groq's speech service speaks English and Arabic only, so French, German, Spanish and Italian clients would hear no natural voice in their own language. Which service speaks every answer?

**Recommended:** Amazon Polly's neural voices speak every spoken answer in every product, in the language the client set for its application (English, French, German, Spanish or Italian). Polly runs in Mybizz's existing Amazon account, in `eu-west-1`, at $16 per million characters, below Groq's $22. Groq stays for speech-to-text (Whisper, all five languages, $0.111 an hour of speech) and for AI writing. If Polly does not answer, or the client's AI and voice cap is reached, the device's own voice speaks in the same language.

**Settles:** suite design section 5.2; f-004, f-023 and f-045.

**Answer:** Agreed, 2026-12-17 (David proposed Amazon Polly; Claude concurs).

## 22. Ease of use in Mgmt

**Question:** f-006 (tooltips, help videos and five languages) is required on every page of every Mybizz application. Mgmt's users are Mybizz's own developer and support person. Does Mgmt use f-006?

**Recommended:** used whole, because the rule names every page with no exception.

**Settles:** the register's f-006 row for `mb-5-mgmt`; `mb-5-mgmt-f-006-a`.

**Answer:** adapted, 2026-12-17: tooltips and the help menu on every page of Mgmt, in English only, recorded in `mb-5-mgmt-f-006-a`.

## 23. Two sessions check each other's work

**Question:** David relays every change list from the working session to the checking session and back, adding nothing but delay. Can the two sessions work together directly, keeping the second check?

**Recommended:** yes, from stage 3 onwards. The working session drafts one feature at a time and sends its change list to the checking session, `Feature scoping information organization`, by session message. The checking session checks it against the files, the done test, the suite decisions and the register, and replies. A change list the checking session confirms is approved; the working session then writes it. Disagreements are settled between the two sessions. Only a genuine question of intent, with its research shown, goes to David. The working session asks David to run `commit-all.sh` after every three to five written features, or at a safe stopping point. The arrangement is tested on f-001 while David watches.

**Settles:** section 2 of `planned-work/scoping-operation.md`; decision 14's "one feature per session" becomes one feature per change list.

**Answer:** Agreed, 2026-12-17.

## 24. Who can be the Owner

**Question:** may an Owner hand the Owner role to someone else, when a business is sold or its Owner leaves?

**Recommended:** yes, by transfer to a Manager.

**Settles:** f-001 rules 2, 16, 17 and 19; section 1 of `spec-security-architecture.md`.

**Answer:** 2026-12-17. The roles stay rigid, with no exception. An instance may have several Owners, each holding the whole Owner role with FIDO2. An Owner makes another team member an Owner, as a co-owner or a replacement, with a fresh second factor. An Owner may remove another Owner's role or deactivate that Owner, never themselves. At least one active Owner always remains. Mgmt's emails about the plan and the instance go to every Owner.

## 25. What the Vault holds

**Question:** should the client's Vault hold only the keys the client enters, with the keys Mybizz creates for the client held in the instance's server settings file?

**Recommended:** client keys only.

**Settles:** f-002 rules 1, 2 and 18; section 3 of `spec-client-instance-hosting.md`; steps 4 to 6 of `spec-client-activation-runbook.md`.

**Answer:** 2026-12-17. The Vault holds only the client's keys: those the Owner enters for the client's own accounts, and the secrets the instance receives for them. Credentials Mybizz creates for an instance (the management token, the event push token, the AWS keys and the R2 keys) are platform credentials, held in the instance's settings file on the application server; the Owner never sees or changes them.

## 26. Whose language the screens show

**Question:** spec-translation section 1 gave the whole instance one language; f-001 gives each user a language of their own. Which is meant?

**Recommended:** each user's own language, starting from the business's language, because a team member or customer may not read the business's language, and every language is translated anyway.

**Settles:** f-006 rules 2 and 3; spec-translation sections 1 and 6; `users.language` (f-001); the language of spoken answers set by decision 21.

**Answer:** 2026-12-17. Each user reads the application in their own language, starting from the business's language (a Customer who registers starts from the browser's language when it is offered). The business's language sets the public website, documents, sample data and emails to people without an account.

**Applied to spoken answers** (checking session, 2026-12-17; told to David): WhatsUp (f-023) answers a team member in that user's language; webchat voice (f-045) answers a visitor in the language the reply is written in (decision 50). The client's chosen voice speaks the business language; every other language uses one default Amazon Polly neural voice of that language, named in f-023's specification.

## 27. What a suspended client's customers see

**Question:** from day 7 to day 37 after a failed payment, the client instance is suspended. The documents said every page shows that payment is needed, which would tell the client's customers that the business has not paid Mybizz. What should the public website and customer portal show?

**Recommended:** "temporarily unavailable", with no mention of payment, from the suspension; the team sees the payment-needed page.

**Settles:** f-013 rules 4 and 5; f-013 specification 1.6 and 1.8.

**Answer:** 2026-12-17. The team area is suspended from day 7. The public website and the customer portal keep working until day 30. From day 31 until the exit on day 37 they show that the business is temporarily unavailable, with no mention of payment.

## 28. How prospects try setup

**Question:** the try app (`try.mybizz.live`, an empty instance for trying setup) is one instance shared by every prospect at once, so prospects would see each other's entries until the nightly reset, and f-003 makes the setup wizard read-only in demo apps. How should prospects try setup?

**Recommended:** drop the try app; the demo app's setup wizard shows every step filled in with the sample business's answers, read-only.

**Settles:** f-014 parts and rules 2 and 7; the register's f-014 rows.

**Answer:** 2026-12-18. The try app is dropped. Each platform application has one demo app with sample data, whose setup wizard shows the sample business's answers read-only.

## 29. How many sample businesses

**Question:** every new client starts with sample data for a business in the client's own trade, and each sample business is written in five languages and kept current with every release. How many sample businesses does each product have?

**Recommended:** one per trade group each product's concept lists: 6 for Mybizz-CS, 5 for Mybizz-Subs and 3 for Mybizz-Ecom, 14 in all.

**Settles:** f-015 rule 1; the trade list at registration (f-003).

**Answer:** 2026-12-18. One sample business per trade group of each product's concept. The client chooses one of these trade groups as the trade at registration.

## 30. One sales board

**Question:** Mybizz-CS planned a deals board (lead, qualified, proposal, negotiation, won, lost), while f-016 gives every product an enquiry board with its own fixed stages; a team would move the same sale on two boards. How are sales tracked?

**Recommended:** one board: f-016's leads carry a value, an expected close date and their quotes; the separate deals board and the `deals` table are dropped.

**Settles:** f-016 rules 11 and 12; f-017 rules 1 to 3; the `deals` table.

**Answer:** 2026-12-18. One board. Every sale is a lead on f-016's board, from enquiry to won or lost; f-017 keeps companies and quotes.

## 31. Email open tracking

**Question:** the feature lists promise open and click tracking for marketing email; the ICO treats the tracking pixel that detects opens as needing the recipient's consent under PECR, and Apple Mail Privacy Protection opens every email automatically, so open figures are unreliable. Does Mybizz track opens?

**Recommended:** clicks only: no open tracking; campaign figures show sent, delivered, clicks, unsubscribes, conversions and revenue.

**Settles:** f-019 rule 9; f-018 specification 1.1 and 1.4; the `opens` columns.

**Answer:** 2026-12-18. Clicks only. No marketing email carries an open-tracking pixel.

## 32. Who decides which reviews are published

**Question:** every product document says the client approves each review before it shows; consumer law in the UK (Digital Markets, Competition and Consumers Act 2024) and the EU forbids a business to publish reviews misleadingly, for example by hiding the negative ones. Does Mybizz limit why a client may decline a review?

**Recommended:** decline only for a stated reason, never for a low rating, with the true average shown.

**Settles:** f-024 rules 5 and 6; the review approval screen.

**Answer:** 2026-12-18. The client approves or declines each review for any reason. Mybizz provides the tool and neither checks nor limits that choice; the client is responsible for following the review law of its own market.

## 33. Where website media is kept, and how much

**Question:** the f-029 media library holds the website's images. Do client media go to the client's Cloudflare storage with the nightly copies, and how many images does each client get?

**Recommended:** 500 MB of images for every product, copied nightly.

**Settles:** f-029; f-008 rule 3; the fair-use limits.

**Answer:** 2026-12-18. Client media never go to the client's Cloudflare storage. The client keeps the originals in its own storage and loads an image into the website when required; videos and podcasts stay on their hosts (for example YouTube) and are shown by address. The limit is a realistic count of images, set from what the website, shop and blog actually display, following common practice: 500 images for Mybizz-CS and Mybizz-Subs, 1,000 for Mybizz-Ecom, 3,000 on the Enterprise plan. A client who needs more takes Enterprise.

## 34. How long transaction records are kept

**Question:** invoices, credit notes, payments and accepted quotes are kept 7 years, but France and Italy require 10 years and Germany 8. Should the period follow the client's country, or be one figure everywhere?

**Recommended:** a period per business country, checked at each official source, with the longest applying elsewhere.

**Settles:** f-032 rule 12; the Baseline's Transactions and Accepted quotes rows; f-008 webhook payloads; f-017 rule 12.

**Answer:** 2026-12-18. One period for every country: transactions, invoices, credit notes, payments, their raw gateway records and accepted quotes are kept 10 years, which meets the longest requirement among the suite's markets.

## 35. Consumer protection rule sets

**Question:** Mybizz supplies the minimum consumer rights for private customers. Should there be one set for every customer at UK and EU level, or a set per zone (UK, EU, USA, Canada), each value checked at its official source?

**Recommended:** a set per zone, checked online at official sources, as the Mybizz-Ecom documents promise, so USA and Canada clients are not held to European rules.

**Settles:** f-037; the cancellation rules of f-031, f-040, f-041 and the membership and returns features.

**Answer:** 2026-12-19. A rule set per zone (`GB`, `EU`, `US`, `CA`), each value checked at its official source and cited in f-037, kept current with each release; the client may only be more generous.

## 36. Where sold digital files are kept

**Question:** decision 33 keeps website media out of the client's Cloudflare storage. Digital products the client sells (e-books, course videos, audio) must be held reliably, released only to a paying customer and counted per download, and the instance database is capped at 2 GiB. Where are they kept?

**Recommended:** a private downloads folder in the client's own Cloudflare storage, up to 1 GB per file, uploaded straight from the browser and served through short-lived signed addresses after the server's checks.

**Settles:** f-041; f-008 folders; the `files` kinds.

**Answer:** 2026-12-19. A private `downloads/` folder in the client's own Cloudflare storage, up to 1 GB per file, uploaded straight from the browser and served only through short-lived signed addresses after the server checks the order, the download count and the expiry date. Decision 33 continues to govern website media.

## 37. When a Direct Debit member's access starts

**Question:** a member who joins by Direct Debit waits 3 to 7 working days for the first payment to clear, while a card payer is paid at once. When does a Direct Debit member's access start?

**Recommended:** at once, as soon as the Direct Debit is set up; a first payment that fails stops access and runs the failed-payment steps.

**Settles:** mb-2-subs f-051 joining; f-052 access while a first payment clears.

**Answer:** 2026-12-19. The client decides, by a switch in its membership settings: access at once when the Direct Debit is set up (the default), or only when the first payment clears. Mybizz does not decide how a client runs its business.

## 38. Whether gift cards expire

**Question:** gift card expiry rules differ: the US Credit CARD Act requires at least 5 years, California bans most expiry dates, German courts strike down short periods, and the UK and EU set no minimum. Should Mybizz-Ecom gift cards ever expire?

**Recommended:** never; one rule that is lawful everywhere, with no expiry for a client to set.

**Settles:** mb-4-ecom f-067 gift cards.

**Answer:** 2026-12-20. Gift cards never expire; a client cannot set an expiry.

## 39. A leaving client that does not confirm its export

**Question:** nothing of a leaving client is removed until an Owner confirms the export is in the bucket. What happens when no Owner answers?

**Recommended:** Mybizz checks the export is complete, reminds the Owners, and removes the instance 14 days after the export. The export stays in the client's own bucket, so no data is lost.

**Settles:** `mb-5-mgmt` f-071 client exit.

**Answer:** 2026-12-22. Remove after 14 days.

## 40. Suspension for data transfer above the limit

**Question:** a client passes 500 GB of data transfer in a month and agrees no way forward. May Mybizz suspend that client?

**Recommended:** yes, only by the Mgmt Owner's hand, 14 days or more after written notice; no limit suspends a client automatically.

**Settles:** `mb-5-mgmt` f-075; `adr-fair-use-limits`; the client service agreement.

**Answer:** 2026-12-22. Yes, after 14 days' written notice.

## 41. A chargeback

**Question:** a client asks its bank to take back a payment. What happens to the client's service?

**Recommended:** treat the chargeback as a failed payment: suspended on day 7, exit on day 37, restored by payment or by the chargeback's reversal.

**Settles:** f-013; `mb-5-mgmt` f-076; the client terms.

**Answer:** 2026-12-22. Treat as unpaid.

## 42. Referral credits on a move to Enterprise

**Question:** an annual client with unused referral credits moves to the Enterprise plan, which takes no part in referrals. What happens to the credits?

**Recommended:** lost, the same rule as a move to the monthly plan; the client is told before it confirms.

**Settles:** f-013; `mb-5-mgmt` f-076; the tiers model; the client service agreement.

**Answer:** 2026-12-22. Credits are lost.

## 43. Business hours for support

**Question:** the Help form promises an answer within 24 hours and, for a problem that stops the client's business, an acknowledgement within 4 business hours. Which hours count?

**Recommended:** Monday to Friday, 09:00 to 17:00 UK time, without England's bank holidays, so that one person can keep the promise.

**Settles:** f-007; `mb-5-mgmt` f-078.

**Answer:** 2026-12-22. Every day, 09:00 to 17:00 UK time.

## 44. Daily AI and voice limit of a demo app

**Question:** each prospect is limited to 20 AI requests and 10 voice answers a day. What may one demo app spend in a day on AI and voice?

**Recommended:** 50 pence, about 500 AI writing requests; at most about £15 a month for each demo app.

**Settles:** f-014; f-022; `mb-5-mgmt` f-079.

**Answer:** 2026-12-22. 50 pence a day.

## 45. How the morning briefing starts

**Question:** the specifications of 17 and 18 December offer the morning briefing in a pop-up, while the specification of 16 December and the WhatsUp screen play it as soon as WhatsUp opens. How does the briefing start?

**Recommended:** a pop-up with Play briefing, Read briefing and Not now, so that the briefing never speaks aloud unexpectedly.

**Settles:** f-023.34 and the WhatsUp screen.

**Answer:** Agreed, 2026-12-22.

## 46. Where WhatsUp runs

**Question:** the specifications of 17 and 18 December run WhatsUp on a PC and a phone, while the specification of 16 December, the architecture reference and the WhatsUp screen describe a phone view only. Where does WhatsUp run?

**Recommended:** on both a PC and a phone, because team members also work at a desk.

**Settles:** f-023.1, f-023.2, f-023.3 and the WhatsUp screen.

**Answer:** Agreed, 2026-12-22.

## 47. Which AI features Mybizz-FDA has

**Question:** Mybizz-FDA must be attractive enough to sell with no marketing budget, and must leave a reason to move to a platform application. Which AI features does it have?

**Recommended:** Mybizz-FDA has the AI that wins the customer; the platform applications have the AI that runs the business. Beside its drafted replies, spoken webchat and drafted follow-ups, Mybizz-FDA has the AI helper with its assist menu, assist preselection, copy result and insert result, and four assists: bio/profile writer, service description generator, FAQ generator, and terms and conditions plain language explainer. It does not have email response suggestions (its front desk already drafts replies), customer sentiment summary, booking insights or availability insights.

**Settles:** the register's f-022.3 to f-022.18 rows.

**Answer:** Agreed, 2026-12-23.

## 48. Who approves the scoping of the AI features

**Question:** 78 features in f-006, f-015, f-022 and f-023 are to be scoped. Decision 23 lets a checking session approve a change list; does David approve these?

**Recommended:** yes. The scoping is four change lists, one per group, each approved by David.

**Settles:** the approval step for f-006, f-015, f-022 and f-023.

**Answer:** Agreed, 2026-12-23. The scoping otherwise runs as autonomously as possible. Nothing is deleted without first asking David in a very clear and simple way.

## 49. AI product descriptions

**Question:** an assist describes services, but none describes products, and Mybizz-Ecom has no services. Does the AI also write product descriptions?

**Recommended:** yes, as one feature, the product description generator, for Mybizz-Subs, Mybizz-CS and Mybizz-Ecom, which all have the product catalogue (f-038).

**Settles:** f-022.30; f-038.

**Answer:** Agreed, 2026-12-23.

## 50. The language of a spoken reply in the website chat

**Question:** a customer may speak to the website chat in a language other than the client's business language. In which language is the reply read aloud?

**Recommended:** a spoken reply in the website chat is in the language the reply is written in, which is the customer's language when it is one of the five, and English otherwise.

**Settles:** f-045 rule 4; f-006 rule 3; suite design section 5.2.

**Answer:** Agreed, 2026-12-23.

## 51. One confirmation after STOP

**Question:** After a customer sends STOP, is any message still sent?

**Settles:** Mybizz-FDA concept and architecture explainer.

**Answer:** One confirmation, then nothing further. Agreed, 2026-12-24.

## 52. Languages of the Mybizz-FDA screens

**Question:** Are the Mybizz-FDA screens in English only at first?

**Settles:** Mybizz-FDA feature list.

**Answer:** English, French, German, Spanish and Italian. Agreed, 2026-12-24.

## 53. The two acknowledgements at set-up

**Question:** Does the Owner acknowledge the data Mybizz holds, as well as responsibility for the policies?

**Settles:** f-026.2.

**Answer:** Yes, on the same screen. Agreed, 2026-12-24.

## 54. The exchange rate of the AI gateway

**Question:** Is the dollar rate typed by hand or fetched?

**Settles:** `mb-5-mgmt` f-079.

**Answer:** Fetched automatically. Agreed, 2026-12-24.

## 55. Payment at booking in Mybizz-Subs

**Question:** Does Mybizz-Subs take payment when a class or session is booked?

**Settles:** f-031.5; Mybizz-Subs column of the register.

**Answer:** Yes, in full only: no deposit, pay on the day or invoice. Agreed, 2026-12-24.

## 56. Who sees the Memberships settings

**Question:** Is the Memberships tab for the Owner only?

**Settles:** f-004.

**Answer:** Owner and Manager. Agreed, 2026-12-24.

## 57. Uploading existing members

**Question:** Can a Mybizz-Subs client bring in members who already pay?

**Settles:** `mb-2-subs` f-051.

**Answer:** Yes, by upload, each with a "paid up to" date. Agreed, 2026-12-24.

## 58. Member segments

**Question:** Are there ready-made segments by membership status?

**Settles:** f-016; `mb-2-subs` f-051.

**Answer:** Yes: active, paused, overdue and former members. Agreed, 2026-12-24.

## 59. Early fraud warnings

**Question:** Is the client told of an early fraud warning from Stripe?

**Settles:** f-036; `stripe-config`.

**Answer:** Yes. No money moves. Agreed, 2026-12-24.

## 60. A second acknowledgement switch

**Question:** A setting for legal compliance had no described purpose. Is it kept?

**Settles:** f-004 schema.

**Answer:** No. Agreed, 2026-12-24.

## 61. Agreement of uploaded members

**Question:** What shows that uploaded members agreed to the terms and renewal?

**Settles:** `mb-2-subs` f-051.

**Answer:** The team confirms it before an upload, and the confirmation is logged. Agreed, 2026-12-24.

## 62. Boxes for time paid ahead

**Question:** What happens to boxes for time an uploaded member has already paid for?

**Settles:** `mb-2-subs` f-051.

**Answer:** Boxes are made for each prepaid period still to start, and the upload screen says how they are dated. Agreed, 2026-12-24.

## 63. The financial audit log

**Question:** Is the financial audit log ever deleted?

**Settles:** f-008; f-035.

**Answer:** Never. It is held in the client's bucket after 30 days. Agreed, 2026-12-24.

## 64. Paying for repeated bookings

**Question:** Are repeated bookings paid up front, and do they run until cancelled?

**Settles:** f-031.

**Answer:** A repeat is never paid up front, and repeats end within 12 months. Agreed, 2026-12-24.

## 65. A public sale on a member price list

**Question:** Does a public sale apply on top of a price-list price?

**Settles:** `mb-4-ecom` f-064.

**Answer:** No. The lower of the two prices applies. Agreed, 2026-12-24.

## 66. How long an order is kept for collection

**Question:** Does the collection email state it?

**Settles:** f-041.

**Answer:** Yes. Agreed, 2026-12-24.

## 67. Member prices and credits need sign-in

**Question:** Can a typed email address use a member discount, an included session or a package credit?

**Settles:** f-031; f-040; `mb-2-subs` f-050.

**Answer:** No. The customer signs in, or the team makes the order or booking. Agreed, 2026-12-24.

## 68. Assisted setup for Mybizz-FDA

**Question:** Is assisted setup sold for Mybizz-FDA?

**Settles:** Tiers model; f-003; f-013.

**Answer:** No. Agreed, 2026-12-24.

## 69. The company plan

**Question:** Does the company plan name all four products?

**Settles:** `mybizz-live-business-plan`.

**Answer:** Yes. Agreed, 2026-12-24.

## 70. Order of build and launch

**Question:** In what order are the products built and marketed?

**Settles:** Business plans.

**Answer:** All five applications are built one at a time in number order, set up and tested before marketing. Mybizz-FDA is marketed first; Mybizz-Subs, Mybizz-CS and Mybizz-Ecom then launch together. Agreed, 2026-12-24.

## 71. Status colours and page widths

**Question:** Are status colours and page widths added to the theme?

**Settles:** `planned-work\theme-status-colours-and-page-widths.md`.

**Answer:** Yes, later, as David's change to the theme. Agreed, 2026-12-24.

## 72. What the client feature lists promise

**Question:** The Mybizz-CS feature list says more than the designs give in places. Is the wording corrected?

**Settles:** `mb-3-cs-feature-list`.

**Answer:** Yes. The list states what the designs give, and no feature leaves it. Agreed, 2026-12-24.

## 73. Customer names and the writing assists

**Question:** Do the email reply, invoice message and quote text assists send customer names to the AI?

**Settles:** f-022.

**Answer:** No. Labels are sent in place of names and contact details. Spoken requests and front desk drafting include names as said or written. Agreed, 2026-12-24.

## 74. Editing email templates

**Question:** Can a client change the wording of its automatic emails?

**Settles:** f-018.

**Answer:** Yes, the Owner or a Manager, in Settings. Agreed, 2026-12-24.

## 75. The one-to-one pledge in the platform applications

**Question:** Do Mybizz-Subs, Mybizz-CS and Mybizz-Ecom ask for the pledge at set-up?

**Settles:** f-003; f-049.

**Answer:** Yes, as Mybizz-FDA does. Agreed, 2026-12-24.

## 76. Research outside the PC on providers

**Question:** May Claude check provider facts at the providers' websites and write the research notes?

**Settles:** the `research.md` of each shared feature that relies on an outside provider.

**Answer:** Yes, as a separate job before building. Agreed, 2026-12-24.

## 77. The other client feature lists

**Question:** do the Mybizz-Subs and Mybizz-FDA feature lists state only what the designs give, as the Mybizz-CS list does?

**Settles:** `mb-2-subs-feature-list`; `mb-1-fda-feature-list`.

**Answer:** Yes, and no feature leaves either list. Agreed, 2026-12-24.

## Links

- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-design.md) (the design these decisions shape); [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (feature numbers and products); [[[default:docs-platform/project-suite-scope/mybizz-suite-corrections]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-corrections.md) (corrections the answers settle).
- **Topics:** business; documents.
