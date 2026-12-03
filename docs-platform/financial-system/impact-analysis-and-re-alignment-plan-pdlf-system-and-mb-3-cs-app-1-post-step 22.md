---
title: "impact-analysis-and-re-alignment-plan-pdlf-system-and-mb-3-cs-app-1-post-step 22"
doc-id: "mb-2f4f2ae4"
updated: "2026-12-03"
---
# Impact Analysis & Re-Alignment Plan: PDLF System & `MB-3-CS-app-1` (Post-Step 22)

## 1. Executive Impact Assessment

1. **Current State of `MB-3-CS-app-1`:**
   
   - Completed through **Step 22 (Screen Requirements)**, having passed the **Step 16 gate (`concept-locked`)** and recorded ledger entries, BFT checkpoints, 52 tickets (`pdlf-tickets/app1/`), 28 flow diagrams (`pdlf-outputs/c19/`), and 143 UI requirement files (`ui/`).
   
   - title: "2026-11-25-pdlf-step22-screen-requirements" doc-id: "mb-dd03d0ae"
     
     title: "2026-11-17-mb-3-cs-step19-tickets" doc-id: "mb-9250a7d3"
     
     
   
   - Step 23 (Phase C, Design Review) is next, with Step 26 (`screens-approved` gate) downstream.
   
   - title: "2026-11-25-pdlf-step22-screen-requirements" doc-id: "mb-dd03d0ae"
     
     

2. **Root Conflict in Existing PDLF Artifacts:**
   
   - All Steps 1–22 outputs for `MB-3-CS-app-1` were derived from the superseded financial/payment rules (`PayPal` support, manual `local_currencies` rates, `{item}_local_prices` tables, `invoice.pdf_url` `BlobMedia` storage, booking-completion invoice triggering, and multi-gateway mutability).
     title: "2026-11-25-pdlf-step22-screen-requirements" doc-id: "mb-dd03d0ae"
     title: "2026-11-17-mb-3-cs-step19-tickets" doc-id: "mb-9250a7d3"
     title: "mb-3-cs-c19-app1-receipt", document: Step 19 Receipt — mb-3-cs c19 app1, state: Generated from ledger steps row id 12; snapshot 2026-11-17, doc-id: "mb-66f83501", updated: "2026-11-17"
     
     
   
   - Proceeding directly to Step 23 without a controlled delta-realignment across `project-template`, `project-library-global`, and `MB-3-CS-app-1` (`Steps 1–22`, `pdlf-outputs`, `pdlf-tickets`) will fail conformance checks (`DC-05`, `DC-10`, `DC-16`, `PR-01`) and embed superseded architecture into code generation.
     title: "2026-11-17-mb-3-cs-step19-tickets" doc-id: "mb-9250a7d3"
     mb-3-cs-c22-app1-checks.xml
     
     

## 2. Impact on `C:\dev\project-template` & `project-library-global` (Master Implementation Plan Phase 1)

1. **`C:\dev\project-template` (Template Baseline for All Future Commercial Projects):**
   
   - **Global ADRs (`adr-global/`):** Remove the 5 superseded ADRs (`adr-system-currency-selection-and-immutability.md`, `adr-pdf-invoice-generation.md`, `adr-payment-gateway-mutability.md`, `adr-payment-gateway-configuration-is-a-settings-function-and-is-rbac-governed.md`, `adr-webhook-architecture.md`), commit the updated `adr-onboarding-finality.md` and `adr-onboarding-vs-settings-boundary.md`, and commit the ten Financial ADRs listed below:
     
     - **"Financial-ADR's":**

1. adr-single-tenant-database-isolation-and-repository-hierarchy.md

2. adr-strict-one-way-schema-dependency.md

3. adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation.md

4. adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md

5. adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md

6. adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md

7. adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md

8. adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md

9. adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md

