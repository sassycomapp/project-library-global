---
title: "shared-f-035-scope"
updated: "2026-12-28"
doc-id: "mb-88bcc80c"
type: feature
tags: ["payments", "reports"]
aliases: ["mb-88bcc80c"]
---
# shared-f-035 — Scope

## Purpose

Turns the invoices, payments and refunds the client already has in Mybizz into simple books: expenses with receipt photos, profit and loss, money owed, tax collected and paid, customer statements, and a one-click export of each period for Xero, QuickBooks Online, Wave or the client's accountant.

## Parts

- .1 Expenses
- .2 Reports
- .3 Settlement entries
- .4 Accounting exports
- .5 Financial audit trail

## Rules

1. Mybizz keeps no separate ledger: every figure is computed from the source records (`invoice`, `credit_notes`, `payments`, `expenses`) and from sales documents other features register, so no figure can disagree with its record.
2. Every figure is in the system currency (f-034): documents at their values locked at issue, money movements at the amount actually received or paid out.
3. An expense is recorded as paid, in the system currency, with its tax, category, payment method and an optional receipt photo kept in the client's private storage. An expense entered in error is made void, never deleted.
4. Profit and loss is by month on a cash basis: payments less refunds and chargebacks, plus chargeback reversals, excluding tax, against expenses excluding tax and Stripe fees, with realised exchange gains and losses on their own line.
5. Outstanding invoices are aged in bands of 0–30, 31–60, 61–90 and over 90 days past due.
6. Tax collected comes from issued invoices less credit notes, by tax point; tax paid comes from expenses. The report is for information: the client's tax return is the client's own (f-033).
7. A customer statement lists, for a period, the customer's invoices, credit notes and payments with a running balance; it is downloaded or emailed as a PDF.
8. A payment whose system-currency amount is not yet known is `awaiting_conversion`; it is listed until the Owner or a Manager enters the amount, and only then counts and has its realised gain or loss.
9. An export covers a chosen period and is written as one file for Xero, QuickBooks Online or Wave in that package's own import format, or as a double-entry ledger CSV; it is kept in the client's private storage. Sample rows, drafts, cancelled invoices and void expenses are never exported.
10. Every financial action (issue, payment, refund, credit note, expense, conversion entry, currency or payment setting) is written to an append-only financial audit trail.
11. Only the Owner and Managers see the accounts and run exports; Admins may also record expenses.
12. Financial records are kept 10 years (decision 34). The financial audit trail is never deleted while the instance exists: after 30 days it is held in the client's bucket (f-008).

## Limits

- No bank feed, no bank reconciliation, no payroll, no tax returns, no connection to an outside accounting system (exports are files), no accrual journals. Mybizz-FDA does not use f-035.

## Depends on

- f-004 settings; f-005 alerts; f-008 private storage and exports; f-009 retention; f-015 sample rows; f-016 contacts; f-018 email; f-032 invoices, credit notes and payments; f-033 tax; f-034 currencies and locked values; product features registering sales documents.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 34).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (settings); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (alerts); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (private storage and exports); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (retention); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (invoices, credit notes and payments); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (currencies and locked values).
- **Tested by:** [[[default:shared-features/shared-f-035/tests]]](C:/dev/project-library-global/shared-features/shared-f-035/tests.md).
- **Topics:** payments; reports.
