---
title: "financial-management-system-and-implementation-plan"
doc-id: "mb-02e57f1e"
updated: "2026-12-09"

---

# Master Implementation Plan: Mybizz Financial Management System

## 1. Governance, Credo & Architectural Hierarchy

1. **Credo:** Simple, secure, robust, fit for purpose.

2. **Engineering Principles:**
   
   - Default strictly to established international accounting, tax, and payment-industry standards with authoritative statutory citations.
   
   - Never construct custom rules or custom tax/FX engines where authoritative standards or mandated platform providers exist.
   
   - Eliminate all ambiguous pronouns; reference explicit entities (`Mybizz-Live`, `Client`, `Customer`, `Visitor`, `App1`, `App2`, `App3`, `App4`, `App5`, `project-library-global`).

3. **Repository & Application Topology:**
   
   - **`project-library-global`:** Holds all cross-project specifications, ADRs, schema definitions, security rules, and financial governance common to all Mybizz-Live commercial projects (`Mybizz-CS`, `Mybizz-Shop`, `Mybizz-FDA`); exists solely to govern `App1` development.
   
   - **`App1`:** Development environment for an individual commercial project, holding only project-specific design, architecture, and standards extending `project-library-global`.
   
   - **`App2` (Master-Template):** Self-contained, packaged production dependency containing all server logic, UI forms, and schema contracts for a single commercial product; carries zero `Client` or `Customer` data.
   
   - **`App3`:** Cloning master used to provision isolated `App4` instances from `App2`.
   
   - **`App4` (Client Instance):** Single-tenant `Client` production application hosted on Anvil Server / Hetzner with its own isolated PostgreSQL database; inherits `App2` as a dependency with zero local code overrides (strictly non-multi-tenant).
   
   - **`App5`:** `Mybizz-Live` internal management application (governing `Mybizz-Live` subscriptions via Paddle.com; strictly outside `App4` accounting scope).
   
   - **`Mybizz-FDA`:** Front Desk Assistant CRM variant; excludes trade and financial ledger modules.

## 2. Operating Boundaries & Mandatory External Stack

1. **Supported Client Jurisdictions:** United Kingdom (`GB`), European Union (27 member states), United States (`US`), and Canada (`CA`).

2. **Supported Customer Jurisdictions:** Any country supported by Stripe.

3. **Mandatory Payment & Tax Stack (Zero Alternatives):**
   
   - **Stripe Payments & Stripe Checkout:** Sole online payment gateway across all `App4` instances; no other online gateway is permitted.
   
   - **Stripe Tax (mandatory) and Stripe Tax Complete (optional):** Stripe Tax handles tax calculation and threshold monitoring in every `App4` instance; filing is the `Client`'s responsibility, with Stripe Tax Complete available to the `Client`; `App2` maintains zero tax-rate or threshold tables.
   
   - **Offline Payments & Terms:** `App4` supports manual offline settlements (`bank_transfer`, `cheque`, `cash`) and commercial payment terms (e.g., Net 30 on invoice). Every sale is recorded in Stripe Tax exactly once: Stripe Checkout with automatic tax records an online sale and its Stripe refunds by itself; an invoice issued before payment is recorded by the application at issue (`POST /v1/tax/transactions/create_from_calculation`), and any Checkout session that pays it has automatic tax off; a credit note against an application-recorded sale is reversed with `POST /v1/tax/transactions/create_reversal`.
     
     - How do manual offline settlements enter the client's financial books in the client instance?
       - Authorized staff (`Owner` or `Manager`) open the issued invoice in the `App4` dashboard and click **Record Offline Payment**, entering the payment method (`bank_transfer`, `cheque` or `cash`), settlement date, reference, and actual `system_currency` amount received into the bank account. `payment_service` writes the `payments` row, calculates any realised FX gain/loss, and updates invoice status (`paid` or `partially_paid`). The sale was recorded in Stripe Tax when the invoice was issued.

