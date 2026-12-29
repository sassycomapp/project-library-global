---
title: "adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation"
doc-id: "mb-bb2f8940"
updated: "2026-12-28"
type: feature
tags: ["payments"]
aliases: ["mb-bb2f8940"]
---

# Jurisdiction-Bound Official Exchange Rate Sources for Ledger Valuation

## Status
Ratified

## Context
- Tax authorities in the UK, Canada, EU, and US impose strict rules on acceptable exchange rate sources for converting foreign-currency invoices and tax amounts into `system_currency` on the tax point.
- Commercial aggregators (such as XE or Open Exchange Rates) are not accepted by default under UK HMRC and EU VAT law and incur recurring API licensing fees.

## Decision
1. **Mandatory Rate Source Assignment by `tax_country`:**
   - Each `App4` instance is permanently bound at onboarding to the official rate source of its `tax_country`, restricted strictly to currencies published by both Stripe and that source:
     - **`GB` (`GBP`):** `hmrc_monthly` — HMRC Monthly Exchange Rates via UK Trade Tariff API (`https://www.trade-tariff.service.gov.uk/api/v2/exchange_rates/files/monthly_xml_{YYYY}-{M}.xml`), timing `calendar_month_of_issue`.
     - **`CA` (`CAD`):** `boc_daily` — Bank of Canada Daily Exchange Rates via Valet API (`https://www.bankofcanada.ca/valet/observations/FX{CCY}CAD/json`), timing `issue_date_or_closest_preceding`.
     - **`EU` (`EUR` & non-Euro EU states):** `ecb_daily` — European Central Bank Daily Reference Rates (`https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`), timing `latest_before_issue` (published ~16:00 CET), except **Poland (`PL`)** which enforces `previous_working_day`.
     - **`US` (`USD`):** `ecb_daily` — European Central Bank Daily Reference Rates, timing `latest_before_issue`.
2. **Triangulation & Missing-Rate Safeguard:**
   - Non-base currency pairs triangulate through the source's base currency (`EUR` for ECB, `GBP` for HMRC, `CAD` for BOC) in exact `Python decimal` arithmetic.
   - If a required published rate is unavailable for the document date, document issuance blocks with an explicit retry message until publication completes.

## Authoritative Citations
- *UK HMRC VAT Notice 700, §7.6* (Tertiary legislation authorizing HMRC monthly period rates for VAT conversion) & *UK FRS 102, §30.8*.
- *Canada Income Tax Act (R.S.C., 1985, c. 1, 5th Supp.), s. 261(1)*, *CRA Income Tax Folio S5-F4-C1*, & *CRA GST/HST Memorandum 3-6* (Bank of Canada rates are an accepted source).
- *EU Council Directive 2006/112/EC, Art. 91(2)* (Mandating member-state acceptance of latest ECB reference rates) & *Polish VAT Act (Ustawa o VAT), Art. 31a* (Mandating the last working day preceding the tax point).
- *US IRS, Yearly Average Currency Exchange Rates guidance* (any posted exchange rate, used consistently).

## Justification
- Direct ingestion from official government and central-bank feeds guarantees statutory audit compliance across all supported jurisdictions at zero API cost, while reusing `ecb_daily` for `US` satisfies IRS consistency requirements without introducing a fourth external feed dependency.

## Links

- **Governs:** [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md) (exchange-rate service rules).
- **Uses:** [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (system currency and rates); [[[default:shared-features/shared-f-034/specification]]](C:/dev/project-library-global/shared-features/shared-f-034/specification.md) (how rates are fetched and picked); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (fetching official rates).
- **Topics:** payments.