10. adr-structured-b2b-e-invoicing-and-canonical-accounting-exports.md
- **Global Specifications (`specifications-global/`):**
  
  - Replace legacy financial/integration sections in `spec-integration.md`, `spec-api-specification.md`, `spec-anvil-platform-standards.md` (§6), `spec-regulatory-compliance-baseline.md`, and `spec-onboarding-implementation-plan.md` with references to `financial-management-system-and-implementation-plan.md` and the "Financial-ADR's".
  
  - Retain the existing `spec-accounting-implementation.md` as the canonical accounting implementation specification and align it with `financial-management-system-and-implementation-plan.md` and the "Financial-ADR's"; no re-authoring is required.
  
  - Update `sec-insecure-direct-object-reference.md` and `sec-requirements-data-table-creation.md` to cover private `R2` retrieval (`pdf_r2_key`, `einvoice_xml_r2_key`) and immutable financial audit tables (`credit_notes`, `credit_note_items`, `exchange_rates`, `financial_audit_log`).

- **Global Conformance & Test Catalog (`test-suite/`):**
  
  - Update `ts-conformance-checks.md` and `ts-catalogue.md` to retire PayPal/manual-FX rules (`SR-17a`, `SR-31` legacy wording, test `4.20`, `4.21`) and register conformance rules for `the "Financial-ADR's".`.

- **Template Scaffold / Seed Files (`project-template` starter structure):**
  
  - Ensure default `access-matrix.yaml`, starter `config` keys, and template folder placeholders exclude PayPal components (`PayPalButtonComponent`) and include the common ledger schema contract.

## 3. Step-by-Step Impact Across PDLF Steps 1–22 (`MB-3-CS-app-1`)

### Phase A & Gate 16 (Steps 1–16 — Locked Concept & Vocabulary)

- **Impact:** Gate 16 (`concept-locked`) was passed under superseded requirements. Re-running Steps 1–16 from scratch is unnecessary, **provided a formal Gate-16 Delta Addendum (`b16-financial-realignment.md`) is recorded** and propagated into the downstream artifacts:
  title: "2026-11-25-pdlf-step22-screen-requirements" doc-id: "mb-dd03d0ae"
  mb-3-cs-c22-app1-checks.xml  
  
  
  
  - **BRD / PRD / SRS (`b04`–`b08`):** Supersede `FR-15`, `FR-16`, `SR-17a`, `SR-20`, `SR-27`, `SR-30`, and `SR-31` with `The "Financial-ADR's" 03` through `10` (Stripe-only, Stripe Tax & Stripe Tax Complete, statutory FX feeds, single tax-point invoice trigger, immutable invoices + Credit Notes `CN-{YYYY}-{SEQ}`, `EN 16931` XML, and `Xero`/`QuickBooks`/`Wave`/`CSV` exports).
  
  - **Design Doc & Glossary (`b12`–`b16`):** Remove PayPal, Paystack, `local_currencies`, and `service_local_prices`; add `credit_notes`, `credit_note_items`, `exchange_rates`, `financial_audit_log`, `service_orders` disambiguation, and `Stripe Tax Complete` terminology to the Step 16 glossary.
    title: "mb-3-cs-c19-app1-receipt"
    
    document: Step 19 Receipt — mb-3-cs c19 app1
    
    state: Generated from ledger steps row id 12; snapshot 2026-11-17
    
    doc-id: "mb-66f83501"
    
    

### Step 17 (Authoritative Schema) — **High Impact (Schema Delta Required)**

- **Tables to Remove:** `local_currencies`, `service_local_prices` (and any `{item}_local_prices`).

- **Tables to Add (Common Ledger Layer — Zero Downward FKs per `adr-strict-one-way-schema-dependency.md`):**
  
  - `exchange_rates` (`source`, `rate_date`, `currency`, `rate`, `fetched_at`).
  
  - `credit_notes` (`credit_note_number`, `original_invoice_id`, `currency`, `subtotal_amount`, `tax_amount`, `total_amount`, `exchange_rate`, `system_amount`, `tax_amount_system`, `tax_reversal_id`, `reason`, `issued_at`, `pdf_r2_key`).
  
  - `credit_note_items` (`credit_note_id`, `original_invoice_item_id`, `line_type`, `description`, `quantity`, `unit_amount`, `tax_code`, `tax_rate`, `tax_amount`, `line_total`).
  
  - `financial_audit_log` (append-only actor, role, timestamp, entity, action, before/after state).

