---
title: "readiness-audit-findings-j-ecom-features"
updated: "2026-12-24"
doc-id: "mb-a7a8371f"
type: record
aliases: ["mb-a7a8371f"]
---
# Mybizz-Ecom feature folders: audit findings

Path keys: `E/` = `/mnt/c/dev/dev-mb-4-ecom/mb-4-ecom-project-library/features/mb-4-ecom-`; `S/` = `/mnt/c/dev/project-library-global/shared-features/shared-`.
Counts: high 5, medium 12, low 13.

## High

### f-059 / shared-f-040: a guest who types a member's email gets the segment price
- Kind: contradiction
- Severity: high
- Evidence: E/f-059/scope.md:23 "an email typed at checkout never unlocks them"; E/f-059/specification.md:26-27 "for ... a checkout matched only by email, `contact` is empty" and "f-040 `add_line` all show and charge the same amount". S/f-040/specification.md:23 `start_order_checkout` "finds or creates the contact", and :16 `add_line` calls "`price_in(item, order.currency, country, order.contact, quantity)`". A guest order therefore passes the email-matched contact, and f-059-AT-05 fails.
- Which side is right: f-059 (scope rule 4; f-064 applies the same rule). Technical.
- Smallest correction (S/f-040/specification.md): "from f-034 `price_in(item, order.currency, country, order.contact, quantity)`" → "from f-034 `price_in(item, order.currency, country, contact, quantity)` (`contact`: the order's contact on a team member's order; on an online order the signed-in customer, or none for a guest)"

### f-067: the gift card code is never stored, so the later send cannot include it
- Kind: broken-reference
- Severity: high
- Evidence: E/f-067/specification.md:16 "only its SHA-256 hash and last four characters are stored. The task `send_gift_cards` (every 15 minutes) sends each card due through f-018 (transactional) with the code". Cards are created at `on_placed` (:15) and may be due up to 90 days later (:14). E/f-067/schema.md:15 holds `code_hash` only.
- Which side is right: hash-only storage (specification section 5). Technical.
- Smallest correction: "only its SHA-256 hash and last four characters are stored." → "the code is made only when the card's email is sent, and only its SHA-256 hash and last four characters are stored."

### f-067 / f-060: recipient, message and sending date are lost between product page and order
- Kind: missing
- Severity: high
- Evidence: E/f-067/specification.md:14 "its product page adds the recipient's name, email and a message ... and the sending date". E/f-060/schema.md:33-35 `cart_items` holds only `cart_id`, `variant_id` ("Unique within the cart"), `quantity`; E/f-060/specification.md:14 `add_to_cart(cart_token, variant, quantity)`; E/f-061/specification.md:31 passes no gift data; `order_items` has no column for it. `on_placed` cannot fill `recipient_email` or `send_at`, and two cards of one amount merge into one line.
- Which side is right: f-067 (scope rule 1). Technical.
- Smallest correction:
  - E/f-060/schema.md: "Unique within the cart |" → "Unique within the cart, except gift card lines |"; "| `quantity` | number | 1 to 999 |" → "| `quantity` | number | 1 to 999; 1 for a gift card line |" plus the row "| `gift_details` | simpleObject | Gift card line only: recipient name, email, message, sending date (f-067) |".
  - E/f-060/specification.md: "`add_to_cart(cart_token, variant, quantity)` creates" → "`add_to_cart(cart_token, variant, quantity, gift_details)` (`gift_details` for a gift card only; each makes its own line) creates".
  - E/f-061/specification.md: "the gift-card amount (f-067) and the note;" → "the gift-card amount (f-067), the note and, in `sales_orders.metadata.gift_cards`, each gift card line's `gift_details`;"
  - E/f-067/specification.md: "in the order's currency, with an `issued` transaction" → "in the order's currency, with the recipient, message and sending date of `sales_orders.metadata.gift_cards`, and an `issued` transaction"

### f-067: cancelling a paid order gives the gift card its money back twice
- Kind: wrong
- Severity: high
- Evidence: S/f-040/specification.md:28 `on_released(order)` runs when "the placed order is cancelled"; :46 cancelling refunds a paid order in full, voucher payment included. E/f-067/specification.md:27 "`on_released` sets it `released`" and :29 `refund_fn` "adds a `refunded` transaction"; :28 balance = "sum of its `held` and `done` transactions". Releasing the `done` spend and adding a refund credits the amount twice.
- Which side is right: the refund path (scope rule 5); release is for held amounts (scope rule 4). Technical.
- Smallest correction (E/f-067/specification.md): "`on_released` sets it `released`." → "`on_released` sets a `held` transaction `released`; a `done` one stays, and the cancellation's refund returns the money through `refund_fn` (step 4)."

