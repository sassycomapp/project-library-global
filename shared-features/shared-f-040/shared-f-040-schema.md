---
title: "shared-f-040-schema"
updated: "2026-12-28"
doc-id: "mb-a70a83c4"
type: feature
tags: ["database", "payments"]
aliases: ["mb-a70a83c4"]
---
# shared-f-040 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `selling_settings`
One row: how the client's shop works (f-038, f-039, f-060, f-061, f-041, f-042, f-063, f-033, f-037). Set in onboarding and changed in Settings.

| Column | Type | Notes |
|---|---|---|
| `selling_open` | bool | When False, the catalogue is shown but online buying is closed |
| `sells_to` | string | `consumers` / `businesses` / `both` |
| `governing_law_country` | string | ISO 3166-1 alpha-2; the law of the Terms; set to `business_profile.country` at onboarding |
| `guest_checkout` | bool | True: customers may buy without creating an account |
| `default_stock_location_id` | link → stock_locations | Where stock is taken from when a variant has stock in several locations and no other rule applies |
| `low_stock_threshold` | number | Default threshold for the low-stock alert; a variant may set a threshold of the variant's own |
| `cart_hold_minutes` | number | How long stock stays reserved at payment and the checkout stays open; default `31`, never below 31 (just over the shortest Checkout session Stripe allows; f-039 specification 1.2) |
| `abandoned_cart_hours` | number | Mybizz-Ecom: hours after the last change to a cart with an email before the abandoned-cart email is sent; default `4`; `0` turns the abandoned-cart email off |
| `return_window_days` | number | Mybizz-Ecom: days after delivery within which a customer may request a return; default `30`; never below f-037's goods cancellation period |
| `return_shipping_paid_by` | string | Mybizz-Ecom: `customer` / `business` |
| `digital_download_limit` | number | Downloads allowed per purchased digital item; default `5` |
| `digital_link_days` | number | Days a download link stays valid; default `30` |
| `order_confirmation_note` | string | Text added to the order confirmation email |
| `collection_days` | number | Days a ready collection may wait before the Owner is alerted; default `14` (f-041) |
| `collection_instructions` | string | Opening times and instructions in the "Ready for collection" email (f-041) |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `selling_counters`
Sequence numbers for order and return numbers. One row per counter and local year.

| Column | Type | Notes |
|---|---|---|
| `name` | string | `order` / `return` |
| `year` | number | |
| `last_value` | number | Raised by one, inside a transaction, for each new number |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `sales_orders`
A customer's order (f-040). Placed when the order's payment succeeds, or created by a team member.

| Column | Type | Notes |
|---|---|---|
| `order_number` | string | `ORD-{year}-{sequence}` |
| `contact_id` | link → contacts | The "Counter customer" contact for an anonymous counter sale |
| `email` | string | |
| `channel` | string | `online` / `counter` / `team` (phone or trade) / `replacement` (specification 1.4 step 7) / `membership` (a box order, `mb-2-subs` f-051) |
| `replaces_order_id` | link → sales_orders | For `replacement`: the order whose goods it replaces |
| `buyer_type` | string | `consumer` / `business` |
| `status` | string | `draft` / `placed` / `completed` / `cancelled` |
| `payment_status` | string | `unpaid` / `paid` / `partially_refunded` / `refunded` / `not_required` (a replacement, or a box paid within the membership charge) |
| `fulfilment_status` | string | `not_shipped` / `partially_shipped` / `shipped` / `delivered` / `handed_over` (every physical line taken by the customer at the counter or on collection) / `not_required` (no physical line) |
| `delivery_method` | string | `handover` / `collection` / `shipping` / `download` |
| `pickup_location_id` | link → stock_locations | For `collection` (f-041) |
| `tax_country` | string | The country confirmed for tax before payment (f-033) |
| `tax_country_mismatch` | bool | Billing or shipping country differs after payment; fulfilment held (f-033) |
| `shipping_address` | simpleObject | Snapshot at placing |
| `billing_address` | simpleObject | Snapshot at placing |
| `currency` | string | The customer's currency at placing |
| `shipping_option_id` | link → shipping_options | Where shipping (f-042) is used |
| `shipping_name` | string | Snapshot of the option's name |
| `courier_service` | string | For a live-rate choice: Easyship's courier service, used by Buy label (f-042 specification 1.4 step 2) |
| `prices_include_tax` | bool | True when the order's prices were shown including tax |
| `items_subtotal` | number | All amounts in minor units of the order's currency, fixed at placing |
| `discount_total` | number | |
| `shipping_total` | number | |
| `tax_total` | number | |
| `total` | number | |
| `gift_card_total` | number | Mybizz-Ecom: amount paid by gift cards |
| `refunded_total` | number | Sum of succeeded refunds |
| `system_amount` | number | In the system currency: the sum of the `system_amount` of the order's payments less refunds, from the common `payments` table |
| `pay_on_invoice` | bool | True: paid against the order's invoice, on the customer's invoice terms (`contacts.pay_on_invoice_allowed`) |
| `payment_ids` | links → payments | Every payment and refund of the order |
| `invoice_ids` | links → invoice | The invoices issued for the order; each holds the order's tax record (f-033) |
| `credit_note_ids` | links → credit_notes | The order's Credit Notes |
| `customer_note` | string | Note from the customer at checkout |
| `internal_note` | string | |
| `created_by` | link → users | For a `counter` or `team` order |
| `placed_at` | datetime | |
| `completed_at` | datetime | |
| `cancelled_at` | datetime | |
| `cancel_reason` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4); extra checkout fields |

## `order_items`
One line of an order, with the line's snapshot (f-040).

| Column | Type | Notes |
|---|---|---|
| `order_id` | link → sales_orders | |
| `item_type` | string | `physical` / `digital` / `service` / `package` / `shipping` (f-042) / a type registered by `register_order_item`; `gift_card` in Mybizz-Ecom |
| `variant_id` | link → product_variants | For `physical` and `digital` |
| `item_ref` | string | For other item types: the item, as `table:id` |
| `product_title` | string | Snapshot |
| `variant_title` | string | Snapshot |
| `sku` | string | Snapshot |
| `quantity` | number | |
| `unit_price` | number | Snapshot, in minor units of the order's currency |
| `tax_behavior` | string | `inclusive` / `exclusive`, from f-034 `price_in` |
| `discount_amount` | number | This line's share of discounts, including a member's plan discount |
| `tax_code` | string | Snapshot |
| `tax_rate` | string | Snapshot |
| `tax_amount` | number | |
| `line_total` | number | |
| `shipped_quantity` | number | |
| `handed_over_quantity` | number | Taken at the counter or collected (f-041) |
| `handover_at_counter` | bool | The line leaves with the customer at the counter once paid |
| `returned_quantity` | number | Mybizz-Ecom returns |
| `download_count` | number | For a digital line |
| `download_expires_at` | datetime | For a digital line |
| `download_file_id` | link → files | For a digital line: the file at placing (f-041) |
| `download_token_hash` | string | SHA-256 of the line's download token (f-041) |
| `gift_details` | simpleObject | Mybizz-Ecom gift card line: recipient name and email, message, sending date (f-067) |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md).
- **Built from:** [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md).
- **Topics:** database; payments.
