---
title: "adr-onboarding-finality"
doc-id: "mb-e9266696"
updated: "2026-12-28"
type: decision
tags: ["personal data and law", "payments", "screens"]
aliases: ["mb-e9266696"]
---

# Onboarding Finality

## Status
Ratified

## Context
- `App4` Client Instances rely on immutable legal, tax, and currency baselines established during `Owner` onboarding to preserve historical accounting integrity, statutory compliance, and single-tenant isolation.
- Ambiguity regarding which onboarding inputs remain mutable in Settings versus which inputs lock permanently upon confirmation creates regulatory and ledger corruption risks.

## Decision
1. **Onboarding Exit Gate:**
   - A `Client` exits onboarding when the `Owner` has completed every step that shared-f-003 marks required for the application. In Mybizz-Subs, Mybizz-CS and Mybizz-Ecom these include `tax_country`, `system_currency`, `rate_source`, `rate_timing`, a connected Stripe account with `default_currency == system_currency` and active Stripe Tax. Mybizz-FDA takes no payments and has none of these.
2. **Permanently Immutable Onboarding Fields:**
   - Upon `Owner` confirmation during onboarding, the following fields lock permanently and cannot be altered in Settings or by `Mybizz-Live` support:
     - `tax_country` (`ISO 3166-1 alpha-2`: `GB`, `CA`, `US`, or an EU member state).
     - `system_currency` (`ISO 4217`: derived from `tax_country`).
     - `rate_source` (`hmrc_monthly`, `boc_daily`, or `ecb_daily`, derived from `tax_country`).
     - `rate_timing` (`calendar_month_of_issue`, `issue_date_or_closest_preceding`, `latest_before_issue`, or `previous_working_day`, derived from `tax_country`).
   - Online payment gateway provider (`Stripe`) and tax engine (`Stripe Tax`) are mandatory and non-substitutable across all `App4` instances of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom.
3. **Mutable Settings Fields:**
   - All non-locked operational configuration remains editable in `App4` Settings after onboarding by authorized roles (`Owner` with fresh MFA for payment/tax credentials):
     - Connected Stripe account API credentials / webhook secrets (restricted to accounts whose `default_currency` equals `system_currency`).
     - Storefront currency display mode (`system_currency` only, single nominated currency, or `Customer`-region currency) and commercial rounding/margin parameters.
     - Business profile details, branding, catalog pricing (`system_price`), and per-service cancellation policies.
4. **Owner Data Rights & Retention Boundary:**
   - The `Owner` may export all `App4` business and financial records at any time in canonical formats (`Xero`, `QuickBooks Online`, `Wave`, `CSV`, and private `R2` invoice PDFs / `EN 16931` XMLs) in accordance with *UK GDPR / EU GDPR (EU) 2016/679, Art. 20*.
   - The `Owner` may not alter or delete immutable issued invoices, credit notes, or audit log records required for statutory tax retention (*UK VATA 1994, Sch. 11, para. 6*; *EU VAT Directive 2006/112/EC, Art. 242–244*).
5. **Management Scope Isolation (`Mgmt`):**
   - `Mgmt` (`Mybizz-Live` management application) governs `Mybizz-Live` subscription administration via Paddle.com and maintains separate data tables independent of `App4` PostgreSQL databases.

## Authoritative Citations
- *IAS 21, paras. 8–12 & 35–37* (Functional currency determination and restriction on arbitrary functional currency changes).
- *UK GDPR / EU GDPR (EU) 2016/679, Art. 20* (Right to data portability).
- *UK Value Added Tax Act 1994, Schedule 11, para. 6* & *EU Council Directive 2006/112/EC, Art. 242–244* (Statutory accounting record retention).

## Related Documents
- `adr-onboarding-vs-settings-boundary.md`
- `adr-single-tenant-database-isolation-and-repository-hierarchy.md`
- `adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md`
- `shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md`
- `shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md`

## Links

- **Governs:** [[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md) (what Settings can change); [[[default:adr-global/adr-single-tenant-database-isolation-and-repository-hierarchy]]](C:/dev/project-library-global/adr-global/adr-single-tenant-database-isolation-and-repository-hierarchy.md) (one database per client); [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (Stripe is required).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the onboarding steps); [[[default:shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization]]](C:/dev/project-library-global/shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md) (the locked currency); [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) (the locked rate source).
- **Topics:** personal data and law; payments; screens.
