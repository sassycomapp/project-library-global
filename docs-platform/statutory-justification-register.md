---
title: "statutory-justification-register"
doc-id: "mb-e0057978"
updated: "2026-12-28"
type: specification
tags: ["personal data and law", "payments"]
aliases: ["mb-e0057978"]
---
# Mybizz Architectural Decision Record (ADR) & Statutory Justification Register

## 1. Purpose & Governance Rules

- **Document Role:** Canonical reference register supporting the *Master Implementation Plan: Mybizz Financial Management System* inside `project-library-global`. The register catalogues the ten ratified Financial ADRs in `adr-global/`: `adr-single-tenant-database-isolation-and-repository-hierarchy.md`, `adr-strict-one-way-schema-dependency.md`, `adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md`, `shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md`, `adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md`, `shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md`, `shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md`, `adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md`, `adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md`, and `adr-structured-b2b-e-invoicing-and-canonical-accounting-exports.md`.

- **Credo:** Simple, secure, robust, fit for purpose.

- **Terminology Rule:** No pronouns (`we`, `us`, `they`, `them`); every entry names the explicit actor or artifact (`Mybizz-Live`, `Client`, `Customer`, `Visitor`, `App1`, `App2`, `App3`, `App4`, `Mgmt`, `project-library-global`).

- **Immutability Rule:** Any future modification to a ratified decision requires a formal superseding entry referencing the original Decision ID and statutory basis.

## 2. Architecture & Isolation Decisions

### adr-single-tenant-database-isolation-and-repository-hierarchy.md: Single-Tenant Database Isolation (`App2` / `App4`) & Repository Hierarchy

- **Decision:** `project-library-global` holds cross-project standards solely to govern `App1` development; `App2` (Master-Template) holds all executable code, UI forms, and schema contracts with zero `Client` or `Customer` data; `App3` provisions isolated `App4` instances; each `App4` Client Instance operates on Anvil Server / Hetzner with its own private PostgreSQL database and zero multi-tenancy.

- **Authoritative Basis:** *GDPR (EU) 2016/679, Art. 25 & Art. 32* (Data Protection by Design and Default; technical isolation of controller/processor datasets); *UK Data Protection Act 2018*; *IFRS Conceptual Framework* (reporting entity boundary separation).

- **Justification:** Physical PostgreSQL database separation per `App4` instance eliminates cross-tenant data leakage (`IDOR`/tenant-filter bugs), simplifies jurisdiction-specific backups and right-to-erasure compliance, and allows `App2` to be packaged and updated independently per commercial product (`Mybizz-CS`, `Mybizz-Ecom`, `Mybizz-FDA`).

### adr-strict-one-way-schema-dependency.md: Strict One-Way Schema Dependency (Common-to-Trade Isolation)

- **Decision:** Core financial tables (`exchange_rates`, `invoice`, `invoice_items`, `credit_notes`, `credit_note_items`, `payments`, `webhook_log`, `financial_audit_log`) reside in the common ledger layer of `App2` and contain zero foreign keys referencing vertical trade tables (`bookings`, `sales_orders`, `work_orders`, `customer_packages`, `carts`, `gift_cards`). Vertical tables hold upward link arrays (`invoice_ids`, `payment_ids`, `credit_note_ids`), and every product sells on one order table, `sales_orders`.

- **Authoritative Basis:** *IFRS Conceptual Framework* & *GAAP General Ledger / Subledger Isolation Principles* (domain-agnostic general ledger architecture).

- **Justification:** Prevents circular schema dependencies across `Mybizz-CS` and `Mybizz-Ecom`, ensures mixed-rate shop carts and service bookings share one identical tax and invoicing engine, and prevents table-name collisions during `App2` compilation.

## 3. Payment Gateway & Tax Compliance Decisions

### adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md: Stripe-Only Online Gateway & Mandatory Stripe Tax Basic

- **Decision:** Stripe Payments and Stripe Checkout constitute the sole online payment gateway across all `App4` instances, alongside manual offline payments (`bank_transfer`, `cash`) and payment terms (e.g., Net 30). Onboarding requires every `Client` to connect its own Stripe account (`settlement_currency == system_currency`), and enable **Stripe Tax** for all online and offline sales; Mybizz works only with Stripe Tax Basic and does not offer, set up or rely on Stripe Tax Complete. Every sale is recorded in Stripe Tax exactly once: Stripe Checkout with automatic tax records an online sale and its Stripe refunds by itself; an invoice issued before payment is recorded by the application at issue (`POST /v1/tax/transactions/create_from_calculation`), and any Checkout session that pays it has automatic tax off; a credit note against an application-recorded sale is reversed with `POST /v1/tax/transactions/create_reversal`. `App2` maintains zero tax-rate or threshold tables.