4. **Client Onboarding Lock-In (Immutable Settings):**
   
   - `tax_country` (`ISO 3166-1 alpha-2`: `GB`, `CA`, `US`, or EU member state) — confirmed once at onboarding; immutable thereafter.
   
   - `system_currency` (`ISO 4217`: `GBP`, `CAD`, `USD`, or the EU member state's currency) — derived from `tax_country`; immutable thereafter.
   
   - `rate_source` and `rate_timing` — derived from `tax_country`; immutable thereafter.
   
   - **Connected Stripe Account:** `Client` connects its own Stripe account with `settlement_currency == system_currency`, activates Stripe Tax, and enters existing tax registrations in Stripe.
     
     - This is an onboarding process  
       - Confirmed. Connecting the Stripe account (`settlement_currency == system_currency`), activating Stripe Tax and entering existing tax registrations are enforced as mandatory onboarding steps before exiting onboarding.
- **EU Statutory Notification:** Onboarding notifies EU `Clients` where national tax authority registration of ECB reference-rate usage is required (*EU VAT Directive 2006/112/EC, Art. 91(2)*).
  
  - What is the client to do with this notification? If Stripe Tax handles tax management?
    - Under *EU VAT Directive 2006/112/EC, Art. 91(2)*, certain EU member states legally require the **taxable entity itself** (the `Client`, not its software vendor or tax processor) to notify its local tax authority before using European Central Bank (ECB) reference rates for VAT currency conversion on invoices. Stripe Tax calculates VAT, whereas electing ECB FX rates for invoicing is a statutory taxpayer election—so `App4` displays a one-time onboarding notice instructing EU `Clients` to submit that notification to their national tax office if required by their member state.

## 3. Currency Standards, Catalog Pricing & Checkout Mechanics

1. **Identification & Precision Standards:**
   
   - **Currency Codes:** `ISO 4217` three-letter codes (`CHAR(3)`).
   
   - **Country Codes:** `ISO 3166-1 alpha-2` two-letter codes (`CHAR(2)`).
   
   - **Monetary Storage:** Whole integers in the currency's `ISO 4217` minor unit (`BIGINT`); server-side arithmetic executed exclusively in exact fixed-point decimal (`Python decimal`), rounded half-up to the minor unit only upon persistence or gateway payload construction.
   
   - **Stripe Minor-Unit Scaling:** Mapped strictly per Stripe's currency table (including zero-decimal currencies such as `JPY`/`KRW` and Stripe's two-decimal scaling rule for `ISK` and `UGX`: multiply whole units by `100` outbound, divide by `100` inbound).

2. **Eligible Currency Universe:**
   
   - Restricted to the intersection of currencies supported by **Stripe** and published by the `Client`'s assigned `rate_source` (base regular list: `AUD`, `BRL`, `CAD`, `CHF`, `CNY`, `CZK`, `DKK`, `EUR`, `GBP`, `HKD`, `HUF`, `IDR`, `ILS`, `INR`, `ISK`, `JPY`, `KRW`, `MXN`, `MYR`, `NOK`, `NZD`, `PHP`, `PLN`, `RON`, `SEK`, `SGD`, `THB`, `TRY`, `USD`, `ZAR`).

3. **Storefront Pricing & Display Modes (`App4` Dashboard Setting):**
   
   - `Client` enters all base catalog prices once in `system_currency`, excluding tax (`system_price`).
   
   - `Client` selects one of three storefront currency modes:
     
     1. **System Currency Only:** All `Visitors`/`Customers` view and pay in `system_currency`.
     
     2. **Single Nominated Currency:** All `Visitors`/`Customers` view and pay in one `Client`-selected currency from the eligible universe.
     
     3. **Customer-Region Currency:** `Visitors`/`Customers` view and pay in their regional currency (resolved via geolocation or country selector, falling back to `system_currency` if ineligible).
   
   - **Dynamic Daily Conversion:** Non-system catalog prices are computed dynamically once every 24 hours from `system_price` using the `Client`'s statutory FX feed plus optional `Client`-configured commercial rounding/margin rules (`Option A`); no Stripe Adaptive Pricing or checkout-time gateway currency conversion is permitted.
   
   - **Statutory Tax-Inclusive vs. Tax-Exclusive Display:**
     
     - **UK & EU Consumers (`B2C`):** Catalog prices display **VAT-inclusive**, computed using a daily cached Stripe Tax nominal calculation per `(customer_country, tax_code)` (*UK Price Marking Order 2004*; *EU Directive 98/6/EC, Art. 2*).
     
     - **US, Canada, Rest of World & Validated Cross-Border `B2B`:** Catalog prices display **tax-exclusive**.

