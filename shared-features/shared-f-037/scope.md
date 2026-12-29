---
title: "shared-f-037-scope"
updated: "2026-12-28"
doc-id: "mb-da513044"
type: feature
tags: ["personal data and law", "payments"]
aliases: ["mb-da513044"]
---
# shared-f-037 — Scope

## Purpose

Gives every private customer at least the consumer rights of the customer's own country, without the client studying consumer law: Mybizz supplies the minimum rules for the United Kingdom, the European Union, the United States and Canada, checked at their official sources and kept current with each release, and every feature that sells applies them.

## Parts

- .1 Rule sets and which one applies
- .2 Cancellation of goods, services and digital items
- .3 Subscriptions and memberships
- .4 The withdrawal function and the customer's notices

## Rules

1. Mybizz supplies one rule set per zone: `GB`, `EU`, `US` and `CA` (decision 35). Each value cites its official source, carries the date it applies from, and changes only with a release. The client may make any value more generous for its own customers, never less.
2. The rule set of a private customer is that of the customer's country: the zone it belongs to, else the client's own zone. A business customer (f-003 `sells_to`, a company whose tax number is verified, or is of a kind Stripe cannot check, f-033) gets no consumer rule set.
3. Goods bought at a distance by a `GB` or `EU` consumer may be cancelled without reason within 14 days of delivery; the refund, including the least expensive standard delivery, is paid within 14 days of the goods coming back or proof of return, or of the cancellation when nothing is to come back.
4. A service bought at a distance by a `GB` or `EU` consumer may be cancelled without reason within 14 days of the booking. It starts within that period only at the customer's express request with the acknowledgement that the right ends once the service is fully given; a cancellation after an early start pays only for the part given. A leisure service on a set date the client marks as such has no cancellation right.
5. A digital item is released within the cancellation period only after the customer's express consent and acknowledgement that the right is then lost.
6. Goods made to the customer's specification and sealed goods unsealed for health or hygiene reasons lose the right as the law states, when the client marks the product so.
7. Every subscription or membership is cancelled online as easily as it was joined, in every zone. Each zone's reminder notices, renewal cooling-off periods and price-change notices apply as its set states; the `US` set follows California's Automatic Renewal Law, the strictest state law.
8. In the `EU` set, a withdrawal function is on every page of the client's website and in the portal, and confirms a withdrawal by email.
9. In `US` and `CA` there is no general cancellation without reason; the full terms are shown before purchase and a copy is emailed at once, so the disclosure duties that would otherwise give a cancellation right are met.
10. A reduced price shows as its earlier price only the lowest price of the 30 days before the reduction, in every zone, the strictest of the four zones' rules.
11. Every right shown to a customer comes from the applied rule set and the client's own more generous terms, and is recorded with the order, booking or membership.

## Limits

- Mybizz supplies minimum rules, not legal advice; the client remains responsible for its trade's own rules (pol-stripe-payments-and-tax R-13). No set exists for countries outside the four zones. Mybizz-FDA does not sell and does not use f-037.

## Depends on

- f-003 `sells_to`; f-005 alerts; f-004 the client's zone; f-016 contacts; f-018 email; f-025 portal; f-026 acceptance and Terms; f-027 public pages; f-031 bookings; f-032 refunds; f-033 tax numbers; f-038 products; f-040 orders; membership and returns features.

## Links

- **Governs:** [[[default:policy-global/pol-stripe-payments-and-tax]]](C:/dev/project-library-global/policy-global/pol-stripe-payments-and-tax.md) (R-13, the client's responsibility); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 35).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (who the client sells to); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (alerts); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the client's zone); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (portal); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (acceptance and Terms); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (public pages); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (bookings); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (refunds); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax numbers); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (products); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (orders).
- **Tested by:** [[[default:shared-features/shared-f-037/tests]]](C:/dev/project-library-global/shared-features/shared-f-037/tests.md).
- **Topics:** personal data and law; payments.
