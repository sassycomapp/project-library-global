---
title: "adr-structured-b2b-e-invoicing-and-canonical-accounting-exports"
doc-id: "mb-2c2057bf"
updated: "2026-12-28"
type: decision
tags: ["payments", "reports"]
aliases: ["mb-2c2057bf"]
---

# Structured B2B E-Invoicing (EN 16931) and Canonical Accounting Exports

## Status
Ratified

## Context
- European and UK B2B e-invoicing mandates require structured semantic invoice payloads, while `Clients` require clean export paths from `App4` into external accounting software (`Xero`, `QuickBooks Online`, `Wave`, and `CSV`).

## Decision
1. **Structured B2B E-Invoice Archiving (`EN 16931`):**
   - For every issued invoice containing a Stripe-Tax-validated `customer_tax_id`, `App2` generates and archives an **EN 16931-compliant UBL 2.1 XML** file in private `R2` storage alongside the PDF (including mandatory reverse-charge annotations where applicable).
   - Automated Peppol Access Point network transmission is deferred to a modular post-MVP integration.
2. **Canonical Accounting Exports:**
   - `App2` provides one-click period export generators for **Xero**, **QuickBooks Online** and **Wave** (the columns each importer takes, f-035 specification 1.4), and **Canonical CSV** (complete double-entry ledger extract, carrying invoice `exchange_rate` and payment `actual_rate`).

## Authoritative Citations
- *EU Directive 2014/55/EU* & *CEN EN 16931* (European electronic invoicing semantic data model).
- *EU B2B E-Invoicing Mandates (2026)* & *UK HMRC Digital Strategy (Mandatory B2B structured e-invoicing effective 1 April 2029)*.

## Justification
- Ensures every B2B invoice generated in `App4` is immediately compliant with EU and upcoming UK structured e-invoicing standards without incurring third-party Peppol Access Point fees during MVP, while enabling seamless handoff of `App4` financial records to external accountants and bookkeeping platforms.

## Links

- **Governs:** [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md) (accounting layer rules); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (legal duties).
- **Uses:** [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (invoices and e-invoice files); [[[default:shared-features/shared-f-035/specification]]](C:/dev/project-library-global/shared-features/shared-f-035/specification.md) (export formats); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (private storage).
- **Topics:** payments; reports.
