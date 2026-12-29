---
title: "adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes"
doc-id: "mb-48490a7a"
updated: "2026-12-28"
type: decision
tags: ["payments", "personal data and law"]
aliases: ["mb-48490a7a"]
---

# Single Tax-Point Invoice Trigger, Post-Issue Immutability and Credit Notes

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
   - Every full or partial refund, merchandise return, post-issue discount, or lost chargeback issues a formal **Credit Note** (`CN-{YYYY}-{SEQ}`) referencing the original invoice, preserving the original invoice's currency, tax rates, and `exchange_rate`, and reversing the tax the same way the sale was recorded: automatically for a Stripe refund of a Checkout sale, otherwise with `POST /v1/tax/transactions/create_reversal`.
3. **Per-Service Cancellation Policies:**
   - Each `service` defines configurable cancellation rules (`free_cancel_hours`, `refund_percentage`, `no_show_forfeit_deposit`, defaulting to deposit retained on no-show), executed atomically via `refund_service` and Credit Note issuance.

## Authoritative Citations
- *UK Value Added Tax Act 1994, s. 6(4)* & *EU Council Directive 2006/112/EC, Art. 65* (Tax point triggered upon receipt of advance payment).
- *EU Council Directive 2006/112/EC, Art. 90 & Art. 219* & *UK HMRC VAT Notice 700, §18.2* (Prohibition on voiding issued VAT invoices; mandatory credit notes at original supply tax rate).

## Justification
- Prevents double-invoicing and erroneous overdue alerts on paid bookings, maintains an unbroken statutory audit trail, and ensures net tax reported in `App4` matches Stripe Tax filings.

## Links

- **Governs:** [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md) (accounting rules); [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md) (payment behaviour).
- **Uses:** [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (invoices and credit notes); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (cancellation settings on services); [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (reversing tax).
- **Topics:** payments; personal data and law.