- **Tables to Modify:**
  
  - `business_profile`: Add immutable `tax_country`, `rate_source`, `rate_timing`, `stripe_tax_complete_active`, and mutable storefront currency mode + rounding/margin settings.
  
  - `invoice` & `invoice_items`: Replace `pdf_url` `BlobMedia` with `pdf_r2_key` and `einvoice_xml_r2_key`; add `exchange_rate`, `exchange_rate_source`, `tax_amount_system`, `tax_calculation_id`, `tax_transaction_id`, `customer_tax_id`, `reverse_charge`, `supply_date`; add `line_type`, `tax_code`, `discount_amount` on `invoice_items`.
  
  - `payments`: Add `kind` (`payment`, `refund`, `chargeback`), `actual_rate`, `realised_fx_gain_loss`, `original_payment_id`, `balance_transaction_id`, `payout_id`, and `awaiting_conversion` status; remove PayPal fields.
  
  - `services`: Add per-service cancellation policy columns (`free_cancel_hours`, `refund_percentage`, `no_show_forfeit_deposit`).
  
  - `bookings`, `orders` (disambiguated as `service_orders`), `customer_packages`: Enforce upward link arrays (`invoice_ids`, `payment_ids`, `credit_note_ids`) with zero downward links from common financial tables.

### Step 18 (Test Specification) — **High Impact**

- Retire PayPal sandbox tests (`§4.20`, `§4.21`) and booking-completion-only invoice tests.

- Add mandatory test cases covering: onboarding immutability (`tax_country`, `system_currency`, `rate_source`, `rate_timing`), `hmrc_monthly` / `boc_daily` / `ecb_daily` (`PL` `previous_working_day`) rate boundaries, 8-sig-fig triangulation, `ISK` ×100/÷100 scaling, UK/EU VAT-inclusive storefront parity, single tax-point Paid Invoice vs. Balance Invoice, Credit Note (`CN-{YYYY}-{SEQ}`) + Stripe Tax reversal, proportional realised FX gain/loss, `EN 16931` XML generation, and `Xero`/`QuickBooks`/`Wave`/`CSV` exports.

## 4. Impact on `pdlf-tickets` (`C:\dev\dev-mb-3-cs\mb-3-cs-project-library\pdlf-tickets\app1\`)

1. **Tickets Requiring Direct Modification:**
   
   - **Shared Component Tickets (Order 1):** Remove `PayPalButtonComponent` (if present) and verify storefront currency selector / tax-inclusive badge components.
     
     title: "2026-11-17-mb-3-cs-step19-tickets"
     
     doc-id: "mb-9250a7d3"
   
   - **F-03 Onboarding Ticket:** Enforce hard onboarding lock on `tax_country`, `system_currency`, `rate_source`, `rate_timing`, Stripe account (`settlement_currency == system_currency`), Stripe Tax, Stripe Tax Complete, and EU ECB notification prompt.
   
   - **F-05 Settings Ticket:** Replace `LocalCurrencies` tab/controls with Storefront Currency Display Mode (`system_currency` only, single nominated currency, or `Customer`-region currency) and commercial rounding/margin controls; restrict Stripe credential rotation to `Owner` + MFA.
   
   - **F-10 / F-11 Service Catalogue & Bookings Tickets:** Add per-service cancellation policy fields (`free_cancel_hours`, `refund_percentage`, `no_show_forfeit_deposit`) and update booking payment/cancellation flows to trigger Paid Invoice on advance payment and Credit Note on refund.
   
   - **F-15 Invoicing & Payments Ticket:** Remove PayPal integration; implement `fx_service`, `tax_service` (Stripe Tax + Stripe Tax Complete), `invoice_service` (immutable invoices), `credit_note_service` (`CN-{YYYY}-{SEQ}`), `document_renderer` (PDF + `EN 16931` UBL 2.1 XML to `R2`), `payment_service` (`BalanceTransaction` expansion + proportional realised FX gain/loss), and updated Stripe webhook handlers.
   
   - **F-16 System & Local Currencies Ticket (Ticket 22):** Refactor from manual market-by-market price tables to statutory FX ingestion (`hmrc_monthly`, `boc_daily`, `ecb_daily`) + 24-hour dynamic storefront recalculation.
     title: "2026-11-17-mb-3-cs-step19-tickets"
     
     doc-id: "mb-9250a7d3"
     
     
     
   
   - **F-28 Accounts & F-29 Data/R2 Tickets:** Update P&L reporting with `Realised Exchange Gains and Losses`, add `Xero`/`QuickBooks`/`Wave`/`CSV` period exporters, and register `R2` paths for `einvoice_xml_r2_key` and credit note PDFs.

