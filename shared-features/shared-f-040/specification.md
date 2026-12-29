---
title: "shared-f-040-specification"
updated: "2026-12-28"
doc-id: "mb-ad16660f"
type: feature
tags: ["payments", "contacts"]
aliases: ["mb-ad16660f"]
---
# shared-f-040 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Orders and lines

1. `sales_orders.status`: `draft` → `placed` → `completed`; `draft` → `cancelled`; `placed` → `cancelled`. Each transition is one server function that checks the current status, applies the change and writes the activity entry in one `anvil.tables` transaction; any other transition is refused `invalid_transition`.
2. `register_order_item(item_type, find_fn, on_placed, on_cancelled, fulfilled_fn)` is called at start-up by each product feature whose items can go on an order (services, packages, and in Mybizz-Subs memberships), so a team member can add them beside products; `on_placed` creates what the item gives (a package's credits, for example) and `on_cancelled` removes it, and on a consumer's withdrawal settles the line's refund itself. `fulfilled_fn(line)`, optional, tells whether a line delivered later is fulfilled; without it the line counts as fulfilled at placing. An order that holds a membership is paid by one Checkout Session in `subscription` mode, with the order's other lines as one-time prices charged on the membership's first invoice; the membership feature handles that first invoice's payment and Paid Invoice and calls `place_order`.
3. `add_line(order, item_type, item, quantity)` copies into `order_items` the title, SKU, `item_type` (`physical` / `digital` / `service` / `package`, or a registered type), `tax_code` (f-033), and the unit amount and `tax_behavior` from f-034 `price_in(item, order.currency, country, contact, quantity)` (`contact`: the order's contact on an order a team member builds; on an online order the signed-in customer, or empty for a guest, so a typed email never unlocks a segment price or a member discount), called again whenever the line's quantity changes; for a variant, a line discount where the variant is `discountable` (f-038), from the function registered with `register_line_discount(fn)`, `fn(contact)` returning a percentage; with none registered, or no contact, no discount.
4. Placing, `place_order(order)`, in one transaction: takes `ORD-{year}-{sequence}` from `selling_counters` (the local year in `business_profile.timezone`); matches the customer to a contact by email or creates one (source `order`) when the draft has none, and calls f-016 `add_contact_event(contact, "order", order, …)`; calls f-039 `reserve` and `commit_reservations` with `for_record` `order:{id}` for lines with stock (the online path commits the hold taken at 1.2 step 2); calls f-037 `consumer_terms` for each line and writes `consumer_rights` (record type `order`); calls each registered `on_placed`; queues the confirmation email (1.5 step 2).
5. A line whose item is digital only, or a service or package, counts as fulfilled at placing for rule 9, and a registered type as its `fulfilled_fn` says; `completed` is set by `complete_if_done(order)`, called at placing and whenever a handover (f-041), collection, shipment (f-042) or delivery changes; on setting it, f-040 calls each function registered with `register_order_completed(fn)` with the order (Mybizz-Ecom's `order_delivered`, f-062).

### 1.2 Buying online

1. On a published product page (f-038 1.3) the buy action of a product without a cart is Buy now, whose final button reads f-037's `buy_and_pay` (f-037 specification 1.2 step 9): the visitor chooses the variant and quantity, the delivery method the product allows (collection at a pickup location (f-041), download, or posting where f-042 is used), and gives name, email and the billing country, confirmed for tax (f-033 specification 1.4).
2. `start_order_checkout` checks `selling_settings.selling_open`, finds or creates the contact (f-016 `find_or_create_contact`, source `order`), creates a `draft` order of channel `online` (or takes the draft a product feature has made with its registered lines), holds stock with f-039 `reserve(lines, location, hold_until, "order:{id}")` (an `out_of_stock` answer is shown on the page), shows the f-026 `acceptance_box` and, for a consumer buying a digital item, the f-037 early-access acceptance, records both with `record_acceptance` when the customer continues, and calls f-032 `start_checkout("order", order, lines, currency, expires_at)` with `expires_at` = now + `selling_settings.cart_hold_minutes`.
3. f-040 registers `register_checkout_handler("order", on_order_paid, on_order_expired)`. `on_order_paid` runs inside f-032's transaction after the payment and the Paid Invoice are recorded: it places the order (1.1 step 4), re-reserving if the hold expired, and, if the stock is gone, cancels the order and calls f-032 `refund_payment` in full with the customer and the Owner emailed. `on_order_expired` cancels the draft and releases the hold.
4. A billing or shipping country that differs from the confirmed one after payment marks the order `tax_country_mismatch` and holds fulfilment for a team member (f-033 specification 1.4).
5. A signed-in Customer whose contact has `pay_on_invoice_allowed` may choose Pay on invoice instead of Checkout: no payment is opened, the order is placed at once with `payment_status` `unpaid` and `pay_on_invoice`, and its invoice is issued with the contact's `payment_terms_days` (1.4 step 2). Mybizz offers no credit limits; the client decides per contact.
6. Guest buying follows `selling_settings.guest_checkout`; with it off, the visitor signs in or creates a Customer account first (f-025).
7. Mybizz-Ecom's cart replaces Buy now: its checkout calls `start_order_checkout` with the cart's lines, the buyer, the delivery method, address and delivery line, each line's discount share (`discount_amount`) and the delivery discount its discount feature works out, the gift-card amount and each gift card line's `gift_details`; the rules from 1.1 step 3 on apply unchanged. A feature that adjusts an order's amounts, or must act when an order is placed, registers `register_order_adjustment(kind, on_drafted, on_placed, on_released)`: `on_drafted(order)` runs in the transaction that drafts the order and may refuse with a reason (the draft is not made and checkout shows the change), `on_placed(order)` in the placing transaction, and `on_released(order)` when the draft is discarded or expires or the placed order is cancelled. Checkout is opened for the total less the gift-card amount (`gift_card_total`, f-032 specification 1.3 step 1); when the gift card covers the whole total, the order is placed at once and its invoice issued as 1.4 step 2.

### 1.3 Counter and team orders

1. Sales → New order opens the counter screen: find or add the customer (optional for an anonymous counter sale, which is placed against the contact "Counter customer"), add lines by search or barcode scan (the device camera or a keyboard-wedge scanner typing the barcode), choose the location the goods are taken from, and see totals with tax from f-033 `calculate_tax`.
2. Payment choices on placing:
   - **Card by QR** (stripe-reference 3.4): the stock is held with f-039 `reserve` and the physical lines are flagged `handover_at_counter`; `start_checkout` runs with `expires_at` 31 minutes; the screen shows the session URL as a QR code and polls the order until it is paid. Nothing leaves stock until payment: `on_order_paid` places the order and writes `handed_over` through f-039 `move_stock`, setting `handed_over_quantity`, in the same transaction; `on_order_expired` releases the hold and cancels the draft.
   - **Payment link**: the order is placed, stock reserved and committed, and the f-032 pay link `/pay/{token}` is emailed or texted.
   - **Cash or bank transfer**: the order is placed and f-032 `record_manual_payment` records the payment against the order's invoice.
   - **Pay on invoice**: for a contact with `pay_on_invoice_allowed`, the invoice is issued at placing with the contact's `payment_terms_days`; f-032 sends overdue reminders.
3. A counter order paid in cash, by transfer or on invoice, whose physical lines leave with the customer, writes `handed_over` through f-039 `move_stock` for each line at placing, so the order completes at once; a QR order does so on payment (step 2).
4. A phone or trade order stays `placed` until its goods are collected (f-041) or shipped (f-042).

### 1.4 Payment, invoice and refunds

1. Every payment is a row of the common `payments` table, linked in `payment_ids`; `payment_status` follows: `unpaid` → `paid` when payments reach the total; `partially_refunded`; `refunded`. `system_amount` is the sum of the payments' `system_amount` less refunds (f-032, f-035).
2. Invoices: a Checkout payment's Paid Invoice is issued by f-032; a cash, bank-transfer, payment-link or pay-on-invoice order has its invoice built by f-032 `save_draft_invoice` from the order lines and issued with `issue_invoice`, which records the tax once (f-033 `record_tax`). The invoice is linked in `invoice_ids`.
3. `refund_order(order, amount, reason, lines)` (Owner, Manager): amount up to paid less earlier refunds; refunds card and other payments first and `voucher` payments last; calls f-032 `refund_payment` (Credit Note, Stripe refund or manual refund, tax reversal) and links the Credit Note in `credit_note_ids`. A line refunded in full releases its consumer right.
4. `cancel_order(order, reason)`: a draft is discarded; a placed order only while no goods have left: reservations released (f-039), each registered `on_cancelled` called, a paid order refunded in full through 1.4 step 3, the customer emailed.
5. f-040 registers `register_dispute_evidence("order", order_evidence, on_order_dispute_closed)` (f-036): the evidence is the lines, the billing and shipping address, the carrier, tracking and delivery, or the collection or handover record with its time and team member.
6. f-040 registers `register_withdrawal_handler("order", on_order_withdrawn)` (f-037): a withdrawal of an unshipped order cancels it (1.4 step 4); of a delivered one it records the withdrawal and, once the goods are back or proof of return is given, refunds through 1.4 step 3 within f-037's deadline; where a returns feature has registered `register_goods_return(open_fn)` (Mybizz-Ecom f-063), f-040 calls `open_fn(order, lines, withdrawal)` instead, and that feature records the goods' return and makes the refund through 1.4 step 3. A line of a registered type is passed to its `on_cancelled`, which settles that line's refund.
7. `place_replacement(order, lines, location)`, called by a returns feature or by f-042 for a lost parcel, places an order of channel `replacement` with `replaces_order_id`, the same variants and quantities at a unit amount of zero, `payment_status` `not_required` and no invoice, its stock reserved at `location` and fulfilled as any order.

### 1.5 Order viewer, emails and the customer portal

1. Sales → Orders lists orders by status, payment, fulfilment, channel and date, with search by number, customer or SKU. The order viewer allows, by status: draft — edit lines, place, discard; placed — create a shipment (f-042), hand over or collect (f-041), refund, cancel while nothing has left, resend the confirmation; completed — refund, resend; cancelled — view only.
2. The confirmation email (f-018 transactional, the customer's language) carries the lines, totals and tax, the delivery or collection details, the download links (f-041), the consumer's cancellation information (f-037 rule 9), the `order_confirmation_note`, and "Create your account" while the contact has no Customer account (f-025 specification 1.1 step 1).
3. f-040 registers My Orders with f-025 `register_portal_section("orders", …)`: each order with its lines, status, invoices and Credit Notes, downloads, and the withdrawal action while f-037 allows one.
4. f-040 calls f-016 `register_contact_link("sales_orders", "contact_id")` at import.

### 1.6 Selling settings

Settings → Selling holds the one `selling_settings` row. `sells_to` is set at onboarding in Mybizz-Ecom (f-003) and starts as `both` elsewhere; `governing_law_country` starts as `business_profile.country`, `guest_checkout` as True and `default_stock_location_id` as the first location (f-039); the rest take their defaults. `cart_hold_minutes` is never below 31 and `return_window_days` never below f-037's goods cancellation period.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `start_order_checkout` | Anyone | Variant and quantity, or a draft order; delivery, customer, country | Checkout | `selling_closed`, `out_of_stock`, `rate_limited` |
| `create_order`, `add_line`, `remove_line`, `place_order` | Team members | Order, lines, payment choice | Order | `invalid`, `out_of_stock`, `invalid_transition` |
| `record_order_payment` | Owner, Manager, Admin; Staff for cash at the counter on an order being placed | Order, method, amount | Payment, through f-032 `record_manual_payment` | `overpaid` |
| `refund_order`, `cancel_order` | Owner, Manager; `cancel_order` on a draft or unpaid order: team members | Order, amount, reason | Order | `exceeds_paid`, `goods_left`, `invalid_transition` |
| `list_orders`, `get_order` | Team members | Filters | Orders | — |
| `my_orders` | Customer | — | The customer's own orders | — |
| `save_selling_settings` | Owner, Manager | Settings | Settings | `invalid` |

Server-only: `register_order_item`, `register_line_discount`, `register_order_completed`, `register_order_adjustment`, `register_goods_return`, `place_replacement`, `complete_if_done`, `on_order_paid`, `on_order_expired`, `order_evidence`, `on_order_withdrawn`.

At start-up, in Mybizz-Ecom, f-040 registers with f-023 `register_voice_question` and `register_briefing_line` the orders waiting to be shipped.

`start_order_checkout` counts against f-009 `check_rate("checkout:"+IP hash, 20, 1 hour)`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `sales_orders`, `order_items` | Orders, portal, reports (f-035), disputes | Order functions only |
| `selling_settings` | Every selling feature | Settings, onboarding |
| `selling_counters` | — | `place_order`, returns |

Orders and their lines are kept 10 years with the sale's financial records (decision 34; f-009 `keep`).

## 4. Integrations

Stripe through f-032 (Checkout, refunds) and f-033 (tax); no other outside service.

## 5. Security

- Prices, tax and totals are worked out on the server from the catalogue and f-034; nothing priced by the browser is trusted.
- An order is paid only on Stripe's signed webhook or a team member's recorded payment; the counter screen's polling only reads.
- A Customer reads only orders linked to the Customer's own contact; the portal never shows another contact's order by id.
- Refunds and cancellation of paid orders are for the Owner and Managers and are logged with f-035 `log_financial_action`.

## 6. Text and languages

Screens, emails, the portal and the QR screen in all five languages; emails go in the customer's language (decision 26).

## Links

- **Governs:** [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) (every sale starts as an order); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (selling audience set at onboarding); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (keeping order records); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (voice); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md) (logging refunds in the books); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md) (shipments); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (each status change in one transaction); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md).
- **Built from:** [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-040/shared-f-040-schema]]](C:/dev/project-library-global/shared-features/shared-f-040/shared-f-040-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-040/tests]]](C:/dev/project-library-global/shared-features/shared-f-040/tests.md).
- **Topics:** payments; contacts.