### f-060 / shared-f-019: the abandoned-cart email cannot carry the restore link
- Kind: broken-reference
- Severity: high
- Evidence: E/f-060/scope.md:24 "with a link that restores the cart"; E/f-060/specification.md:31 "The link is offered to f-019 as the merge field `{cart_link}`". S/f-019/specification.md:15 "the merge fields are `{first_name}` and `{business_name}`" (also S/f-019/scope.md rule 3); f-019 has no function to register another, and only the token's hash is stored, so the link cannot be rebuilt at send time.
- Which side is right: f-060 (the promise in its rule 5, and f-019 rule 5 names an Abandoned Cart sequence). Technical.
- Smallest correction:
  - E/f-060/specification.md: "The link is offered to f-019 as the merge field `{cart_link}`." → "f-060 registers it with f-019 `register_merge_field(\"cart_link\", \"cart_abandoned\", fn)`; `fn(contact_id, cart_id)` makes a new token at each send, stores its hash and returns the link."
  - S/f-019/specification.md: "the merge fields are `{first_name}` and `{business_name}`;" → "the merge fields are `{first_name}`, `{business_name}` and, in a sequence, any field a feature registers for its trigger event with `register_merge_field(name, event, fn)`;"

## Medium

### f-060: nothing stops the reminder after the order is placed
- Kind: missing
- Severity: medium
- Evidence: E/f-060/scope.md:24 "It is never sent once the cart's order is placed." E/f-060/specification.md:32 leaves sending to an f-019 sequence; S/f-019/specification.md:27 ends an enrolment only on the sequence's exit event; f-060 registers no event for a recovered cart and names no exit event (`payment_received` would miss a Pay on invoice order), and the send waits for the send hour.
- Which side is right: the scope rule. Technical.
- Smallest correction (E/f-060/specification.md): "`cart_abandoned` fires once per cart." → "`cart_abandoned` fires once per cart. f-060 also registers `cart_recovered`, the reminder sequence's exit event, and fires it when a cart that fired `cart_abandoned` has its order placed."

### f-060 / f-061: no function stores the checkout email on the cart
- Kind: missing
- Severity: medium
- Evidence: E/f-061/specification.md:15 "the email is stored on the cart (f-060)" and :50 "Email, through f-060". E/f-060/specification.md:40-46 lists no function that writes `carts.email`. Abandoned-cart reminders (f-060 rule 5) depend on it.
- Which side is right: f-061. Technical.
- Smallest correction (E/f-060/specification.md): "Server-only: `cart_lines_for_order`, `attach_order`," → "Server-only: `set_cart_email(cart, email)` (called by f-061 `checkout_quote`), `cart_lines_for_order`, `attach_order`,"

### f-061: still returns a "Checkout address", which an embedded session does not have
- Kind: contradiction
- Severity: medium
- Evidence: E/f-061/specification.md:32 "returns the Checkout address"; :43 "Checkout address or placed order". S/f-032/specification.md:39 "`ui_mode=embedded`, returned to the page that mounts it"; [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md):82 the same.
- Which side is right: shared-f-032 1.3 (newer). Technical.
- Smallest correction (E/f-061/specification.md): "and returns the Checkout address." → "and returns the embedded Checkout Session, which the page mounts (f-032 specification 1.3 step 1)."; "Checkout address or placed order" → "Checkout Session to mount, or placed order"

### f-061: the result page's order token is stored nowhere
- Kind: missing
- Severity: medium
- Evidence: E/f-061/specification.md:34 "`/checkout/done/{order_token}`" and :44 `get_checkout_result` takes "Order token". f-061 owns no table; S/f-040/schema.md `sales_orders` has no token or token hash column.
- Which side is right: the page is needed; a signed token needs no column. Technical.
- Smallest correction (E/f-061/specification.md): "Stripe returns the shopper to `/checkout/done/{order_token}`" → "Stripe returns the shopper to `/checkout/done/{order_token}` (the order's id signed by the server, so no column stores it)"

### f-062: the price filter and sort leave out sale prices
- Kind: contradiction
- Severity: medium
- Evidence: E/f-062/specification.md:16 "read from f-034 `storefront_prices` ... (so the filter matches the shown prices)". S/f-034/specification.md:28 price rules (f-059 sales, f-064 public sales) are applied inside `price_in` and are not stored in `storefront_prices`. E/f-062/scope.md rule 2 "Filters work on the price the visitor sees".
- Which side is right: the scope rule. Technical.
- Smallest correction (E/f-062/specification.md): "read from f-034 `storefront_prices` for that currency and display (so the filter matches the shown prices)." → "from f-034 `price_in` for that currency and display, so active price lists (f-059) and public sales (f-064) are included and the filter matches the shown prices."; and "| `storefront_prices` (f-034) | Price filter and sort |" → "| Prices (f-034 `price_in`) | Price filter and sort |"

