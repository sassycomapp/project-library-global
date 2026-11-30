---
title: "new-adr-to-make"
doc-id: "mb-7371202b"
updated: "2026-11-30"
---


### 1. `adr-onboarding-finality.md`

Markdown

```
---
title: "Onboarding Finality"---

# ADR: Onboarding Finality

## Status
Ratified

## Context
- `App4` Client Instances rely on immutable legal, tax, and currency baselines established during `Owner` onboarding to preserve historical accounting integrity, statutory compliance, and single-tenant isolation.
- Ambiguity regarding which onboarding inputs remain mutable in Settings versus which inputs lock permanently upon confirmation creates regulatory and ledger corruption risks.

## Decision
1. **Onboarding Exit Gate:**
   - A `Client` exits onboarding strictly upon `Owner` confirmation of all mandatory onboarding inputs (`tax_country`, `system_currency`, `rate_source`, `rate_timing`, connected Stripe account with `settlement_currency == system_currency`, active Stripe Tax, and active Stripe Tax Complete subscription).
2. **Permanently Immutable Onboarding Fields:**
   - Upon `Owner` confirmation during onboarding, the following fields lock permanently and cannot be altered in Settings or by `Mybizz-Live` support:
     - `tax_country` (`ISO 3166-1 alpha-2`: `GB`, `CA`, `US`, or an EU member state).
     - `system_currency` (`ISO 4217`: derived from `tax_country`).
     - `rate_source` (`hmrc_monthly`, `boc_daily`, or `ecb_daily`, derived from `tax_country`).
     - `rate_timing` (`calendar_month_of_issue`, `issue_date_or_closest_preceding`, `latest_before_issue`, or `previous_working_day`, derived from `tax_country`).
   - Online payment gateway provider (`Stripe`) and tax engine (`Stripe Tax` + `Stripe Tax Complete`) are mandatory and non-substitutable across all `App4` instances.
3. **Mutable Settings Fields:**
   - All non-locked operational configuration remains editable in `App4` Settings after onboarding by authorized roles (`Owner` with fresh MFA for payment/tax credentials):
     - Connected Stripe account API credentials / webhook secrets (restricted to accounts whose `settlement_currency` equals `system_currency`).
     - Storefront currency display mode (`system_currency` only, single nominated currency, or `Customer`-region currency) and commercial rounding/margin parameters.
     - Business profile details, branding, catalog pricing (`system_price`), and per-service cancellation policies.
4. **Owner Data Rights & Retention Boundary:**
   - The `Owner` may export all `App4` business and financial records at any time in canonical formats (`Xero`, `QuickBooks Online`, `Wave`, `CSV`, and private `R2` invoice PDFs / `EN 16931` XMLs) in accordance with *UK GDPR / EU GDPR (EU) 2016/679, Art. 20*.
   - The `Owner` may not alter or delete immutable issued invoices, credit notes, or audit log records required for statutory tax retention (*UK VATA 1994, Sch. 11, para. 6*; *EU VAT Directive 2006/112/EC, Art. 242–244*).
5. **Management Scope Isolation (`App5`):**
   - `App5` (`Mybizz-Live` management application) governs `Mybizz-Live` subscription administration via Paddle.com and maintains separate data tables independent of `App4` PostgreSQL databases.

## Authoritative Citations
- *IAS 21, paras. 8–12 & 35–37* (Functional currency determination and restriction on arbitrary functional currency changes).
- *UK GDPR / EU GDPR (EU) 2016/679, Art. 20* (Right to data portability).
- *UK Value Added Tax Act 1994, Schedule 11, para. 6* & *EU Council Directive 2006/112/EC, Art. 242–244* (Statutory accounting record retention).

## Related Documents
- `adr-onboarding-vs-settings-boundary.md`
- `adr-fin-01.md`
- `adr-fin-03.md`
- `adr-fin-04.md`
- `adr-fin-06.md`
```

### 2. `adr-onboarding-vs-settings-boundary.md` (Updated Links & Locked Field List)

Markdown