4. **Stripe Checkout Execution:**
   
   - `Customer` country is confirmed and locked prior to session creation (`shipping_address_collection.allowed_countries = [country]` for physical goods; billing address required for all sales); post-payment billing/shipping country mismatches flag the order for `Client` review prior to fulfilment.
   
   - `App2` passes exact localized `unit_amount`, `currency`, and Stripe `tax_code` to Stripe Checkout (`tax_behavior: 'inclusive'` for UK/EU consumers; `tax_behavior: 'exclusive'` for all other buyers) with `automatic_tax: { enabled: true }`.
     
     - Confirm this because app2 is the dependency, app4 is the client instance, likely app4 passes exact localized information, etc. Confirmed this
       - Confirmed: the executable server module lives inside `App2` (the Master-Template dependency), and runs at runtime inside the `App4` Client Instance using that `App4` instance's own Stripe credentials and catalog data to pass the exact localized `unit_amount`, `currency`, and `tax_code` to Stripe Checkout.
   
   - Stripe charges the `Customer` in the displayed localized currency and converts funds at capture into the `Client`'s `system_currency` settlement balance.

## 4. Statutory Exchange Rate Governance (Tax-Point Ledger Valuation)

1. **Authoritative Source Assignment by `tax_country`:**
   
   - **`GB` (`GBP`):** `hmrc_monthly` — HMRC Monthly Exchange Rates via UK Trade Tariff API (`[https://www.trade-tariff.service.gov.uk/api/v2/exchange_rates/files/monthly_xml](https://www.trade-tariff.service.gov.uk/api/v2/exchange_rates/files/monthly_xml)_{YYYY}-{M}.xml`), timing `calendar_month_of_issue` (*HMRC VAT Notice 700, §7.6*; *FRS 102 §30.8*).
   
   - **`CA` (`CAD`):** `boc_daily` — Bank of Canada Daily Exchange Rates via Valet API (`[https://www.bankofcanada.ca/valet/observations/FX](https://www.bankofcanada.ca/valet/observations/FX){CCY}CAD/json`), timing `issue_date_or_closest_preceding` (*Income Tax Act s. 261(1)*; *CRA Folio S5-F4-C1*; *CRA GST/HST Memo 3-6*: an accepted source).
   
   - **`EU` (`EUR` & non-Euro EU states):** `ecb_daily` — European Central Bank Daily Reference Rates (`[https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml)`), timing `latest_before_issue` (published ~16:00 CET), except **Poland (`PL`)** which enforces `previous_working_day` (*EU VAT Directive 2006/112/EC, Art. 91(2)*; *Polish VAT Act, Art. 31a*).
   
   - **`US` (`USD`):** `ecb_daily` — European Central Bank Daily Reference Rates, timing `latest_before_issue` (IRS exchange rate guidance: any posted rate used consistently).

2. **Rate Storage & Cross-Currency Triangulation:**
   
   - Fetched once per publication cycle into immutable `exchange_rates` rows (`source`, `rate_date`, `currency`, exact published `rate` string, `fetched_at`).
   
   - Direct pairs (`from == to`) return `1`. Non-base currency pairs triangulate through the source's base currency (`EUR` for ECB, `GBP` for HMRC, `CAD` for BOC) in exact `Python decimal` arithmetic.
   
   - If no published rate exists for the required `rate_date`, document issuance is blocked with an explicit retry notice until publication completes.

## 5. Core Schema Architecture (One-Way Dependency Isolation)

Check this against current authoritative-schema, Schema will require adjustment. Do a broad search, authoritative-schema occurs in many places

- Confirmed and already scheduled in `impact-analysis-and-re-alignment-plan-pdlf-system-and-mb-3-cs-app-1-post-step 22.md` §3 (`Step 17 — Authoritative Schema Delta`) and Phase 2 of the Master Implementation Plan.

- impact-analysis-and-re-alignment-plan-pdlf-system-and-mb-3-cs-app-1-post-step 22.md
  financial-management-system-and-implementation-plan.md
