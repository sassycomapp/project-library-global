---
title: "shared-f-040-scope"
updated: "2026-12-28"
doc-id: "mb-c6b1d296"
type: feature
tags: ["payments", "contacts"]
aliases: ["mb-c6b1d296"]
---
# shared-f-040 — Scope

## Purpose

Records every sale of goods as an order, whether the customer buys online or a team member sells at the counter, by phone or to a trade customer, so stock, payment, invoice, tax and the customer's record always agree.

## Parts

- .1 Orders and their lines
- .2 Buying online
- .3 Counter and team orders
- .4 Payment, invoice and refunds
- .5 Order viewer, emails and the customer portal
- .6 Selling settings

## Rules

1. Every sale of goods starts as an order in Mybizz before any payment (adr-shared-selling-module). An order line is a product variant, or a service or package that a product feature registers as sellable on an order, so one order can mix goods, digital items, services and packages.
2. Each line keeps a snapshot of what was sold: title, SKU, item type, tax code, unit price, tax behaviour, discount and tax, so later catalogue changes never alter an order.
3. An order is `draft`, `placed`, `completed` or `cancelled`. A team member's draft holds no stock and can be edited; a draft being paid online or by QR code holds its stock only while its checkout is open. Placing takes the order number, reserves and commits stock (f-039), records the consumer's rights (f-037) and links the customer to a contact (f-016). `completed` and `cancelled` are final.
4. Online, the customer buys from the product page: an order is drafted with the stock held for the checkout's hold time, and placed only when Stripe's signed webhook reports the payment; an expired or failed payment cancels the draft and releases the stock.
5. At the counter or by phone, a team member builds the order and the customer pays by card through a QR code on the customer's own phone, by a payment link, in cash or by bank transfer. A business customer allowed to pay on invoice receives the order's invoice on the customer's terms.
6. The order's currency, prices and tax behaviour come from f-034 and f-033 at placing; tax is recorded once, by Checkout or by the issued invoice.
7. Every payment issues the order's Paid Invoice; every refund issues a Credit Note; an invoice is never changed. Payments and refunds are rows of the common payments table, linked from the order.
8. A placed order is cancelled only while no goods have left; a paid order is then refunded in full. A refund of any amount up to what was paid, less earlier refunds, can be made from the order.
9. An order is completed when every physical line has been handed over, collected or delivered and every digital line made available.
10. The customer receives the order confirmation email at once and sees every order under My Orders in the portal.
11. The Owner, Managers and Admin create, place and take payment for orders; Staff build and place counter orders and take payment; refunds and cancellation of paid orders are for the Owner and Managers.

## Limits

- No layaway, partial deposits on goods or credit accounts beyond pay on invoice. Carts, discounts, gift cards, delivery zones and returns of shipped goods are Mybizz-Ecom features; shipping is f-042. Mybizz-FDA does not use f-040.

## Depends on

- f-016 contacts; f-018 email; f-001 roles; f-025 portal; f-026 acceptance; f-032 payments and invoices; f-033 tax; f-034 currencies; f-036 disputes; f-037 consumer rights; f-038 catalogue; f-039 stock; f-041 collection and downloads.

## Links

- **Governs:** [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) (every sale starts as an order).
- **Uses:** [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (portal); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (acceptance); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (payments and invoices); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (currencies); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md) (disputes); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md) (consumer rights); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (catalogue); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md) (stock); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md) (collection and downloads); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-040/tests]]](C:/dev/project-library-global/shared-features/shared-f-040/tests.md).
- **Topics:** payments; contacts.