```
---
title: "Onboarding vs. Settings Boundary"---

# ADR: Onboarding vs. Settings Boundary

## Status
Ratified

## Context
- `App2` separates one-time foundational jurisdictional setup (Onboarding) from ongoing commercial and operational configuration (Settings) inside every `App4` Client Instance.
- Clear boundaries prevent `Owners` from altering foundational tax or currency parameters after trade records exist while preserving day-to-day operational flexibility.

## Decision
1. **Onboarding Domain (One-Time Foundational Lock):**
   - Captures and permanently locks `tax_country`, `system_currency`, `rate_source`, and `rate_timing` upon `Owner` confirmation.
   - Enforces connection of a Stripe account with `settlement_currency == system_currency`, activation of Stripe Tax across online and offline transactions, and activation of Stripe Tax Complete.
   - Displays mandatory EU ECB reference-rate notification guidance where applicable (*EU VAT Directive 2006/112/EC, Art. 91(2)*).
2. **Settings Domain (Ongoing Operational Configuration):**
   - Governs mutable operational parameters after onboarding completion:
     - Storefront currency display mode (`system_currency` only, single nominated currency, or `Customer`-region currency) and commercial rounding/margin rules.
     - Stripe API credential rotation (requiring `Owner` role and fresh multi-factor authentication).
     - Timezone, localization preferences, business profile, catalog items (`system_price`), tax codes, and per-service cancellation policies.
3. **Boundary Enforcement:**
   - Once onboarding confirmation completes, `App2` disables write access to all locked onboarding fields at both UI and server-function layers.

## Authoritative Citations
- *IAS 21, paras. 35–37* (Consistency of functional currency across reporting periods).
- *EU Council Directive 2006/112/EC, Art. 91(2)* (Member state ECB exchange-rate notification rules).

## Related Documents
- `adr-onboarding-finality.md`
- `adr-fin-03.md`
- `adr-fin-04.md`
- `adr-fin-06.md`
```

### 3. `adr-fin-01.md`

Markdown

```
---
title: "ADR-FIN-01: Single-Tenant Database Isolation (App2 / App4) and Repository Hierarchy"---

# ADR-FIN-01: Single-Tenant Database Isolation (App2 / App4) and Repository Hierarchy

## Status
Ratified

## Context
- `Mybizz-Live` operates multiple commercial projects (`Mybizz-CS`, `Mybizz-Shop`, `Mybizz-FDA`) built on Anvil.works and hosted on Hetzner infrastructure.
- Shared governance must coexist with strict product packaging independence and complete isolation of each `Client`'s operational and financial data.

## Decision
1. **Repository & Application Hierarchy:**
   - `project-library-global` holds all cross-project specifications, ADRs, schema contracts, security policies, and financial governance common to all `Mybizz-Live` commercial projects; exists solely to govern `App1` development.
   - `App1` serves as the development environment for an individual commercial project, holding only project-specific design and standards extending `project-library-global`.
   - `App2` (Master-Template) is packaged as a self-contained, standalone dependency containing all executable server logic, UI forms, and schema contracts for a single commercial product, carrying zero `Client` or `Customer` data.
   - `App3` serves as the cloning master used to provision isolated `App4` instances from `App2`.
   - `App4` (Client Instance) operates as a dedicated, single-tenant production application hosted on Anvil Server / Hetzner with its own private PostgreSQL database, inheriting `App2` as a dependency with zero local code overrides (strictly non-multi-tenant).
   - `App5` serves exclusively as `Mybizz-Live`'s internal management application (governing `Mybizz-Live` subscriptions via Paddle.com; outside `App4` financial ledger scope).
   - `Mybizz-FDA` operates as a Front Desk Assistant CRM variant and excludes trade and financial ledger modules.

## Authoritative Citations
- *EU GDPR (EU) 2016/679, Art. 25 & Art. 32* (Data Protection by Design and Default; technical isolation of controller and processor datasets).
- *UK Data Protection Act 2018* (Technical and organizational data security measures).
- *IFRS Conceptual Framework, Chapter 3* (Reporting entity boundary separation).

## Justification
- Physical PostgreSQL database isolation per `App4` instance eliminates cross-tenant data leakage (`IDOR` / tenant-filter defects), simplifies jurisdiction-specific backups and right-to-erasure compliance, and enables independent packaging of `App2` releases per commercial product.
```

### 4. `adr-fin-02.md`

Markdown