1. **Common-to-Trade Isolation Rule (`project-library-global` / `App2`):**
   
   - All core financial tables reside in the common ledger layer of `App2` and hold **zero** foreign keys pointing to vertical trade tables (`Mybizz-CS` `bookings`, `service_orders`, `customer_packages`; `Mybizz-Shop` `shop_orders`, `carts`, `gift_cards`).
   
   - Vertical trade tables hold upward link arrays (`invoice_ids`, `payment_ids`, `credit_note_ids`) referencing the common financial tables.
   
   - Vertical order tables are explicitly disambiguated (`service_orders` vs. `shop_orders`).

2. **Canonical Common Tables (`App4` PostgreSQL Schema):**
   
   - **`exchange_rates`:** Immutable published statutory rates (`source`, `rate_date`, `currency`, `rate` string, `fetched_at`).
   
   - **`invoice`:** `invoice_number`, `status` (`draft`, `sent`, `paid`, `partially_paid`, `overdue`), `currency`, `subtotal_amount`, `discount_amount`, `tax_amount`, `total_amount`, `exchange_rate` (string), `exchange_rate_source`, `system_amount`, `tax_amount_system`, `tax_calculation_id`, `tax_transaction_id`, `customer_tax_id`, `reverse_charge` (boolean), `supply_date`, `issued_at`, `due_date`, `pdf_r2_key`, `einvoice_xml_r2_key`.
   
   - **`invoice_items`:** `invoice_id`, `line_type` (`service`, `goods`, `delivery`, `package`), `description`, `quantity`, `unit_price`, `discount_amount`, `tax_code`, `tax_rate` (string), `tax_amount`, `line_total`.
   
   - **`credit_notes`:** `credit_note_number` (`CN-{YYYY}-{SEQ}`), `original_invoice_id`, `currency`, `subtotal_amount`, `tax_amount`, `total_amount`, `exchange_rate` (copied from original invoice), `system_amount`, `tax_amount_system`, `tax_reversal_id`, `reason`, `issued_at`, `pdf_r2_key`.
   
   - **`credit_note_items`:** `credit_note_id`, `original_invoice_item_id`, `line_type`, `description`, `quantity`, `unit_amount`, `tax_code`, `tax_rate`, `tax_amount`, `line_total`.
   
   - **`payments`:** `kind` (`payment`, `refund`, `chargeback`), `method` (`stripe`, `bank_transfer`, `cheque`, `cash`), `status` (`pending`, `succeeded`, `awaiting_conversion`, `failed`), `currency`, `amount`, `system_amount`, `actual_rate` (string), `fee`, `realised_fx_gain_loss`, `invoice_id`, `original_payment_id`, `gateway_reference`, `balance_transaction_id`, `payout_id`, `settled_at`.
   
   - **`webhook_log`:** `event_id` (unique idempotency key), `event_type`, `payload_r2_key`, `signature_verified` (boolean), `processed_at`, `status`.
   
   - **`financial_audit_log`:** Append-only immutable trail recording actor, role, timestamp, entity, action, and before/after state.

## 6. Accounting Rules, Lifecycle & Realised FX Gain/Loss

1. **Dual-Basis Measurement (*IAS 21* / *ASC 830* / *FRS 102 §30*):**
   
   - **Documents (Accrual / Tax-Point Valuation):** Quotes, orders, bookings, packages, unpaid supplier bills, and customer invoices are converted to `system_currency` at the statutory `document_rate` on their issue/receipt date. Quotes, orders, bookings, and packages are indicative only and generate zero FX gain/loss.
   
   - **Cash Movements (Actual Settlement Valuation):** Payments, refunds, and chargebacks are recorded strictly at the actual `system_currency` amount credited to or debited from the `Client`'s Stripe Balance Transaction or bank statement.

2. **Single Tax-Point Invoice Trigger (*UK VATA 1994, s. 6(4)*; *EU VAT Directive Art. 65*):**
   
   - Every successful advance payment (full payment, deposit, package purchase, or paid shop order) immediately issues a **Paid Invoice** dated at payment receipt, locking `exchange_rate`, `system_amount`, and `tax_amount_system`.
   
   - Service completion generates a **Balance Invoice** if and only if `contract_total − settled_payments > 0`.

