---
title: "shared-f-032-scope"
updated: "2026-12-28"
doc-id: "mb-529be1b7"
type: feature
tags: ["payments", "personal data and law"]
aliases: ["mb-529be1b7"]
---
# shared-f-032 — Scope

## Purpose

Bills the client's customers and records every payment: invoices with the client's own terms, online card payment through the client's own Stripe account (on the page or by QR code), bank transfer and cash recorded by hand, refunds and credit notes, with tax by Stripe Tax and every figure kept exact for the accounts.

## Rules

1. Stripe is the only online gateway; each client connects its own Stripe account with a restricted key held in the Vault, and online payment is available only while every condition of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) section 6 holds. Bank transfer and cash are always available.
2. An advance payment issues a Paid Invoice at once, dated at receipt; completing the work issues a Balance Invoice only when a balance is due; an invoice can also be issued from a quote (f-017), from time entries, orders and packages, or by hand.
3. Each invoice carries payment terms (due on receipt, or a number of days; default in Settings → Invoicing) and a due date from the issue date. Numbers run in sequence per instance: `INV-{year}-{sequence}`, `CN-{year}-{sequence}`.
4. Only a draft can be edited or cancelled. An issued invoice never changes except its payment status; every correction, refund, return, post-issue discount or lost chargeback is a Credit Note against it.
5. An invoice is `draft`, `sent`, `partially_paid`, `paid`, `overdue` or `cancelled` (drafts only). Once each local day, unpaid invoices whose due date has passed are marked overdue and sent one reminder.
6. Card payment uses Stripe Checkout: embedded in the client's own pages for bookings, orders, packages and invoices, and as a QR code at the counter. Card details never pass through the instance.
7. Tax is calculated by Stripe Tax and recorded in Stripe Tax exactly once per sale; the instance holds no tax rates (f-033).
8. Every payment, refund and chargeback is one `payments` row with Stripe's fee and the amount actually received in the system currency; amounts are exact whole minor units.
9. Refunds are full or partial: through Stripe for a Stripe payment, recorded by hand for a manual one; each issues its Credit Note.
10. The customer sees, downloads and pays invoices in the customer portal (f-025) or from the invoice's own pay link, with no account needed.
11. Invoice and credit note PDFs (and EN 16931 XML for a business customer with a tax number) are kept in the client's private storage and given only to the Owner, Managers and the invoice's own customer.
12. Payment, invoice and credit note records are kept 10 years in every country, also after a customer's erasure (f-009; [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md), Transactions row; decision 34).
13. Test mode and live mode never mix; demo apps and Enterprise test copies use test keys only.

## Limits

- No other online gateway, no stored cards for one-off payments, no late fees, no dunning beyond one reminder (f-021 automations may add more), no multi-currency balances (f-034 sets currencies). Memberships are billed by Stripe Billing (`mb-2-subs` f-051); disputes are f-036; the accounts are f-035.

## Depends on

- f-002 the Vault; f-003 the payment gateway step; f-004 invoicing settings; f-005 summaries and alerts; f-008 private storage; f-009 retention; f-011 and f-014 test keys; f-015 sample rows; f-016 contacts; f-017 quotes; f-018 email; f-021 events; f-022 assists; f-023 voice; f-025 portal; f-026 acceptance; f-028 figures; f-031 bookings; f-040 orders; f-033 tax; f-034 currencies; f-035 accounts; f-036 disputes.

## Links

- **Governs:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (when online payment is available); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (10-year retention of payment records); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 34).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the Vault); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the payment gateway step); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (invoicing settings); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (summaries and alerts); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (private storage); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (retention); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md) (test keys); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (test keys); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (quotes); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (events); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (assists); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (voice); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (portal); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (acceptance); [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md) (figures); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (bookings); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (orders); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (currencies); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md) (accounts); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md) (disputes).
- **Tested by:** [[[default:shared-features/shared-f-032/tests]]](C:/dev/project-library-global/shared-features/shared-f-032/tests.md).
- **Topics:** payments; personal data and law.