```
---
title: "ADR-FIN-02: Strict One-Way Schema Dependency (Common-to-Trade Isolation)"---

# ADR-FIN-02: Strict One-Way Schema Dependency (Common-to-Trade Isolation)

## Status
Ratified

## Context
- `Mybizz-CS` (consulting and services) and `Mybizz-Shop` (e-commerce) share identical financial, tax, currency, and ledger requirements while maintaining distinct commercial trade workflows.
- Bidirectional foreign keys or colliding vertical table names prevent clean reuse of common financial modules across commercial projects.

## Decision
1. **Common-to-Trade Isolation Rule:**
   - Core financial tables (`exchange_rates`, `invoice`, `invoice_items`, `credit_notes`, `credit_note_items`, `payments`, `webhook_log`, `financial_audit_log`) reside in the common ledger layer of `App2` and hold zero foreign keys pointing into vertical trade tables (`bookings`, `service_orders`, `customer_packages`, `shop_orders`, `carts`, `gift_cards`).
   - Vertical trade tables hold upward link arrays (`invoice_ids`, `payment_ids`, `credit_note_ids`) referencing the common financial tables.
2. **Vertical Table Disambiguation & Line-Level Normalization:**
   - Vertical order tables are explicitly disambiguated (`service_orders` in `Mybizz-CS` versus `shop_orders` in `Mybizz-Shop`).
   - `invoice_items` and `credit_note_items` store line-level `line_type` (`service`, `goods`, `delivery`, `package`), `tax_code`, `tax_rate`, `tax_amount`, and `discount_amount`.

## Authoritative Citations
- *IFRS Conceptual Framework* & *US GAAP General Ledger / Subledger Isolation Principles* (Domain-agnostic general ledger architecture).

## Justification
- Eliminates circular schema dependencies between common financial modules and vertical trade modules, ensures mixed-rate e-commerce carts and service bookings execute through one unified tax and invoicing engine, and prevents table-name collisions in `App2`.
```

### 5. `adr-fin-03.md`

Markdown

```
---
title: "ADR-FIN-03: Stripe-Only Online Gateway and Mandatory Stripe Tax / Stripe Tax Complete Delegation"---

# ADR-FIN-03: Stripe-Only Online Gateway and Mandatory Stripe Tax / Stripe Tax Complete Delegation

## Status
Ratified

## Context
- `Clients` operating in the UK, EU, US, and Canada sell to `Customers` worldwide across complex VAT, GST/HST/PST, and state economic nexus regimes.
- Supporting multiple online payment gateways (`PayPal`) or maintaining custom tax-rate and threshold tables inside `App2` creates dual-settlement edge cases and regulatory maintenance liability for `Mybizz-Live`.

## Decision
1. **Single Online Payment Gateway:**
   - Stripe Payments and Stripe Checkout constitute the sole online payment gateway across all `App4` instances (`PayPal` permanently discontinued).
   - `App4` continues to support manual offline payments (`bank_transfer`, `cheque`) and commercial payment terms (e.g., Net 30 on invoice).
2. **Mandatory Stripe Tax & Stripe Tax Complete:**
   - Every `Client` must connect its own Stripe account (`settlement_currency == system_currency`), activate **Stripe Tax** across all online and off-Stripe/offline invoices (`POST /v1/tax/transactions/create_from_calculation`), and subscribe to **Stripe Tax Complete**.
   - `App2` maintains zero custom tax-rate tables and zero custom nexus/threshold calculation tables.

## Authoritative Citations
- *UK Value Added Tax Act 1994, Schedule 1* (£90,000 rolling 12-month mandatory VAT registration threshold).
- *EU Council Directive 2006/112/EC, Art. 59c* & *EU VAT One Stop Shop (OSS)* (€10,000 EU-wide B2C distance-selling threshold; €0 threshold for non-EU sellers).
- *South Dakota v. Wayfair, Inc., 585 U.S. 162 (2018)* (US state-by-state economic nexus thresholds, typically $100,000 gross sales or 200 transactions; $500,000 in CA, NY, TX).
- *Canada Excise Tax Act (R.S.C., 1985, c. E-15), s. 148 & s. 211.11* (CAD $30,000 four-quarter small-supplier GST/HST threshold).
- *Stripe Tax & Stripe Tax Complete Specifications* (Unified online/offline tax transaction logging, threshold monitoring, and filing delegation).

## Justification
- Discontinuing `PayPal` eliminates foreign-balance holding ambiguities and duplicate webhook infrastructure. Mandating Stripe Tax and Stripe Tax Complete transfers continuous rate maintenance, threshold tracking, B2B tax-ID validation, and statutory tax filing to a certified tax processor and the `Client`, removing legal and maintenance liability from `Mybizz-Live`.
```

