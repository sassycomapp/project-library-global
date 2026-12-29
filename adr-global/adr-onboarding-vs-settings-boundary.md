---
title: "adr-onboarding-vs-settings-boundary"
doc-id: "mb-43ac2971"
updated: "2026-12-28"
type: decision
tags: ["screens", "payments"]
aliases: ["mb-43ac2971"]
---

# Onboarding vs. Settings Boundary

## Status
Ratified

## Context
- `App2` separates one-time foundational jurisdictional setup (Onboarding) from ongoing commercial and operational configuration (Settings) inside every `App4` Client Instance of Mybizz-Subs, Mybizz-CS and Mybizz-Ecom.
- Clear boundaries prevent `Owners` from altering foundational tax or currency parameters after trade records exist while preserving day-to-day operational flexibility.

## Decision
1. **Onboarding Domain (One-Time Foundational Lock):**
   - Captures and permanently locks `tax_country`, `system_currency`, `rate_source`, and `rate_timing` upon `Owner` confirmation.
   - Enforces connection of a Stripe account with `default_currency == system_currency`, and activation of Stripe Tax across online and offline transactions.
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
- `adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md`
- `shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md`
- `shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md`

## Links

- **Governs:** [[[default:adr-global/adr-onboarding-finality]]](C:/dev/project-library-global/adr-global/adr-onboarding-finality.md) (which fields lock); [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (Stripe is required).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the onboarding steps); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the Settings screens); [[[default:shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization]]](C:/dev/project-library-global/shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md) (the locked currency); [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) (the locked rate source).
- **Topics:** screens; payments.
