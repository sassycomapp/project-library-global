---
title: "shared-f-017-scope"
updated: "2026-12-28"
doc-id: "mb-fbc89016"
type: feature
tags: ["contacts", "payments", "business"]
aliases: ["mb-fbc89016"]
---
# shared-f-017 — Scope

## Purpose

A team that sells follows every sale on one board, from enquiry to won or lost, with its value, its owner and its expected close date; groups the contacts of each business customer under a company; and sends priced quotes that the customer accepts online and that become the invoice, so nothing is typed twice.

## Parts

One part: rules 1 to 12.

## Rules

### The sales board

1. Sales are tracked on f-016's leads, on one board with f-016's fixed stages; there is no separate deals board (decision 30). A lead carries its value, expected close date, company and quotes.
2. The board shows one column per stage with each column's count and total value, and a list view with the same filters. Staff see and move only the leads assigned to them (f-016 rule 7).
3. A lost lead records its reason.

### Companies

4. A company is a business customer; its contacts link to it, and its record shows its contacts, leads, quotes and invoices.
5. Owner, Manager and Admin create and edit companies. A company is deleted only when nothing links to it.

### Quotes

6. A quote is numbered `QT-{year}-{sequence}` with no gap or repeat, priced in lines like an invoice, with tax from f-033, in the customer's currency, and valid until a date (`quote_valid_days` by default) no more than 90 days after its issue date, the life of its tax calculation.
7. Owner, Manager and Admin create and send any quote; Staff create and send quotes only for leads assigned to them.
8. Sending emails the quote's PDF with a private link to accept or decline it, moves a linked lead to `proposal_quote` if it is at an earlier stage, and records the quote on the contact's timeline. A sent quote is never changed: revising it creates a new quote with a new number, and the old one becomes `superseded`, its link answering that a newer quote exists.
9. The customer accepts or declines at the link or in the customer portal (f-025), with f-026's acceptance box (f-026 rule 9). Acceptance creates exactly one invoice from the quote (f-032), however often it is asked, moves a linked lead to `won`, and notifies the business.
10. A quote past its valid-until date, by the business's time zone, can no longer be accepted and becomes `expired`.
11. A declined quote leaves a linked lead open for follow-up.
12. Accepted quotes are kept as contract records for 10 years ([[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md), Accepted quotes); other quotes of an erased person are deleted. Companies are personal data where they identify a person: when an erased person is a company's only contact, the company's email, telephone, address and notes are emptied, and its name stays only while an invoice links to it; an access request includes the person's company (f-009).

## Limits

- Leads, their stages and assignment are f-016's; invoices and payments are f-032's; tax is f-033's.

## Depends on

- Baseline: the Accepted quotes retention row.
- f-004: `quote_sequence`, `quote_valid_days`; f-008: the private bucket for PDFs; f-009: personal data; f-016: contacts, leads, timeline; f-018: email; f-025: the portal; f-026: Terms and Privacy Policy; f-032: invoices; f-033: tax.

## Links

- **Governs:** [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (how long accepted quotes are kept).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (quote number and validity keys); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the private bucket for PDFs); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data of companies and quotes); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts, leads and timeline); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (sending quotes by email); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (accepting in the customer portal); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (Terms and Privacy Policy acceptance); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (the invoice made from a quote); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax on quote lines).
- **Tested by:** [[[default:shared-features/shared-f-017/tests]]](C:/dev/project-library-global/shared-features/shared-f-017/tests.md).
- **Topics:** contacts; payments; business.