### 6. `adr-fin-04.md`

Markdown

```
---
title: "ADR-FIN-04: Immutable System Currency and Dynamic Storefront Currency Localization"---

# ADR-FIN-04: Immutable System Currency and Dynamic Storefront Currency Localization

## Status
Ratified

## Context
- `Clients` report taxes and maintain books in one home functional currency while selling internationally to `Customers` across Stripe-supported jurisdictions.
- `App2` requires deterministic storefront currency presentation and gateway settlement rules that prevent conversion drift and preserve accounting integrity.

## Decision
1. **Immutable `system_currency`:**   - `Client` selects `tax_country` and `system_currency` (`ISO 4217`) once during onboarding; both settings lock permanently upon confirmation.   - `Client` enters and stores all base catalog prices in `system_currency`, excluding tax (`system_price`).2. **Storefront Currency Display Modes (`App4` Dashboard Setting):**   - `Client` selects one of three storefront presentation modes:     - **System Currency Only:** All `Visitors` and `Customers` view and pay in `system_currency`.     - **Single Nominated Currency:** All `Visitors` and `Customers` view and pay in one `Client`-selected currency from the eligible universe.     - **Customer-Region Currency:** `Visitors` and `Customers` view and pay in their regional currency (resolved via geolocation or country selector, falling back to `system_currency` if ineligible).3. **Dynamic Daily Conversion & Checkout Settlement:**   - Non-system catalog prices recalculate dynamically every 24 hours from `system_price` using the `Client`'s assigned statutory FX feed plus optional `Client`-configured commercial rounding/margin parameters (`Option A`).   - Stripe Checkout charges the `Customer` in the displayed localized currency and converts funds at capture into the `Client`'s `system_currency` settlement balance; Stripe Adaptive Pricing and checkout-time gateway currency conversion are prohibited.## Authoritative Citations- *IAS 21, paras. 8–12 & 35–37* (Functional currency determination and restriction on arbitrary functional currency changes).- *US GAAP ASC 830-10-45* (Functional currency rules).- *UK FRS 102, §30.2–30.5* (Functional currency measurement).- *ISO 4217* (Currency codes and minor-unit definitions) & *ISO 3166-1 alpha-2* (Country codes).## Justification- Locking `system_currency` prevents historical ledger distortion across accounting periods. Charging in the `Customer`'s displayed currency eliminates checkout price shock, while settling in `system_currency` ensures every Stripe payout matches the `Client`'s domestic tax-reporting currency.
```

### 7. `adr-fin-05.md`

Markdown

```
---
title: "ADR-FIN-05: Statutory Tax-Inclusive vs. Tax-Exclusive Storefront Pricing and Checkout Country Lock"---

# ADR-FIN-05: Statutory Tax-Inclusive vs. Tax-Exclusive Storefront Pricing and Checkout Country Lock

## Status
Ratified

## Context
- Consumer protection laws in the UK and EU mandate VAT-inclusive retail price display, whereas US and Canadian commercial conventions display tax-exclusive prices and add tax at checkout.
- Passing VAT-inclusive prices into Stripe Tax without aligning storefront display rates and locking `Customer` country risks net-revenue distortion and tax-rate mismatches.

## Decision
1. **Storefront Tax Display Rules:**
   - **UK and EU Consumers (`B2C`):** Catalog prices display **VAT-inclusive**, calculated from a daily cached Stripe Tax nominal calculation per `(customer_country, tax_code)`, and pass `tax_behavior: 'inclusive'` to Stripe Checkout.
   - **US, Canada, Rest of World & Validated Cross-Border `B2B`:** Catalog prices display **tax-exclusive** and pass `tax_behavior: 'exclusive'` to Stripe Checkout.
2. **Checkout Country Confirmation & Lock:**
   - `Customer` country is confirmed prior to Stripe Checkout session creation (`shipping_address_collection.allowed_countries = [country]` for physical goods; mandatory billing address for all sales).
   - Post-payment discrepancies between confirmed country and Stripe billing/shipping country flag the order for `Client` review prior to fulfilment.

## Authoritative Citations
- *UK Price Marking Order 2004 (SI 2004/102)* (Mandatory VAT-inclusive consumer pricing in Great Britain).
- *EU Directive 98/6/EC, Art. 2* (Mandatory selling-price transparency inclusive of VAT and all taxes for EU consumers).
- *EU Council Directive 2006/112/EC, Art. 196* (Cross-border B2B reverse-charge mechanism).

## Justification
- Satisfies UK and EU consumer-protection statutes without maintaining custom VAT-rate tables in `App2`, prevents `Customer` tax manipulation via checkout country switching, and guarantees exact parity between displayed storefront prices and Stripe Checkout totals.
```

