---
title: "adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss"
doc-id: "mb-ed3f11a3"
updated: "2026-12-28"
type: feature
tags: ["payments", "reports"]
aliases: ["mb-ed3f11a3"]
---

# Dual-Basis Foreign Currency Measurement and Proportional Realised FX Gain/Loss

## Status
Ratified

## Context
- Foreign-currency invoices issued on Day 1 and settled on Day 30 (or settled immediately through Stripe currency conversion) exhibit exchange-rate differences between the tax-point valuation and the actual cash settled into the `Client`'s bank or Stripe balance.

## Decision
1. **Dual-Basis Measurement:**
   - **Accrual & Tax-Point Documents:** `invoice`, `quotes`, `sales_orders`, `bookings` and `customer_packages` convert to `system_currency` at the statutory `document_rate` on their issue/receipt date (`quotes`, `orders`, `bookings`, and `customer_packages` are indicative only and produce zero FX gain/loss).
   - **Cash Movements:** `payment`, `refund`, and `chargeback` records persist strictly at the actual `system_currency` amount credited to or debited from the `Client`'s Stripe `BalanceTransaction` or bank statement (`status = 'awaiting_conversion'` if Stripe settles into a non-system currency balance until manual conversion entry).
2. **Proportional Realised FX Gain/Loss Formula:**
   - Computed upon final settlement (`status != 'awaiting_conversion'`); equals `0` when `currency == system_currency`:
     - **Payment:** $\text{Realised FX Gain/Loss} = \text{Settled } \texttt{system\_amount} - \left(\text{Invoice } \texttt{system\_amount} \times \frac{\text{Payment } \texttt{amount}}{\text{Invoice } \texttt{total\_amount}}\right)$
     - **Refund / Chargeback:** $\text{Realised FX Gain/Loss} = \left(\text{Original Payment } \texttt{system\_amount} \times \frac{\text{Refund } \texttt{amount}}{\text{Original Payment } \texttt{amount}}\right) - \text{Refund } \texttt{system\_amount}$
   - Reported on a dedicated line item (`Realised Exchange Gains and Losses`) on the monthly Profit & Loss report.

## Authoritative Citations
- *IAS 21, paras. 21 & 28–29* (Initial transaction-date recognition and settlement recognition of exchange differences in profit or loss).
- *US GAAP ASC 830-20-35* (Foreign currency transaction gain and loss recognition).
- *UK FRS 102, §30.7–30.10* (Foreign currency transactions and settlement differences).

## Justification
- Guarantees that `App4` cash balances reconcile to the exact minor unit against Stripe payouts and bank statements while preserving statutory tax-point valuations on invoices and supporting both full and partial instalment settlements.

## Links

- **Governs:** [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md) (the accounting layer's rules).
- **Uses:** [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md) (the accounts that carry out this decision); [[[default:shared-features/shared-f-035/specification]]](C:/dev/project-library-global/shared-features/shared-f-035/specification.md) (settlement entries); [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) (which rate values a document).
- **Topics:** payments; reports.