### f-062: country selector hidden unless currency mode is region
- Kind: contradiction
- Severity: medium
- Evidence: E/f-062/scope.md:22 the header carries "the country selector that sets the currency and price display (f-033, f-034)". E/f-062/specification.md:23 shows it only "when the storefront currency mode is customer-region". S/f-033/specification.md:34 the country picked there also decides tax-included display, in every mode.
- Which side is right: the scope rule and f-033. Technical.
- Smallest correction (E/f-062/specification.md): "and, when the storefront currency mode is customer-region, the country selector" → "and the country selector"

### f-063: `close_return` cannot receive the remedy or the no-remedy reason
- Kind: broken-reference
- Severity: medium
- Evidence: E/f-063/specification.md:26 `close_return(return, amount, refund_delivery, deduction, deduction_reason)`, yet the same step chooses `repair`, `replacement`, `price_reduction`, `refund` or `none` with a recorded reason, and errors `remedy_not_open`, `reason_required` (:54). `approve_return` (:18) offers only "`refund` or `replacement`", though repair comes first.
- Which side is right: the behaviour and schema (`resolution`, `no_remedy_reason`). Technical.
- Smallest correction (E/f-063/specification.md): "`close_return(return, amount, refund_delivery, deduction, deduction_reason)`" → "`close_return(return, resolution, amount, refund_delivery, deduction, deduction_reason, no_remedy_reason)`"; "resolution `refund` or `replacement` (a cancellation is always `refund`" → "resolution `refund`, `replacement` or `repair` (a cancellation is always `refund`"

### f-063: an automatically approved cancellation gets no return location and no prepaid label
- Kind: contradiction
- Severity: medium
- Evidence: E/f-063/scope.md:28 "With Easyship connected, a return at the business's cost gets a prepaid label". specification.md:17 a cancellation opens "`approved` at once"; the location and label are set only in `approve_return` (:18), which it never passes. `receive_return` (:24) needs `return_location`.
- Which side is right: the scope rule. Technical.
- Smallest correction (E/f-063/specification.md): "and emails the return instructions." → "takes `selling_settings.default_stock_location_id` as the return location, buys the label as step 5 sets out when the business pays the return postage, and emails the return instructions."

### f-063: "Cancel these items" calls a withdrawal that takes no items
- Kind: broken-reference
- Severity: medium
- Evidence: E/f-063/specification.md:15 "Cancel these items (no reason needed)", which calls f-037 `withdraw` for the order. S/f-037/specification.md:95 `withdraw` inputs are "Name, email, reference". f-063 rule 3 ("when the whole order comes back") expects part cancellations.
- Which side is right: f-063. Technical.
- Smallest correction (S/f-037/specification.md): "Name, email, reference | Withdrawal" → "Name, email, reference, lines (empty: all) | Withdrawal"

### f-064 / shared-f-034: two features register a price rule, f-034 takes one
- Kind: broken-reference
- Severity: medium
- Evidence: E/f-064/specification.md:20 "(lowest rule wins, f-034)"; f-059 specification 1.2 step 1 also registers. S/f-034/specification.md:28 speaks of one rule and says nothing about the lowest of several.
- Which side is right: f-064 and f-059 (f-059 rule 3, lowest price). Technical.
- Smallest correction (S/f-034/specification.md): "When a product feature has registered a price rule with `register_price_rule(fn)` and `fn(item, contact, quantity)` returns a system price below the item's own" → "When product features have registered price rules with `register_price_rule(fn)` and the lowest system price any `fn(item, contact, quantity)` returns is below the item's own"

### f-064: does a public sale stack on a price-list price?
- Kind: contradiction
- Severity: medium
- Evidence: E/f-064/scope.md:24 "Prices from price lists (f-059) ... come first; discounts apply to the price that results." specification.md:20 the public sale returns "the base price less the discount (lowest rule wins)". Price list £8, base £10, 20% public sale: scope gives £6.40, specification £8.
- Which side is right: INTENT for the price charged. Recommended: lowest price wins (f-059 purpose: "The customer always pays the lowest price that applies").
- Smallest correction (E/f-064/scope.md): "discounts apply to the price that results." → "discounts apply to the price that results. A public sale is worked from the base price, and the lowest price applies."