### 8. `adr-fin-06.md`

Markdown

```
---
title: "ADR-FIN-06: Jurisdiction-Bound Official Exchange Rate Sources for Ledger Valuation"---

# ADR-FIN-06: Jurisdiction-Bound Official Exchange Rate Sources for Ledger Valuation

## Status
Ratified

## Context
- Tax authorities in the UK, Canada, EU, and US impose strict rules on acceptable exchange rate sources for converting foreign-currency invoices and tax amounts into `system_currency` on the tax point.
- Commercial aggregators (such as XE or Open Exchange Rates) are not accepted by default under UK HMRC and EU VAT law and incur recurring API licensing fees.

## Decision
1. **Mandatory Rate Source Assignment by `tax_country`:**   - Each `App4` instance is permanently bound at onboarding to the official rate source of its `tax_country`, restricted strictly to currencies published by both Stripe and that source:     - **`GB` (`GBP`):** `hmrc_monthly` — HMRC Monthly Exchange Rates via UK Trade Tariff API (`https://www.trade-tariff.service.gov.uk/api/v2/exchange_rates/files/monthly_xml_{YYYY}-{M}.xml`), timing `calendar_month_of_issue`.     - **`CA` (`CAD`):** `boc_daily` — Bank of Canada Daily Exchange Rates via Valet API (`https://www.bankofcanada.ca/valet/observations/FX{CCY}CAD/json`), timing `issue_date_or_closest_preceding`.     - **`EU` (`EUR` & non-Euro EU states):** `ecb_daily` — European Central Bank Daily Reference Rates (`https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`), timing `latest_before_issue` (published ~16:00 CET), except **Poland (`PL`)** which enforces `previous_working_day`.     - **`US` (`USD`):** `ecb_daily` — European Central Bank Daily Reference Rates, timing `latest_before_issue`.2. **Triangulation & Missing-Rate Safeguard:**
   - Non-base currency pairs triangulate through the source's base currency (`EUR` for ECB, `GBP` for HMRC, `CAD` for BOC) in exact `Python decimal` arithmetic.   - If a required published rate is unavailable for the document date, document issuance blocks with an explicit retry message until publication completes.## Authoritative Citations- *UK HMRC VAT Notice 700, §7.6* (Tertiary legislation authorizing HMRC monthly period rates for VAT conversion) & *UK FRS 102, §30.8*.- *Canada Income Tax Act (R.S.C., 1985, c. 1, 5th Supp.), s. 261(1)*, *CRA Income Tax Folio S5-F4-C1*, & *CRA GST/HST Memorandum 3-6* (Mandating Bank of Canada exchange rates).- *EU Council Directive 2006/112/EC, Art. 91(2)* (Mandating member-state acceptance of latest ECB reference rates) & *Polish VAT Act (Ustawa o VAT), Art. 31a* (Mandating the last working day preceding the tax point).- *US IRS Publication 538* (Accepting any reputable, consistently applied published daily spot rate).## Justification- Direct ingestion from official government and central-bank feeds guarantees statutory audit compliance across all supported jurisdictions at zero API cost, while reusing `ecb_daily` for `US` satisfies IRS consistency requirements without introducing a fourth external feed dependency.
```

### 9. `adr-fin-07.md`

Markdown

```
---
title: "ADR-FIN-07: Dual-Basis Foreign Currency Measurement and Proportional Realised FX Gain/Loss"---

# ADR-FIN-07: Dual-Basis Foreign Currency Measurement and Proportional Realised FX Gain/Loss

## Status
Ratified

## Context
- Foreign-currency invoices issued on Day 1 and settled on Day 30 (or settled immediately through Stripe currency conversion) exhibit exchange-rate differences between the tax-point valuation and the actual cash settled into the `Client`'s bank or Stripe balance.

