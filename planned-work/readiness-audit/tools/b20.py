# Step 3, Mybizz-Ecom group: findings j (features) and k (documents), confirmed 2026-12-24
from ed import *
E=PL('mb-4-ecom'); F=E+'features/mb-4-ecom-'; D=E+'docs-local/mb-4-ecom-'
def S(n,f): return f'{SF}f-{n}/{f}.md'
e=[]
def a(p,o,n): e.append((p,o,n))
# guest never gets segment or member prices
a(S('040','specification'),"from f-034 `price_in(item, order.currency, country, order.contact, quantity)`","from f-034 `price_in(item, order.currency, country, contact, quantity)` (`contact`: the order's contact on an order a team member builds; on an online order the signed-in customer, or empty for a guest, so a typed email never unlocks a segment or member price)")
a(F+'f-060/specification.md',"for each line f-034 `price_in(variant, cart.currency, country, contact, quantity)`, giving `unit_price`","for each line f-034 `price_in(variant, cart.currency, country, contact, quantity)` (`contact`: the signed-in customer only, never a contact found by email), giving `unit_price`")
# gift card details reach the order
a(F+'f-060/schema.md',"Unique within the cart |","Unique within the cart, except gift card lines |")
a(F+'f-060/schema.md',"| `quantity` | number | 1 to 999 |\n","| `quantity` | number | 1 to 999; 1 for a gift card line |\n| `gift_details` | simpleObject | Gift card line only: recipient name and email, message, sending date (f-067) |\n")
a(F+'f-060/specification.md',"`add_to_cart(cart_token, variant, quantity)` creates","`add_to_cart(cart_token, variant, quantity, gift_details)` (`gift_details` for a gift card only; each gift card makes its own line) creates")
a(F+'f-060/specification.md',"`check_rate(\"cart:\"+IP hash, 120, 1 hour)` (f-009).","`check_rate(\"cart:\"+IP hash, 120, 1 hour)` (f-009). Each add also adds one to the product's `product_performance.add_to_cart_count` for the day (`mb-4-ecom-f-005-a` rule 3).")
a(F+'f-060/specification.md',"| Public (cart cookie) | Token, variant, quantity |","| Public (cart cookie) | Token, variant, quantity, gift details |")
a(S('040','schema'),"| `download_token_hash` | string | SHA-256 of the line's download token (f-041) |\n","| `download_token_hash` | string | SHA-256 of the line's download token (f-041) |\n| `gift_details` | simpleObject | Mybizz-Ecom gift card line: recipient name and email, message, sending date (f-067) |\n")
a(S('040','specification'),"and the gift-card amount; the rules from 1.1 step 3 on apply unchanged.","the gift-card amount and each gift card line's `gift_details`; the rules from 1.1 step 3 on apply unchanged.")
a(F+'f-067/specification.md',"in the order's currency, with an `issued` transaction","in the order's currency, with the recipient, message and sending date of the line's `gift_details` (f-040 `order_items`), and an `issued` transaction")
# gift card code made when sent
a(F+'f-067/specification.md',"only its SHA-256 hash and last four characters are stored.","the code is made only when the card's email is sent, and only its SHA-256 hash and last four characters are stored.")
a(F+'f-067/schema.md',"| SHA-256 of the code; unique |","| SHA-256 of the code; unique; empty until the card's email is sent |")
a(F+'f-067/schema.md',"| Shown to team members |","| Shown to team members; empty until the card's email is sent |")
# no double credit on cancellation
a(F+'f-067/specification.md',"`on_released` sets it `released`.","`on_released` sets a `held` transaction `released`; a `done` one stays, and the cancellation's refund returns the money through `refund_fn` (step 4).")
# abandoned cart link and stop
a(F+'f-060/schema.md',"| `restore_token_hash` | string | SHA-256 of the restore link's token |\n","| `restore_token_hash` | string | SHA-256 of the restore link's token |\n| `restore_token` | string | The restore link's random token (specification 1.3) |\n")
a(F+'f-060/specification.md',"carries a random token stored only as `restore_token_hash`, valid while","carries a random token kept in `carts.restore_token`, so that every reminder carries the same link, and looked up by `restore_token_hash`; it is valid while")
a(F+'f-060/specification.md',"The link is offered to f-019 as the merge field `{cart_link}`.","f-060 registers it with f-019 `register_merge_field(\"cart_link\", \"cart_abandoned\", fn)`; `fn(contact_id, cart_id)` returns the link.")
a(F+'f-060/specification.md',"f-060 registers `cart_abandoned` with f-021 `register_event` (fields `subtotal`, `currency`, `line_count`).","f-060 registers `cart_abandoned` with f-021 `register_event` (fields `subtotal`, `currency`, `line_count`), and `cart_recovered`.")
a(F+'f-060/specification.md',"`cart_abandoned` fires once per cart.","`cart_abandoned` fires once per cart. `cart_recovered` is the reminder sequence's exit event: f-060 registers with f-040 `register_order_adjustment(\"cart_recovery\", …)`, whose `on_placed(order)` fires it for the contact of every `online` order placed, so no reminder follows a purchase.")
a(S('019','specification'),"the merge fields are `{first_name}` and `{business_name}`;","the merge fields are `{first_name}`, `{business_name}` and, in a sequence, any field a feature registers for its trigger event;")
a(S('019','specification'),"| `on_event` | f-021 `fire_event` |","| `register_merge_field(name, event, fn)` | Features, at start-up | Offers a merge field to sequences triggered by `event`; `fn(contact_id, occurrence_id)` gives its value at each send |\n| `on_event` | f-021 `fire_event` |")
a(S('019','scope'),"with merge fields for the contact's first name and the business name,","with merge fields for the contact's first name and the business name and, in a sequence, any link the product offers for its trigger event (the abandoned cart's restore link),")
a(F+'f-060/specification.md',"Server-only: `cart_lines_for_order`,","Server-only: `set_cart_email(cart, email)` (called by f-061 `checkout_quote`), `cart_lines_for_order`,")
# embedded checkout
a(F+'f-061/specification.md',"and returns the Checkout address.","and returns the embedded Checkout Session, which the page mounts (f-032 specification 1.3 step 1).")
a(F+'f-061/specification.md',"Checkout address or placed order","Checkout Session to mount, or placed order")
a(F+'f-061/specification.md',"Stripe returns the shopper to `/checkout/done/{order_token}`","Stripe returns the shopper to `/checkout/done/{order_token}` (the order's id signed by the server, so no column stores it)")
a(F+'f-061/specification.md',"Card and bank details only on Stripe's page;","Card and bank details only in Stripe's embedded form;")
a(F+'f-061/specification.md',"`check_rate(\"checkout:\"+IP hash, 20, 1 hour)`","`check_rate(\"place_checkout:\"+IP hash, 20, 1 hour)`")
a(F+'f-061/scope.md',"entered only on Stripe's page.","entered only in Stripe's embedded payment form.")
a(F+'f-061/tests.md',"| Stripe's page | Press back |","| Payment form shown on `/checkout` | Press back |")
a(F+'f-061/tests.md',"amount on Stripe's page equals","amount in Stripe's payment form equals")
# storefront filter and selector
a(F+'f-062/specification.md',"read from f-034 `storefront_prices` for that currency and display (so the filter matches the shown prices).","from f-034 `price_in` for that currency and display, so price lists (f-059) and public sales (f-064) are included and the filter matches the shown prices.")
a(F+'f-062/specification.md',"| `storefront_prices` (f-034) | Price filter and sort |","| Prices (f-034 `price_in`) | Price filter and sort |")
a(F+'f-062/specification.md',"and, when the storefront currency mode is customer-region, the country selector","and the country selector")
# returns
P=F+'f-063/specification.md'
a(P,"f-063 registers with f-025 the portal action \"Return items\" on a delivered order (f-040 My Orders).","f-063 registers with f-025 `register_portal_section(\"returns\", …)` the customer's returns and, for each delivered order, \"Return items\".")
a(P,"5 MB each, images only)","5 MB each, images only; `files` rows of `kind` `return`)")
a(P,"and emails the return instructions.","takes the default stock location (`selling_settings.default_stock_location_id`, else the only location) as the return location, buys the label as step 5 sets out when the business pays the return postage, and emails the return instructions.")
a(P,"resolution `refund` or `replacement` (a cancellation is always `refund`","resolution `refund`, `replacement` or `repair` (a cancellation is always `refund`")
a(P,"\"returned\", return_item)","\"returned\", return)")
a(P,"`close_return(return, amount, refund_delivery, deduction, deduction_reason)`","`close_return(return, resolution, amount, refund_delivery, deduction, deduction_reason, no_remedy_reason)`")
a(G+'docs-platform/authoritative-schema.md',"`image` / `brief` / `delivery` / `download`","`image` / `brief` / `delivery` / `download` / `return`")
a(S('037','specification'),"| Name, email, reference | Withdrawal |","| Name, email, reference, lines (empty: all) | Withdrawal |")
# discounts and price rules
a(S('034','specification'),"When a product feature has registered a price rule with `register_price_rule(fn)` and `fn(item, contact, quantity)` returns a system price below the item's own","When product features have registered price rules with `register_price_rule(fn)` and the lowest system price any `fn(item, contact, quantity)` returns is below the item's own")
a(F+'f-064/schema.md',"| `zone_ids` | links → sales_zones | For `free_shipping`: the zones it applies to; empty: all |\n","| `zone_ids` | links → sales_zones | For `free_shipping`: the zones it applies to; empty: all |\n| `shipping_option_ids` | links → shipping_options | For `free_shipping`: the delivery options it applies to; empty: all |\n")
a(F+'f-064/specification.md',"`check_code` counts against f-009","`check_code`, and every f-061 `checkout_quote` that carries a newly entered code, counts against f-009")
# product figures
a(F+'f-005-a/scope.md',"are counted on the instance's own pages;","are counted on the instance's own pages (views from f-027 `page_views` for the product's route; cart additions by f-060 `add_to_cart`, kept by the summary function);")
a(F+'f-005-a/schema.md',"written by a nightly task","written by f-005's hourly summary task")
# other low findings
a(S('040','specification'),"`completed` is set by `complete_if_done(order)`, called whenever","`completed` is set by `complete_if_done(order)`, called at placing and whenever")
a(S('038','schema'),"From `kind`: `physical` / `digital` (f-033)","From `kind`: `physical` / `digital` (f-033); `gift_card` in Mybizz-Ecom")
a(F+'f-068/specification.md',"(f-061 specification 1.2 step 9)","(f-061 specification 1.1 step 9)")
a(F+'f-069/specification.md',"| Page sections | `invalid_layout` |","| Page sections | `invalid` |")
# lifecycles document
L=D+'commerce-lifecycles.md'
a(L,"- **At placing**, in the same transaction: discount redemptions are recorded and `used_count` raised; gift-card amounts are taken.\n- **At cancellation**: discount redemptions are reversed and `used_count` lowered.\n","- **At drafting**, each discount used is held as a `discount_redemptions` row and the gift-card amount is held (`mb-4-ecom-f-064` specification 1.3, `mb-4-ecom-f-067` specification 1.2).\n- **At placing**, in the same transaction, each redemption is set `applied` and the gift-card amount is taken.\n- **When the draft is discarded or expires, or the order is cancelled**, the redemptions and a gift-card amount still held are set `released`, and a taken gift-card amount is refunded to the card; a discount's uses are counted from its `held` and `applied` rows.\n")
a(L,"`preparing`, `shipped`, `delivered` or `cancelled`","`preparing`, `shipped`, `delivered`, `cancelled` or `lost`")
a(L,"collections move `preparing`, `ready`, `collected`;","collections move `preparing`, `ready`, `collected`, or `cancelled` while not collected;")
a(L,"and placed when the payment succeeds or when gift cards cover the whole total.","and placed when the payment succeeds, when gift cards cover the whole total, or at once for Pay on invoice (specification 1.2 step 5).")
a(L,"**Fulfilment status** is worked out from the order's shipments every time a shipment changes; `delivered` when every shipment is delivered or collected.","**Fulfilment status** is worked out from the order's shipments and handovers every time one changes: `delivered` when every physical line has been delivered, `handed_over` when every physical line has been taken at the counter or on collection (f-040 schema).")
a(L,"A product is deleted only when the product has never been in a cart or an order. Otherwise the product is archived.","A product is deleted only when no variant of the product is on an order (f-038 rule 6). Otherwise the product is archived.")
a(L,"writes the `activity_log` entry, all inside one Data Tables transaction.","writes the `activity_log` entry (a cart transition made by the shopper is not logged, `mb-4-ecom-f-060` specification 1.4), all inside one Data Tables transaction.")
a(L,"A record in a terminal state is never changed again, except where a lifecycle names an exception.","The status of a record in a terminal state never changes again, except where a lifecycle names an exception.")
a(L,"A payment is `succeeded` only when","A card payment is `succeeded` only when")
a(L,"and a lost or accepted dispute is a chargeback with a Credit Note.","money taken by a dispute is a `chargeback` payment, reversed if the dispute is won, and a lost or accepted dispute issues a Credit Note.")
# architecture reference and explainer
R=D+'architecture-reference.md'; X=D+'architecture-explainer.md'
a(R,"Product images and digital files are served from the client's R2 bucket, outside the container.","Digital files are served from the client's R2 bucket, outside the container; product images are held and served by the client instance (f-029).")
a(X,"Product images, digital files, raw provider messages and backups are kept in the client's own Cloudflare R2 storage, in a Cloudflare account set up for that client. When a client leaves Mybizz, all its data is written there and the account is handed to the client.","Digital files, raw provider messages and backups are kept in the client's own Cloudflare R2 storage, in a Cloudflare account in the client's own name; product images are held in the client instance. When a client leaves Mybizz, its data is written to that storage, except the product images, whose originals the client already holds, and Mybizz leaves the client's account.")
a(D+'feature-list.md',"| Files and R2 storage (f-008) | Product images and digital product files |","| Files and R2 storage (f-008, f-029) | Digital product files in the client's R2 storage; product images in the media library (f-029) |")
a(R,"| Commerce timed changes (`mb-4-ecom-commerce-lifecycles.md`): stock holds released at expiry (`release_expired_stock_holds`, f-039 specification 1.2), carts marked abandoned with the one recovery email, carts expired after 30 days, gift cards expired | Every 5 minutes | f-039, f-060, f-067 |\n","| Stock holds: `release_expired_stock_holds` releases each hold past its checkout's expiry (f-039 specification 1.2) | Every 5 minutes | f-039 |\n| Abandoned carts: `find_abandoned_carts` fires `cart_abandoned` once per cart (f-060 specification 1.3) | Every 15 minutes | f-060 |\n| Cart expiry: `expire_carts` expires carts unchanged for 30 days | Hourly | f-060 |\n")
a(R,"designed as explicit state machines in `mb-4-ecom-commerce-lifecycles.md`.","explicit state machines, set out in `mb-4-ecom-commerce-lifecycles.md` and, for the cart and the return, in the f-060 and f-063 folders.")
a(X,"moves through fixed states, set out in `mb-4-ecom-commerce-lifecycles.md`.","moves through fixed states, set out in `mb-4-ecom-commerce-lifecycles.md` or in the record's feature folder.")
a(R,"are never deleted; the row's status changes. A product, variant or discount that has been sold or used is archived, never deleted.","are never deleted, apart from a line removed from a draft order and sample rows cleared under f-015; a change of state is a change of status. A product or variant that has been sold is archived, never deleted; a discount that has been used is never deleted, and is ended to stop it.")
a(R,"Each client database user holds at most 3 database connections,","Each standard client database user holds at most 3 database connections (10 for Enterprise),")
a(R,"(load, errors, order volume, storage)","(release, errors, running tasks, database size, last team sign-in and daily usage figures, f-012)")
a(R,"No common table links to an Ecom table.","No common table links to an Ecom table, except `stock_movements.return_id` (f-039).")
apply(e)