### f-005-a: no source for product views and cart additions
- Kind: missing
- Severity: medium
- Evidence: E/f-005-a/scope.md:14 "Product page views and cart additions are counted on the instance's own pages". No feature (f-060, f-062, f-038, this adaptation) records them, and there is no specification.
- Which side is right: the rule stands; the source is missing. f-027 `page_views` already counts by route. Technical.
- Smallest correction: "are counted on the instance's own pages;" → "are counted on the instance's own pages (views from f-027 `page_views` for the product's route; cart additions by f-060 `add_to_cart` into the day's `add_to_cart_count`, which the summary function keeps);"

## Low

### f-062 / shared-f-040: nothing marks a digital-only order completed
- Kind: missing
- Severity: low
- Evidence: E/f-062/scope.md:23 "After an order is completed, the customer is asked"; specification.md:28 fires on `completed`. S/f-040/specification.md:18 `complete_if_done` is "called whenever a handover (f-041), collection, shipment (f-042) or delivery changes"; a download-only order has none, and placing (:17) does not call it.
- Which side is right: S/f-040/scope.md rule 9 (complete when every digital line is made available). Technical.
- Smallest correction (S/f-040/specification.md): "called whenever a handover (f-041), collection, shipment (f-042) or delivery changes" → "called at placing and whenever a handover (f-041), collection, shipment (f-042) or delivery changes"

### f-061: wording and AT-15 still describe a separate Stripe page
- Kind: contradiction
- Severity: low
- Evidence: E/f-061/scope.md:25 "entered only on Stripe's page"; specification.md:64 the same; tests.md:26 "Stripe's page | Press back"; :23 "on Stripe's page". The form is embedded (S/f-032/specification.md:39).
- Which side is right: shared-f-032. Technical.
- Smallest correction: scope "entered only on Stripe's page." → "entered only in Stripe's embedded payment form."; specification "Card and bank details only on Stripe's page;" → "Card and bank details only in Stripe's embedded form;"; tests "| Stripe's page | Press back |" → "| Payment form shown on `/checkout` | Press back |"; "amount on Stripe's page equals" → "amount in Stripe's payment form equals"

### f-061: each Pay is counted twice on one rate-limit key
- Kind: contradiction
- Severity: low
- Evidence: E/f-061/specification.md:28 `check_rate("checkout:"+IP hash, 20, 1 hour)`, then calls `start_order_checkout`, which counts the same key (S/f-040/specification.md:78). The limit is really 10, against f-061-AT-16 (21st attempt).
- Which side is right: 20 attempts (both texts). Technical.
- Smallest correction (E/f-061/specification.md): "`check_rate(\"checkout:\"+IP hash, 20, 1 hour)`" → "`check_rate(\"place_checkout:\"+IP hash, 20, 1 hour)`"

### f-005-a schema: "nightly" task against an hourly one
- Kind: contradiction
- Severity: low
- Evidence: E/f-005-a/schema.md:11 "written by a nightly task"; S/f-005/specification.md 1.1 and scope rule 2: every hour; f-005-a rule 1 uses that task.
- Which side is right: f-005. Technical.
- Smallest correction: "written by a nightly task for the dashboard and reports (f-040)." → "written by f-005's hourly summary task for the dashboard and reports (f-040)."

### f-063: returned stock is referenced by the return line, not the return
- Kind: broken-reference
- Severity: low
- Evidence: E/f-063/specification.md:24 `move_stock(..., "returned", return_item)`; S/f-039/schema.md:62 the column is `return_id` link → returns; S/f-039/specification.md 1.3 step 3 "with the return".
- Which side is right: f-039. Technical.
- Smallest correction: "\"returned\", return_item)" → "\"returned\", return)"

### f-063: return photos have no allowed `files.kind`
- Kind: missing
- Severity: low
- Evidence: E/f-063/schema.md `photo_file_ids` links → files; [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md):60 `kind` is "`image` / `brief` / `delivery` / `download`".
- Which side is right: a value is needed (additive before build). Technical.
- Smallest correction: authoritative-schema "`image` / `brief` / `delivery` / `download` |" → "`image` / `brief` / `delivery` / `download` / `return` |"; E/f-063/specification.md "5 MB each, images only)" → "5 MB each, images only; `files` rows of `kind` `return`)"

### f-063: f-025 has no way to register a "portal action"
- Kind: broken-reference
- Severity: low
- Evidence: E/f-063/specification.md:14 "registers with f-025 the portal action \"Return items\""; S/f-025/specification.md:22 offers only `register_portal_section`; S/f-040 My Orders has no hook for it.
- Which side is right: f-025. Technical.
- Smallest correction: "f-063 registers with f-025 the portal action \"Return items\" on a delivered order (f-040 My Orders)." → "f-063 registers with f-025 `register_portal_section(\"returns\", …)` the customer's returns and, for each delivered order, \"Return items\"."