## Decision
1. **Dual-Basis Measurement:**
   - **Accrual & Tax-Point Documents:** `invoice`, `quotes`, `orders`, `bookings`, `customer_packages`, and unpaid `expenses` convert to `system_currency` at the statutory `document_rate` on their issue/receipt date (`quotes`, `orders`, `bookings`, and `customer_packages` are indicative only and produce zero FX gain/loss).
   - **Cash Movements:** `payment`, `refund`, and `chargeback` records persist strictly at the actual `system_currency` amount credited to or debited from the `Client`'s Stripe `BalanceTransaction` or bank statement (`status = 'awaiting_conversion'` if Stripe settles into a non-system currency balance until manual conversion entry).
2. **Proportional Realised FX Gain/Loss Formula:**
   - Computed upon final settlement (`status != 'awaiting_conversion'`); equals `0` when `currency == system_currency`:
     - **Payment:** $\text{Realised FX Gain/Loss} = \text{Settled } \texttt{system\_amount} - \left(\text{Invoice } \texttt{system\_amount} \times \frac{\text{Payment } \texttt{amount}}{\text{Invoice } \texttt{total\_amount}}\right)$     - **Refund / Chargeback:** $\text{Realised FX Gain/Loss} = \left(\text{Original Payment } \texttt{system\_amount} \times \frac{\text{Refund } \texttt{amount}}{\text{Original Payment } \texttt{amount}}\right) - \text{Refund } \texttt{system\_amount}$   - Reported on a dedicated line item (`Realised Exchange Gains and Losses`) on the monthly Profit & Loss report.## Authoritative Citations- *IAS 21, paras. 21 & 28–29* (Initial transaction-date recognition and settlement recognition of exchange differences in profit or loss).- *US GAAP ASC 830-20-35* (Foreign currency transaction gain and loss recognition).- *UK FRS 102, §30.7–30.10* (Foreign currency transactions and settlement differences).## Justification- Guarantees that `App4` cash balances reconcile to the exact minor unit against Stripe payouts and bank statements while preserving statutory tax-point valuations on invoices and supporting both full and partial instalment settlements.
```

### 10. `adr-fin-08.md`

Markdown

```
---
title: "ADR-FIN-08: Single Tax-Point Invoice Trigger, Post-Issue Immutability and Credit Notes"---

# ADR-FIN-08: Single Tax-Point Invoice Trigger, Post-Issue Immutability and Credit Notes

## Status
Ratified

## Context
- Advance payments (deposits, full upfront booking payments, package purchases, and paid shop orders) create immediate statutory VAT/tax points prior to service delivery.
- Voiding or editing issued invoices violates statutory audit trails and breaks synchronization with Stripe Tax transactions.

## Decision
1. **Single Tax-Point Invoice Trigger:**
   - Every successful advance payment immediately issues a **Paid Invoice** dated at payment receipt, locking `exchange_rate`, `system_amount`, and `tax_amount_system`.
   - Service completion issues a **Balance Invoice** if and only if `contract_total − settled_payments > 0`.
2. **Post-Issue Immutability & Formal Credit Notes:**
   - Only `draft` invoices may be edited or cancelled; issued invoices are permanently immutable and cannot be voided.
   - Every full or partial refund, merchandise return, post-issue discount, or lost chargeback issues a formal **Credit Note** (`CN-{YYYY}-{SEQ}`) referencing the original invoice, preserving the original invoice's currency, tax rates, and `exchange_rate`, and executing `POST /v1/tax/transactions/create_reversal` in Stripe Tax.
3. **Per-Service Cancellation Policies:**
   - Each `service` defines configurable cancellation rules (`free_cancel_hours`, `refund_percentage`, `no_show_forfeit_deposit`, defaulting to deposit retained on no-show), executed atomically via `refund_service` and Credit Note issuance.

## Authoritative Citations
- *UK Value Added Tax Act 1994, s. 6(4)* & *EU Council Directive 2006/112/EC, Art. 65* (Tax point triggered upon receipt of advance payment).
- *EU Council Directive 2006/112/EC, Art. 90 & Art. 219* & *UK HMRC VAT Notice 700, §18.2* (Prohibition on voiding issued VAT invoices; mandatory credit notes at original supply tax rate).