- **Jurisdiction Boundary:** Supported `Client` jurisdictions (`tax_country` at onboarding) are strictly the United Kingdom (`GB`), the European Union (27 member states), the United States (`US`), and Canada (`CA`); Switzerland (`CHF`), Liechtenstein, Norway, and Iceland are excluded as `Client` jurisdictions. Supported `Customer` jurisdictions include any country supported by Stripe, and `CHF` remains eligible as a `Customer` display/checkout currency where supported by both Stripe and the `Client`'s assigned `rate_source`.

- **Authoritative Basis:**
  
  - *UK Value Added Tax Act 1994, Schedule 1* (£90,000 rolling 12-month registration threshold).
  
  - *EU Council Directive 2006/112/EC, Art. 59c* & *EU VAT One Stop Shop (OSS)* (€10,000 EU-wide B2C distance-selling threshold; €0 threshold for non-EU sellers).
  
  - *South Dakota v. Wayfair, Inc., 585 U.S. 162 (2018)* (US state economic nexus thresholds, typically $100,000 / 200 transactions; $500,000 in CA, NY, TX).
  
  - *Canada Excise Tax Act (R.S.C., 1985, c. E-15), s. 148 & s. 211.11* (CAD $30,000 four-quarter small-supplier threshold).
  
  - *Stripe API & Stripe Tax Documentation* (Checkout automatic tax; Tax Transactions API for off-Stripe invoices).

- **Justification:** Having one gateway removes dual-gateway currency-holding edge cases and duplicate webhook pipelines. Mandating Stripe Tax moves rate maintenance, nexus/threshold tracking and B2B tax-ID validation to a tax processor; tax filing is the `Client`'s responsibility.

## 4. Currency, Storefront Pricing & Statutory FX Decisions

### adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md: Immutable `system_currency` & Dynamic Storefront Currency Localization

- **Decision:** `Client` selects `tax_country` and `system_currency` (`ISO 4217`) once at onboarding; both are permanently immutable. `Client` stores base catalog prices in `system_currency` excluding tax (`system_price`) and selects one storefront display mode on the `App4` dashboard (`system_currency` only, single nominated currency, or `Customer`-region currency). Non-system catalog prices recalculate dynamically every 24 hours from `system_price` using the `Client`'s assigned statutory FX feed plus optional `Client`-configured rounding/margin (`Option A`). Stripe Checkout charges the `Customer` in the displayed localized currency and settles into `system_currency` via Stripe capture conversion; Stripe Adaptive Pricing is prohibited. Only the ratified `Client` jurisdictions (`GB`, the European Union, `US`, `CA`) may select `tax_country` at onboarding; `Customer` checkout/display jurisdictions span any country supported by Stripe, and `CHF` remains eligible as a `Customer` display/checkout currency where supported by both Stripe and the `Client`'s assigned `rate_source`.

- **Authoritative Basis:** *IAS 21, paras. 8–12 & 35–37* (functional currency determination and restriction on arbitrary functional currency changes); *ASC 830-10-45*; *FRS 102, §30.2–30.5*; *ISO 4217* (currency codes and minor units); *ISO 3166-1 alpha-2* (country codes).

- **Justification:** Locking `system_currency` preserves historical ledger integrity across tax periods. Charging in the `Customer`'s displayed currency eliminates checkout price shock, while settling in `system_currency` ensures every Stripe payout matches the `Client`'s domestic tax-reporting currency.

### adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md: Statutory Tax-Inclusive vs. Tax-Exclusive Storefront Pricing & Country Lock

- **Decision:** UK and EU consumers (`B2C`) see **VAT-inclusive** catalog prices derived from a cached Stripe Tax nominal calculation per `(customer_country, tax_code)`, made again after 30 days and when tax registrations change, and checkout with `tax_behavior: 'inclusive'`. US, Canadian, Rest-of-World, and validated cross-border `B2B` buyers see **tax-exclusive** prices and checkout with `tax_behavior: 'exclusive'`. `Customer` country is confirmed and locked prior to Stripe Checkout session creation (`allowed_countries = [country]` for physical goods; mandatory billing address for all sales), flagging post-payment country mismatches before fulfilment.