### f-064: free delivery "options it names" has no column
- Kind: broken-reference
- Severity: low
- Evidence: E/f-064/specification.md:27 "for the zones and options it names, or all"; schema.md:22 only `zone_ids`; f-065 specification 1.2 step 4 names zones only.
- Which side is right: schema and f-065. Technical.
- Smallest correction: "for the zones and options it names, or all." → "for the zones it names (`zone_ids`), or all."

### f-064: discount codes entered at checkout escape the guessing limit
- Kind: missing
- Severity: low
- Evidence: E/f-064/specification.md:48 only `check_code` is limited, "so codes cannot be guessed"; E/f-061/specification.md:20 prices each code entry at checkout and :42 `checkout_quote` lists the error `rate_limited` but states no limit.
- Which side is right: f-064. Technical.
- Smallest correction: "`check_code` counts against f-009" → "`check_code`, and every f-061 `checkout_quote` that carries a new code, counts against f-009"

### f-067 / shared-f-038: `item_type` for a gift card product is not allowed
- Kind: contradiction
- Severity: low
- Evidence: S/f-038/schema.md:20 "From `kind`: `physical` / `digital`"; S/f-038/scope.md:24 item type comes from kind; S/f-032/schema.md:88 and S/f-040/schema.md:98 use `gift_card`, which f-035 relies on.
- Which side is right: `gift_card` (accounts depend on it). Technical.
- Smallest correction (S/f-038/schema.md): "From `kind`: `physical` / `digital` (f-033)" → "From `kind`: `physical` / `digital` (f-033); `gift_card` in Mybizz-Ecom"

### f-068: wrong step number for f-061
- Kind: broken-reference
- Severity: low
- Evidence: E/f-068/specification.md:35 "(f-061 specification 1.2 step 9)"; the agreements are f-061 1.1 step 9 (1.2 has 4 steps).
- Which side is right: f-061. Technical.
- Smallest correction: "(f-061 specification 1.2 step 9)" → "(f-061 specification 1.1 step 9)"

### f-068: suggested clause promises a keeping time the collection email does not state
- Kind: wrong
- Severity: low
- Evidence: E/f-068/specification.md:150 "We keep orders for collection for the time stated in that email."; S/f-041/specification.md:15 the email carries the address and `collection_instructions` only; f-068 rule 3 "never states a figure the system does not apply".
- Which side is right: f-041. Technical.
- Smallest correction: "We keep orders for collection for the time stated in that email." → "The email says where and how to collect your order."

### f-069: `set_homepage_layout` has a different error name from f-027's
- Kind: contradiction
- Severity: low
- Evidence: E/f-069/specification.md:40 error `invalid_layout`; S/f-027/specification.md:59 the same function returns `invalid`.
- Which side is right: f-027 (owner of the function). Technical.
- Smallest correction: "`invalid_layout` |" → "`invalid` |"

## Files read

Every file present among readme, scope, specification, schema and tests was read in full.

| Folder | Result |
|---|---|
| mb-4-ecom-f-005-a (no specification) | 2 findings |
| mb-4-ecom-f-024-a (no specification) | clean |
| mb-4-ecom-f-059 | 1 |
| mb-4-ecom-f-060 | 3 |
| mb-4-ecom-f-061 (no schema) | 4 |
| mb-4-ecom-f-062 (no schema) | 3 |
| mb-4-ecom-f-063 | 6 |
| mb-4-ecom-f-064 | 4 |
| mb-4-ecom-f-065 | clean |
| mb-4-ecom-f-066 | clean |
| mb-4-ecom-f-067 | 4 |
| mb-4-ecom-f-068 (no schema) | 2 |
| mb-4-ecom-f-069 (no schema) | 1 |

Total: 30. A finding spanning two folders is counted once, in one row.

Also read in full:
- Standards and suite documents: docstd-feature-scoping, docstd-feature-organisation, mybizz-feature-register, mybizz-suite-decisions, mybizz-suite-design, authoritative-schema, base/tables.txt, stripe-reference.
- Shared specification: f-005, f-008, f-015, f-016, f-018, f-019, f-021, f-024, f-025, f-026, f-027, f-032, f-033, f-034, f-035, f-037, f-038, f-039, f-040, f-041, f-042.
- Shared scope: f-005, f-019, f-024, f-026, f-032, f-034, f-037, f-038, f-040, f-042.
- Shared schema: f-004, f-005, f-016, f-024, f-027, f-032, f-034, f-038, f-039, f-040, f-042.