## Justification
- Prevents double-invoicing and erroneous overdue alerts on paid bookings, maintains an unbroken statutory audit trail, and ensures net tax reported in `App4` matches Stripe Tax filings.
```

### 11. `adr-fin-09.md`

Markdown

```
---
title: "ADR-FIN-09: Monetary Precision, Stripe Minor-Unit Scaling and Webhook Idempotency"---

# ADR-FIN-09: Monetary Precision, Stripe Minor-Unit Scaling and Webhook Idempotency

## Status
Ratified

## Context
- Floating-point arithmetic, unscaled zero-decimal/special-case Stripe currencies, duplicate webhook deliveries, and insecure document storage expose financial ledgers to rounding drift, double-posting, and unauthorized data access.

## Decision
1. **Precision & Stripe Currency Scaling:**
   - All stored monetary columns persist as exact whole minor-unit integers (`BIGINT`), exchange rates persist as exact published strings (`TEXT`), and all server calculations execute in `Python decimal` with half-up rounding.
   - Stripe outbound and inbound amounts follow Stripe's currency rules, including zero-decimal currencies (`JPY`, `KRW`) and `ISK` two-decimal scaling (`×100` outbound, `÷100` inbound).
2. **Webhook Verification, Idempotency & Event Scope:**
   - Every incoming Stripe webhook verifies cryptographic signatures prior to database writes and deduplicates by `event.id` in `webhook_log`.
   - Canonical handled events: `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `payment_intent.succeeded` (expanding `latest_charge.balance_transaction`), `charge.refunded`, `charge.dispute.created`, `charge.dispute.closed`, `payout.paid`, and `payout.failed`.
3. **Private Document Storage & RBAC:**
   - Issued invoice and credit-note PDFs and XMLs reside in private Cloudflare `R2` storage (`pdf_r2_key`, `einvoice_xml_r2_key`), never as public URLs or Anvil `BlobMedia` columns, and are served exclusively via server calls enforcing `Owner`, `Manager`, or owning-`Customer` authorization.

## Authoritative Citations
- *Stripe Currency & Webhook Security Specifications* (Minor-unit rules, signature verification, and idempotent event handling).
- *OWASP API Security Top 10 — API1:2023 (Broken Object Level Authorization / IDOR)*.

## Justification
- Eliminates IEEE-754 floating-point errors, prevents duplicate ledger entries on Stripe webhook retries, captures delayed payment methods cleanly, and protects confidential financial documents against unauthorized enumeration.
```

### 12. `adr-fin-10.md`

Markdown

```
---
title: "ADR-FIN-10: Structured B2B E-Invoicing (EN 16931) and Canonical Accounting Exports"---

# ADR-FIN-10: Structured B2B E-Invoicing (EN 16931) and Canonical Accounting Exports

## Status
Ratified

## Context
- European and UK B2B e-invoicing mandates require structured semantic invoice payloads, while `Clients` require clean export paths from `App4` into external accounting software (`Xero`, `QuickBooks Online`, `Wave`, and `CSV`).

## Decision
1. **Structured B2B E-Invoice Archiving (`EN 16931`):**
   - For every issued invoice containing a Stripe-Tax-validated `customer_tax_id`, `App2` generates and archives an **EN 16931-compliant UBL 2.1 XML** file in private `R2` storage alongside the PDF (including mandatory reverse-charge annotations where applicable).
   - Automated Peppol Access Point network transmission is deferred to a modular post-MVP integration.
2. **Canonical Accounting Exports:**
   - `App2` provides one-click period export generators for **Xero** (carrying invoice `exchange_rate` and payment `actual_rate`), **QuickBooks Online** (carrying invoice `exchange_rate` and payment `actual_rate`), **Wave** (respecting Wave's native XE invoice conversion convention alongside payment `actual_rate`), and **Canonical CSV** (complete double-entry ledger extract).

## Authoritative Citations
- *EU Directive 2014/55/EU* & *CEN EN 16931* (European electronic invoicing semantic data model).
- *EU B2B E-Invoicing Mandates (2026)* & *UK HMRC Digital Strategy (Mandatory B2B structured e-invoicing effective 1 April 2029)*.

## Justification
- Ensures every B2B invoice generated in `App4` is immediately compliant with EU and upcoming UK structured e-invoicing standards without incurring third-party Peppol Access Point fees during MVP, while enabling seamless handoff of `App4` financial records to external accountants and bookkeeping platforms.
```