3. **Strict Post-Issue Immutability & Credit Notes (*EU VAT Directive Art. 90 & 219*; *HMRC Notice 700, §18.2*):**
   
   - Only `draft` invoices may be cancelled or edited; issued invoices are permanently immutable and cannot be voided.
   
   - Every full or partial refund, merchandise return, post-issue adjustment, or lost chargeback issues a formal **Credit Note** (`CN-{YYYY}-{SEQ}`) referencing the original invoice, retaining the original invoice's currency, tax rates, and `exchange_rate`, and reversing the tax the same way the sale was recorded.

4. **Per-Service Cancellation Policy:**
   
   - Each `service` defines `free_cancel_hours`, `refund_percentage`, and `no_show_forfeit_deposit` (default: deposit retained on no-show); cancellations execute atomically through `refund_service` and Credit Note issuance.

5. **Realised Exchange Gain / Loss Formula (Proportional Allocation):**
   
   - Computed when a cash movement reaches final settlement (`status != 'awaiting_conversion'`); equals `0` where `currency == system_currency`:
     
     - **Payment:** Realised FX Gain/Loss = Settled system_amount − (Invoice system_amount × (Payment amount ÷ Invoice total_amount))
     
     - **Refund / Chargeback:** Realised FX Gain/Loss = (Original Payment system_amount × (Refund amount ÷ Original Payment amount)) − Refund system_amount

6. **Expenses:**
   
   - Immediate card/bank payments record actual statement `system_amount` with zero FX gain/loss; unpaid foreign bills lock `document_rate` on receipt date and recognize realised FX gain/loss upon settlement.

## 7. Stripe Webhooks, Security, E-Invoicing & Canonical Exports

1. **Webhook Ingestion & Idempotency:**
   
   - Every incoming Stripe webhook is cryptographically verified via Stripe signature header before persistence; invalid signatures are rejected and logged without writing ledger records.
   
   - Deduplicated by Stripe `event.id` in `webhook_log`.
   
   - **Handled Events:**
     
     - `checkout.session.completed` & `checkout.session.async_payment_succeeded`: Finalize order/booking, and trigger Paid Invoice issuance (Stripe Checkout records the tax).
     
     - `payment_intent.succeeded`: Expand `latest_charge.balance_transaction`; populate `system_amount`, `fee`, `actual_rate`, and `balance_transaction_id` (if `BalanceTransaction.currency != system_currency`, set `status = 'awaiting_conversion'` until manual conversion entry).
     
     - `charge.refunded`: Record `refund` row from refund `BalanceTransaction`, and issue the Credit Note; call `create_reversal` only for an application-recorded sale.
     
     - `charge.dispute.created`: Record `chargeback` row and dispute fee from dispute `BalanceTransaction`.
     
     - `charge.dispute.closed`: If `won`, record reinstated funds from `BalanceTransaction`; if `lost`, finalize chargeback, issue Credit Note, and reverse tax in Stripe Tax.
     
     - `payout.paid` / `payout.failed`: Stamp `payout_id` onto settled `payments` rows for bank reconciliation.

2. **Access Control & Storage Security:**
   
   - Issued invoice PDFs and structured e-invoices are stored in private Cloudflare `R2` object storage (never as public blobs); retrieval server functions enforce strict RBAC (`Owner`, `Manager`, or the authenticated `Customer` owning the record) to prevent IDOR.
   
   - Currency and tax onboarding settings are restricted to `Owner` with fresh multi-factor authentication.

3. **Structured B2B E-Invoicing (*EU Directive 2014/55/EU*; *EN 16931*):**
   
   - For every issued invoice containing a Stripe-Tax-validated `customer_tax_id`, `App2` generates and archives an **EN 16931-compliant UBL 2.1 XML** file in `R2` alongside the PDF (including mandatory reverse-charge wording where applicable); automated Peppol Access Point transmission is deferred to a modular post-MVP integration.