- **Authoritative Basis:** *UK Price Marking Order 2004 (SI 2004/102)*; *EU Directive 98/6/EC, Art. 2* (mandatory VAT-inclusive consumer price display); *EU VAT Directive 2006/112/EC, Art. 196* (cross-border B2B reverse charge).

- **Justification:** Complies with UK/EU consumer-protection law without maintaining custom VAT tables in `App2`, prevents `Customer` tax-evasion via checkout country switching, and ensures exact alignment between displayed storefront prices and Stripe Checkout totals.

### adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md: Jurisdiction-Bound Official Exchange Rate Sources for Ledger Valuation

- **Decision:** Each `App4` instance is permanently bound at onboarding to the mandatory statutory rate source of its `tax_country`, restricted to currencies published by both Stripe and that source:
  
  - **`GB` (`GBP`):** `hmrc_monthly` — HMRC Monthly Exchange Rates via UK Trade Tariff API (`calendar_month_of_issue`).
  
  - **`CA` (`CAD`):** `boc_daily` — Bank of Canada Daily Exchange Rates via Valet API (`issue_date_or_closest_preceding`).
  
  - **`EU` (`EUR` & non-Euro EU states):** `ecb_daily` — European Central Bank Daily Reference Rates (`latest_before_issue`, except **Poland (`PL`)** which enforces `previous_working_day`).
  
  - **`US` (`USD`):** `ecb_daily` — European Central Bank Daily Reference Rates (`latest_before_issue`).
    Non-base pairs triangulate through the source's base currency (`EUR`, `GBP`, or `CAD`) using exact `Python decimal` arithmetic; document issuance blocks if a required rate is unpublished.

- **Authoritative Basis:**
  
  - *UK HMRC VAT Notice 700, §7.6* (tertiary legislation authorizing HMRC monthly period rates) & *FRS 102, §30.8*.
  
  - *Canada Income Tax Act (R.S.C., 1985, c. 1, 5th Supp.), s. 261(1)*, *CRA Income Tax Folio S5-F4-C1*, & *CRA GST/HST Memorandum 3-6* (Bank of Canada rates are an accepted source).
  
  - *EU VAT Directive 2006/112/EC, Art. 91(2)* (mandating acceptance of latest ECB reference rates across all member states) & *Polish VAT Act (Ustawa o VAT), Art. 31a* (last working day prior to tax point).
  
  - *US IRS, Yearly Average Currency Exchange Rates guidance* (any posted exchange rate, used consistently).

- **Justification:** Commercial feeds (such as XE or Open Exchange Rates) are not accepted by default under UK HMRC and EU VAT law. Binding directly to official government/central-bank feeds guarantees statutory audit validity at zero API licensing cost, while reusing `ecb_daily` for `US` satisfies IRS consistency rules without adding a fourth external API integration.

## 5. Accounting, Lifecycle, Security & Export Decisions

### adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md: Dual-Basis Foreign Currency Measurement & Proportional Realised FX Gain/Loss

- **Decision:** Documents (`invoice`, `quotes`, `sales_orders`, `bookings`, `customer_packages`) convert to `system_currency` at the statutory `document_rate` on issue/receipt date (quotes, orders, bookings, and packages are indicative only). Cash movements (`payment`, `refund`, `chargeback`) record strictly at the settled `system_currency` amount from the Stripe `BalanceTransaction` or bank statement. Realised FX gain/loss is computed proportionally upon final settlement (`Settled system_amount − Proportional Document system_amount` for payments; `Proportional Original Payment system_amount − Refund system_amount` for refunds/chargebacks) and reported on a dedicated monthly Profit & Loss line.

- **Authoritative Basis:** *IAS 21, paras. 21 & 28–29* (initial recognition at transaction-date rate; settlement recognition of exchange differences in profit or loss); *US GAAP ASC 830-20-35*; *UK FRS 102, §30.7–30.10*.

- **Justification:** Ensures the `App4` cash ledger reconciles to the exact minor unit against the `Client`'s Stripe payouts and bank statements while preserving statutory tax-point valuations on invoices.

### adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md: Single Tax-Point Invoice Trigger, Post-Issue Immutability & Credit Notes

