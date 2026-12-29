---
title: "shared-f-042-specification"
updated: "2026-12-28"
doc-id: "mb-ee7b24cb"
type: feature
tags: ["outside services", "payments", "security"]
aliases: ["mb-ee7b24cb"]
---
# shared-f-042 — Specification

Rule numbers are those of `scope.md`. The Easyship facts this design relies on are in `research.md`; its section 3 is confirmed in a test account before build.

## 1. Behaviour

### 1.1 Connecting Easyship (f-042.1)

1. Settings → Shipping → Connect Easyship asks the Owner, with a fresh second factor (f-002), for the API token and the webhook secret (`webh_…`), stores both in the Vault, and tests the token with one read call; success sets `courier_connections.connected` and `connected_at` and shows the webhook address `/_/api/webhooks/easyship` for the Owner to add in Easyship. A failed test stores nothing (`token_invalid`).
2. A test-mode token sets `test_mode`; labels bought in test mode are marked "Test" everywhere. Sample orders (f-015 `is_sample`) never call Easyship.
3. Disconnect removes both secrets from the Vault; shipments already made keep their records.

### 1.2 Shipments and labels (f-042.1)

1. From a placed order with `delivery_method` `shipping`, Create shipment chooses the location and the lines and quantities (at most each line's unfulfilled quantity, `exceeds_quantity`); the parcel weight is the variants' `weight_grams` (else `default_parcel_weight_grams`), editable with the box size. A packing slip prints from the shipment.
2. Buy label (connected Easyship) buys once only, by the claim pattern of f-019: in one transaction `buy_label` moves `label_status` from `none` to `pending` with `label_claimed_until` 2 minutes ahead, refusing `label_in_progress` while a claim holds and `label_bought` once bought. Outside the transaction the server sends the origin, the destination, the parcel and, across customs territories, each line's description, HS code, country of origin and value (f-038) to Easyship, with the order's chosen courier service, and stores the returned `courier_shipment_ref`, label (as a `files` row of `kind` `delivery`, kept with the order), tracking number, tracking address and `label_cost` with its currency. The shipment's id goes as Easyship's `platform_order_number`. Success stores the label and sets `label_status` `bought`; an Easyship error returns it to `none`, shown in plain words. After a timeout, and before any new attempt, the server looks up an Easyship shipment with that `platform_order_number` and stores it if found, so a label is never bought twice.
3. By hand: the team member types the carrier and tracking number; the tracking address comes from the option's `tracking_url_template` when set.
4. `mark_shipped(shipment)`, in one transaction: for each line f-039 `move_stock(variant, location, −quantity, "shipped", shipment)`, which releases the reservation; `order_items.shipped_quantity` rises; `shipped_at` set; f-040 updates `fulfilment_status` and calls `complete_if_done`; the shipping email (f-018 transactional, customer's language) is queued with the carrier, tracking number and link.
5. `cancel_shipment` while `preparing` returns its lines to unfulfilled and voids a bought label through Easyship where Easyship allows it.
6. `mark_lost(shipment, resolution)` (Owner, Manager), for a `shipped` or `delivered` shipment that the customer did not receive: sets `lost`, `lost_at` and `lost_resolution`; the goods stay out of stock. `resend` calls f-040 `place_replacement(order, the shipment's lines, location)`; `refund` calls f-040 `refund_order` for the shipment's lines' paid amounts and, when no other shipment of the order was delivered, the delivery charge, with reason `lost`. The customer is emailed (f-018 transactional).

### 1.3 Tracking (f-042.1)

1. `/_/api/webhooks/easyship` verifies `X-EASYSHIP-SIGNATURE` (HS256 with the webhook secret) before reading the body, rejects a failure with 401, writes the payload to f-008 `webhooks/easyship/` and a `webhook_log` row, refuses an event already processed, answers at once and processes in a background task.
2. Tracking status events update `tracking_status` and `last_tracking_at`; a delivered status sets `delivered`, `delivered_at` and calls f-040 `complete_if_done`. The customer portal's My Orders (f-040) shows each parcel's status and tracking link.
3. `check_tracking` runs daily at 05:30 UTC: shipments bought through Easyship, `shipped` more than 3 days with no tracking event, have their tracking read from Easyship; if any status is found that no webhook delivered, the Owner is alerted once that Easyship's webhook may be switched off (f-005 `register_alert("easyship_webhook")`); shipments `shipped` 14 days with no delivery are marked delivered automatically.

### 1.4 Delivery options (f-042.2)

1. Settings → Shipping → Delivery options lists `shipping_options`: `flat`, `weight_band`, `live_rate` or `collection` (pickup at an f-041 pickup point), each for `countries`, with `free_over_amount` optional. Where a product feature has registered `register_option_filter(fn, chooser)` (Mybizz-Ecom's delivery zones), an option serves the destinations for which `fn(option, country)` is true, and the option screen shows `chooser` in place of `countries`.
2. Before payment (f-040 Buy now, or the cart), `delivery_choices(order_draft, address)` returns the active options for the destination country and the parcel weight: flat and weight-band prices from the option; live rates from Easyship's rates call, plus the option's `price`, cached 15 minutes per destination postcode and parcel, and kept within Easyship's 10 requests a second. Prices show in the customer's currency (f-034 `price_in`).
3. The chosen option is copied to the order (`shipping_option_id`, `shipping_name`) and charged as an order line of `item_type` `shipping` with tax code `txcd_92010001`: a Checkout line item, or the `shipping_cost` of the f-033 Tax Calculation for an invoice. A live-rate choice stores the courier service so Buy label uses it.

### 1.5 Return labels (f-042.3, Mybizz-Ecom)

1. `buy_return_label(from_address, location, parcel)`, called by a returns feature (Mybizz-Ecom f-063) when a return at the business's cost is approved, buys an Easyship label from the customer's address to the stock location and returns the label file and its cost; the returns feature stores and emails them.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `connect_easyship`, `disconnect_easyship` | Owner (fresh second factor) | Token, secret | Connection | `token_invalid` |
| `save_shipping_option` | Owner, Manager | Option | Option | `invalid` |
| `create_shipment`, `buy_label`, `enter_tracking`, `mark_shipped`, `mark_delivered`, `cancel_shipment` | Team members | Shipment | Shipment | `exceeds_quantity`, `not_connected`, `easyship_error`, `label_in_progress`, `label_bought` |
| `mark_lost` | Owner, Manager | Shipment, `resend` / `refund` | Shipment | `invalid_transition` |
| `delivery_choices` | Anyone | Draft, address | Options with prices | `rate_limited`, `no_options` |
| `buy_return_label` | Owner, Manager, Admin | Address, location, parcel | Label file and cost | `not_connected`, `easyship_error` |

Server-only: `register_option_filter` (a product feature, at start-up), the webhook endpoint `/_/api/webhooks/easyship`, the tasks `check_tracking` (daily, 05:30 UTC) and `retry_easyship_events` (every 5 minutes: processes unprocessed Easyship rows of `webhook_log`).

`delivery_choices` counts against f-009 `check_rate("rates:"+IP hash, 60, 1 hour)`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `courier_connections` | Every Easyship call | Settings |
| `shipments`, `shipment_items` | Orders, portal, disputes (f-036) | Shipment functions, webhook |
| `shipping_options` | Buy now, cart, Settings | Settings |
| `webhook_log` and payloads (f-008) | De-duplication | Webhook endpoint |

Shipments are kept with the order, 10 years (decision 34).

## 4. Integrations

| Service | Use | When unavailable |
|---|---|---|
| Easyship API (rates, shipments, labels, tracking) | Live rates, labels, tracking reads | Live-rate options are hidden and the other options stay; labels are entered by hand |
| Easyship webhooks | Tracking | `check_tracking` reads tracking daily and alerts the Owner |

## 5. Security

- The token and webhook secret live only in the Vault; neither is shown again or logged.
- Every webhook is verified before its body is used, recorded once and processed once.
- Customs and address data go only to Easyship, on the client's own account.

## 6. Text and languages

Screens, the packing slip and the shipping email in all five languages; emails in the customer's language (decision 26).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-042/research]]](C:/dev/project-library-global/shared-features/shared-f-042/research.md) (Easyship facts relied on); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (the claim pattern for buying once); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the Easyship webhook); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (calling Easyship); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (processing webhooks); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (checking tracking); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (buying a label once); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md).
- **Built from:** [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md); [[[default:shared-features/shared-f-042/shared-f-042-schema]]](C:/dev/project-library-global/shared-features/shared-f-042/shared-f-042-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-042/tests]]](C:/dev/project-library-global/shared-features/shared-f-042/tests.md).
- **Topics:** outside services; payments; security.