4. **Canonical Reporting & Accounting Exports:**
   
   - **In-App Reports (`system_currency`):** Monthly Profit & Loss (with dedicated `Realised Exchange Gains and Losses` line item), Aged Receivables / Outstanding Invoices, Tax Collected vs. Tax Paid summary, and Customer Statements.
   
   - **One-Click Period Exports:** Canonical export generators for **Xero** (carrying invoice `exchange_rate` and payment `actual_rate`), **QuickBooks Online** (carrying invoice `exchange_rate` and payment `actual_rate`), **Wave** (exporting foreign invoices per Wave's XE-rate import convention alongside payment `actual_rate`), and **Canonical CSV** (full double-entry ledger extract).

## 8. Sequenced Master Implementation Plan

### Phase 1: Global Governance & Specification Lock (`project-library-global`)

- **1.1:** Ratify the existing canonical `specifications-global/spec-accounting-implementation.md` as the single accounting implementation specification inside `project-library-global`, retiring all conflicting legacy FX/VAT drafts.

- **1.2:** Update global ADRs (`adr-system-currency-selection-and-immutability.md`, `adr-pdf-invoice-generation.md`, `adr-webhook-architecture.md`, `adr-common-feature-reads-trade-data.md`) and global specifications (`spec-integration.md`, `spec-api-specification.md`, `spec-anvil-platform-standards.md` §6, `sec-insecure-direct-object-reference.md`) to enforce the unified Stripe-only, Stripe-Tax-Complete, and one-way dependency rules.

### Phase 2: Master-Template Schema & Isolation (`App1` -> `App2` / `App3`)

- **2.1:** Define the canonical common tables (`exchange_rates`, `invoice`, `invoice_items`, `credit_notes`, `credit_note_items`, `payments`, `webhook_log`, `financial_audit_log`) defined in `App1` and held in `App2` (`Mybizz-CS` and `Mybizz-Shop`) with zero downward foreign keys into vertical tables.

- **2.2:** Refactor vertical schemas (`bookings`, `service_orders`, `customer_packages` in `Mybizz-CS`; `shop_orders`, `carts`, `gift_cards` in `Mybizz-Shop`) to point upward via `invoice_ids`, `payment_ids`, and `credit_note_ids`, and add per-service cancellation policy columns to `services`.

- **2.3:** Generate and verify the single consolidated PostgreSQL schema migration for `App3` / `App4` provisioning.

### Phase 3: Core Financial Services (`App1` -> `App2`)

- **3.1:** Build `fx_service` implementing scheduled ingestion for `hmrc_monthly`, `boc_daily`, and `ecb_daily` (including `PL` `previous_working_day` rule and cross-rate triangulation), plus the 24-hour dynamic storefront price recalculation job.

- **3.2:** Build `tax_service` wrapping Stripe Tax (`calculations`, `create_from_calculation`, `create_reversal`, and daily nominal display-rate caching for UK/EU VAT-inclusive rendering).

- **3.3:** Build `invoice_service`, `credit_note_service`, `document_renderer` (PDF + `EN 16931` UBL 2.1 XML to `R2`), and `refund_service` enforcing single tax-point triggering and post-issue immutability.

- **3.4:** Build `payment_service` and `webhook_handlers` with Stripe signature verification, `event_id` idempotency, `BalanceTransaction` expansion, offline settlement entry, and proportional realised FX gain/loss computation.

### Phase 4: UI Forms, Onboarding & Canonical Exports (`App1` -> `App2`)

- **4.1:** Implement onboarding wizard steps (immutable `tax_country`/`system_currency` lock, Stripe account connection check, Stripe Tax verification, EU ECB notification prompt).

- **4.2:** Implement Client Dashboard controls (storefront currency display mode selector, commercial rounding/margin settings, offline payment and `awaiting_conversion` settlement forms, service cancellation dialogs, and RBAC-protected invoice/credit-note viewers).

- **4.3:** Implement canonical period export generators (`Xero`, `QuickBooks`, `Wave`, `CSV`) and in-app financial reports.

### Phase 5: Verification, Audit & Release (`App1` -> `App2` -> `App3` -> `App4`)

- **5.1:** Execute automated acceptance test suite covering all rate-source date boundaries (`GB`, `CA`, `EU`, `PL`, `US`), 8-significant-figure cross-rate checks, `ISK`/zero-decimal Stripe scaling, UK/EU VAT-inclusive checkout parity, `BalanceTransaction` settlement parity, partial refunds/credit notes, chargebacks, and invalid webhook rejection.

- **5.2:** Perform independent security and schema-isolation audit across `project-library-global` and `App1` (`RBAC`/`IDOR` checks, zero downward common-to-trade links, zero residual non-Stripe gateway or custom tax-table references).

- **5.3:** Package verified `App2` release, update `App3` cloning master, and deploy schema/template updates to `App4` instances on Hetzner.