- **Decision:** Every advance payment (full payment, deposit, package purchase, or paid shop order) immediately issues a **Paid Invoice** on the payment date; service completion issues a **Balance Invoice** only if an unpaid remainder exists (`contract_total − settled_payments > 0`). Only `draft` invoices may be cancelled; issued invoices are permanently immutable and cannot be voided. Every refund, return, post-issue adjustment, or lost chargeback issues a formal **Credit Note** (`CN-{YYYY}-{SEQ}`) referencing the original invoice at its original currency, tax rates, and `exchange_rate`, reversing the tax the same way the sale was recorded. Service cancellations follow per-service policy fields (`free_cancel_hours`, `refund_percentage`, `no_show_forfeit_deposit`).

- **Authoritative Basis:** *UK VATA 1994, s. 6(4)* & *EU VAT Directive 2006/112/EC, Art. 65* (tax point created on receipt of advance payment); *EU VAT Directive Art. 90 & Art. 219* & *HMRC VAT Notice 700, §18.2* (prohibition on voiding issued VAT invoices; mandatory credit notes at original supply tax rate).

- **Justification:** Eliminates double-invoicing and erroneous overdue reminders on paid bookings, preserves an unbroken statutory audit trail, and guarantees tax collected less credit notes matches Stripe Tax reversals.

### adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md: Monetary Precision, Stripe Minor-Unit Scaling & Webhook Idempotency

- **Decision:** All stored monetary amounts use exact minor-unit integers (`BIGINT`), exchange rates use exact published strings (`TEXT`), and all server calculations execute in `Python decimal` (half-up rounding). Stripe outbound/inbound amounts follow Stripe's currency rules (including `ISK` and `UGX` ×100 / ÷100 scaling). All Stripe webhooks verify cryptographic signatures prior to persistence, deduplicate by `event.id` in `webhook_log`, and process canonical Checkout (`checkout.session.completed`, `checkout.session.async_payment_succeeded`), PaymentIntent (`payment_intent.succeeded`), Refund (`charge.refunded`), Dispute (`charge.dispute.created`, `charge.dispute.closed`), and Payout (`payout.paid`, `payout.failed`) events.

- **Authoritative Basis:** *Stripe Currency & Webhook Security Specifications*; *OWASP API Security Top 10 (API1:2023 Broken Object Level Authorization / IDOR)*.

- **Justification:** Eliminates IEEE-754 floating-point drift, prevents duplicate ledger entries from webhook retries, ensures delayed payment methods (e.g., SEPA Direct Debit) are captured cleanly, and protects private `R2` invoice PDFs/XMLs via strict RBAC (`Owner`, `Manager`, or owning `Customer`).

### adr-structured-b2b-e-invoicing-and-canonical-accounting-exports.md: Structured B2B E-Invoicing (`EN 16931`) & Canonical Accounting Exports

