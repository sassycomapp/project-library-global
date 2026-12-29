---
title: "shared-f-036-scope"
updated: "2026-12-28"
doc-id: "mb-efc8392a"
type: feature
tags: ["payments"]
aliases: ["mb-efc8392a"]
---
# shared-f-036 — Scope

## Purpose

When a customer disputes a card payment or claims back a Direct Debit, the client hears at once and the books follow the outcome on their own. For a card dispute the client also sees the deadline and gets an evidence pack built from what Mybizz already holds, ready to review and send to Stripe in a few clicks. A Direct Debit claim is shown and recorded; no response can be sent, except to a US bank's authorisation inquiry.

## Parts

- .1 Receiving disputes
- .2 The evidence pack and response
- .3 Outcomes in the books

## Rules

1. Every dispute Stripe reports on a payment of the client's account becomes one `disputes` row linked to that payment, kept in step with Stripe by webhook; its status is Stripe's.
2. An inquiry or early warning, with no money taken, is shown and alerted the same way and marked as such.
3. The Owner and Managers are alerted when a dispute opens, with the amount, reason and evidence deadline, and reminded 2 days before the deadline while no response is sent.
4. Mybizz assembles an evidence pack from its own records of the sale (invoice, acceptance of terms, the booking, order or membership, delivery or attendance, and messages with the customer); the Owner or a Manager reviews it, adds text and files, and either submits it or accepts the dispute. Mybizz never submits or accepts on its own.
5. Money taken by a dispute is a `chargeback` payment with Stripe's dispute fee and, where a response was sent, Stripe's response fee, of which the client is told before sending; money returned on a win is a `chargeback_reversal`; both at the amounts of Stripe's balance transactions.
6. A lost or accepted dispute issues a Credit Note for the disputed amount and reverses its tax; a won dispute changes no document.
7. A dispute that Stripe opens already decided (as for most Direct Debit claims) is recorded at once with its outcome and no evidence step. No Bacs, SEPA or pre-authorised debit claim takes evidence; of Direct Debit claims only a US bank (ACH) authorisation inquiry can be answered.
8. The client is responsible for its disputes and their outcomes ([[[default:policy-global/pol-stripe-payments-and-tax]]](C:/dev/project-library-global/policy-global/pol-stripe-payments-and-tax.md) R-13); Mybizz provides the tool.
9. Every dispute action is written to the financial audit trail (f-035).

## Limits

- No dispute insurance, no automatic responses, no disputes for payments outside Stripe. Mybizz-FDA does not use f-036.

## Depends on

- f-005 alerts; f-008 webhook payloads and private storage; f-018 email; f-026 acceptance records; f-032 payments, credit notes and webhooks; f-033 tax reversal; f-035 audit trail and books; product features supplying evidence (f-031, f-040, membership features).

## Links

- **Governs:** [[[default:policy-global/pol-stripe-payments-and-tax]]](C:/dev/project-library-global/policy-global/pol-stripe-payments-and-tax.md) (R-13, the client's responsibility).
- **Uses:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (alerts); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (webhook payloads and private storage); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (acceptance records); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (payments, credit notes and webhooks); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax reversal); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md) (audit trail and books); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (booking evidence); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (order evidence).
- **Tested by:** [[[default:shared-features/shared-f-036/tests]]](C:/dev/project-library-global/shared-features/shared-f-036/tests.md).
- **Topics:** payments.