## 5. Impact on `pdlf-outputs` (`C:\dev\dev-mb-3-cs\mb-3-cs-project-library\pdlf-outputs\`)

1. **`pdlf-outputs/c19/` (Tickets List & 28 Archify Flow Diagrams):**
   
   - Regenerate `mb-3-cs-c19-app1-ticket-list.md` to reflect updated ticket descriptions, forms, server functions, and schema table lists.
     title: "mb-3-cs-c19-app1-receipt"
     
     document: Step 19 Receipt — mb-3-cs c19 app1
     
     state: Generated from ledger steps row id 12; snapshot 2026-11-17
     
     doc-id: "mb-66f83501"
     
     
   
   - Update and re-render affected Archify Scope Cards and HTML flow diagrams (`mb-3-cs-c19-app1-flow-*.html`) covering Onboarding, Settings, Booking Payment/Cancellation, Invoicing/Credit Notes, Stripe Checkout/Webhooks, and Accounts Export, then re-run `DC-10` and Sentinel checks (`mb-3-cs-c19-app1-checks.xml`).
     title: "2026-11-17-mb-3-cs-step19-tickets"
     
     doc-id: "mb-9250a7d3"
     
     
     
     
     title: "mb-3-cs-c19-app1-receipt"
     
     document: Step 19 Receipt — mb-3-cs c19 app1
     
     state: Generated from ledger steps row id 12; snapshot 2026-11-17
     
     doc-id: "mb-66f83501"
     
     

2. **`pdlf-outputs/c22/` & `ui/` (143 Screen Requirements & `access-matrix.yaml`):**
   
   - Remove/retire screen requirements tied to PayPal configuration or manual `local_currencies` CRUD forms; add screen requirements for **Credit Note Viewer/List**, **Storefront Currency Display Settings**, and **Offline / Awaiting-Conversion Settlement Entry**.
   
   - Update affected screen requirement files (`ui/`) across Onboarding, Settings, Services, Bookings, Invoices, Payments, and Accounts so their 9 sections reference the updated schema columns, server functions, and `R2` retrieval calls.
     title: "2026-11-25-pdlf-step22-screen-requirements"
     
     doc-id: "mb-dd03d0ae"
     
     mb-3-cs-c22-app1-checks.xml
        
   
   - Synchronize `access-matrix.yaml` bidirectionally with the updated requirement index and re-run `ts_report.py` (`PR-01`, `DC-16`, `DC-05`) to produce a refreshed `mb-3-cs-c22-app1-receipt.md` prior to starting **Step 23**.
     title: "2026-11-25-pdlf-step22-screen-requirements"
     
     doc-id: "mb-dd03d0ae"
     
     mb-3-cs-c22-app1-checks.xml
     

## 6. Recommended Execution Order Before Starting Step 23

1. **Sync `project-template` & `project-library-global`:** Commit the updated ADRs (`adr-onboarding-finality.md`, `adr-onboarding-vs-settings-boundary.md`, `The "Financial-ADR's" and update global specs and `ts-conformance-checks.md`.

2. **Record `MB-3-CS-app-1` Realignment Delta (`b16`–`b18`):** Apply the schema (`Step 17`) and test specification (`Step 18`) updates in `mb-3-cs-project-library` and record a ledger delta note.

3. **Refresh `c19` (`pdlf-tickets` & flows) and `c22` (`ui/` & `access-matrix.yaml`):** Re-run `DC-10`, `DC-16`, and `DC-05` validation checks.
   
   
   title: "mb-3-cs-c19-app1-receipt"
   
   document: Step 19 Receipt — mb-3-cs c19 app1
   
   state: Generated from ledger steps row id 12; snapshot 2026-11-17
   
   doc-id: "mb-66f83501"
   
   
   mb-3-cs-c22-app1-checks.xml
   
   

4. **Resume PDLF at Step 23:** Enter Step 23 (Design Review) with full coherence across `project-template`, `project-library-global`, `pdlf-tickets`, and `pdlf-outputs`.
   
   
   title: "2026-11-25-pdlf-step22-screen-requirements"
   
   doc-id: "mb-dd03d0ae"
   
   
   
   