- **Decision:** For every issued invoice with a Stripe-Tax-validated `customer_tax_id`, `App2` generates and archives an **EN 16931-compliant UBL 2.1 XML** file in `R2` alongside the PDF (automated Peppol Access Point routing deferred to a post-MVP module). Period books export in canonical formats for **Xero**, **QuickBooks Online**, **Wave** (preserving invoice `exchange_rate` and payment `actual_rate`, accounting for Wave's native XE invoice conversion rule), and **Canonical CSV**.

- **Authoritative Basis:** *EU Directive 2014/55/EU* & *CEN EN 16931* (European electronic invoicing semantic data model); *EU B2B E-Invoicing Mandates (2026)*; *UK HMRC Digital Strategy (B2B e-invoicing mandate effective 1 April 2029)*.

- **Justification:** Future-proofs `App4` for mandatory UK and EU B2B structured e-invoicing without incurring third-party Peppol Access Point fees during MVP, while enabling friction-free handoff of `App4` financial records to the `Client`'s external accountant or accounting software.

## 6. Quick-Reference Decision Matrix

| **Decision Reference** | **Domain** | **Core Rule** | **Primary Statutory / Authoritative Source** |
| ---------------------- | ---------- | ------------- | -------------------------------------------- |
| **adr-single-tenant-database-isolation-and-repository-hierarchy.md** | Architecture | `project-library-global` -> `App1` -> `App2` -> `App3` -> isolated single-tenant `App4` PostgreSQL DB | *GDPR Art. 25 & 32*; *IFRS Conceptual Framework* |
| **adr-strict-one-way-schema-dependency.md** | Schema | One-way common-to-trade isolation; zero downward FKs from ledger tables | *IFRS / GAAP Subledger Separation* |
| **adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md** | Gateway & Tax | Stripe-only + mandatory **Stripe Tax Basic** (Tax Complete not offered); each sale recorded once; supported `Client` jurisdictions: `GB`/EU-27/`US`/`CA` only (no `CH`/LI/NO/IS); `Customer` = any Stripe-supported country | *UK VATA 1994 Sch. 1*; *EU Dir. 2006/112/EC Art. 59c*; *Wayfair*; *Canada ETA s. 148* |
| **adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md** | Currency | Immutable `system_currency`; 3 display modes; 24h dynamic FX conversion; Checkout charges local, settles in `system_currency`; `CHF` eligible as `Customer` display/checkout currency where Stripe + `rate_source` support | *IAS 21*; *ASC 830*; *FRS 102 §30*; *ISO 4217* |
| **adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md** | Storefront Tax | UK/EU B2C VAT-inclusive (cached Stripe Tax nominal rate); US/CA/RoW/B2B tax-exclusive; locked Checkout country | *UK Price Marking Order 2004*; *EU Dir. 98/6/EC Art. 2*; *EU VAT Dir. Art. 196* |
| **adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md** | Ledger FX | `GB`->`hmrc_monthly`; `CA`->`boc_daily`; `EU`&`US`->`ecb_daily` (`PL`->`previous_working_day`) | *HMRC Notice 700 §7.6*; *CRA Folio S5-F4-C1*; *EU VAT Dir. Art. 91(2)*; *Polish VAT Act Art. 31a*; *IRS exchange rate guidance* |
| **adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md** | FX Gain/Loss | Accrual docs at `document_rate`; cash at `BalanceTransaction`/bank settled amount; proportional realised FX gain/loss | *IAS 21 paras. 21, 28–29*; *ASC 830-20-35*; *FRS 102 §30.7–30.10* |
| **adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md** | Invoicing | Paid invoice on advance payment; balance invoice on completion if >0; immutable post-issue; Credit Notes (`CN-...`) for refunds | *UK VATA 1994 s. 6(4)*; *EU VAT Dir. Art. 65, 90, 219*; *HMRC Notice 700 §18.2* |
| **adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md** | Precision & Ops | Minor-unit `BIGINT` + `Python decimal`; `ISK`/`UGX` ×100/÷100; verified idempotent Checkout/PI/Refund/Dispute/Payout webhooks | *Stripe API Specs*; *OWASP API1:2023 (IDOR)* |
| **adr-structured-b2b-e-invoicing-and-canonical-accounting-exports.md** | E-Invoice & Export | `EN 16931` UBL 2.1 XML archived on B2B invoices; canonical exports for Xero, QuickBooks, Wave, CSV | *EU Dir. 2014/55/EU (EN 16931)*; *UK HMRC 2029 E-Invoicing Mandate* |

## 7. Superseding Entries

| Date | Decision Reference | Superseding rule | Basis |
|---|---|---|---|
| 2026-12-08 | adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md | Stripe Tax Complete is optional; cash is an offline method; each sale is recorded in Stripe Tax exactly once | Stripe Tax reporting documentation; Tax Complete availability varies by region |
| 2026-12-08 | adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md | Tax is reversed the same way the sale was recorded | Stripe Tax reporting documentation |
| 2026-12-11 | adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md | Mybizz works only with Stripe Tax Basic; Stripe Tax Complete is not offered; cheque and card readers are not payment methods; Mybizz-Subs memberships may be paid by Stripe Direct Debit | `mybizz-suite-decisions.md`, decisions 2, 3 and 9 |

## Links

- **Uses:** [[[default:adr-global/adr-single-tenant-database-isolation-and-repository-hierarchy]]](C:/dev/project-library-global/adr-global/adr-single-tenant-database-isolation-and-repository-hierarchy.md) (isolation decision); [[[default:adr-global/adr-strict-one-way-schema-dependency]]](C:/dev/project-library-global/adr-global/adr-strict-one-way-schema-dependency.md) (schema dependency decision); [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (gateway and tax decision); [[[default:shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization]]](C:/dev/project-library-global/shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md) (currency decision); [[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md) (price display decision); [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) (rate source decision); [[[default:shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md) (exchange gain decision); [[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md) (invoice decision); [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (money precision decision); [[[default:adr-global/adr-structured-b2b-e-invoicing-and-canonical-accounting-exports]]](C:/dev/project-library-global/adr-global/adr-structured-b2b-e-invoicing-and-canonical-accounting-exports.md) (e-invoicing decision).
- **Topics:** personal data and law; payments.
