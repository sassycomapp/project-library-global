---
title: "readiness-audit-findings-k-ecom-docs"
updated: "2026-12-24"
doc-id: "mb-f83e8244"
type: record
aliases: ["mb-f83e8244"]
---
# K — Mybizz-Ecom documents audit

Short names used below:
- LIB = /mnt/c/dev/dev-mb-4-ecom/mb-4-ecom-project-library
- LC = LIB/docs-local/mb-4-ecom-commerce-lifecycles.md
- REF = LIB/docs-local/mb-4-ecom-architecture-reference.md
- EXP = LIB/docs-local/mb-4-ecom-architecture-explainer.md
- FL = LIB/docs-local/mb-4-ecom-feature-list.md
- SF = /mnt/c/dev/project-library-global/shared-features
- F = LIB/features

High 3, medium 4, low 11.

---

### LC §4 — order rules name a column that does not exist and record discount uses at the wrong moment
- Kind: contradiction
- Severity: high
- Evidence: LC:51-52 "**At placing**, in the same transaction: discount redemptions are recorded and `used_count` raised; gift-card amounts are taken." / "**At cancellation**: discount redemptions are reversed and `used_count` lowered." Against F/mb-4-ecom-f-064/schema.md:10-53 (no `used_count` column in `discounts` or `discount_redemptions`); F/mb-4-ecom-f-064/specification.md:34-37 (`on_drafted` adds a redemption `held`; `on_placed` sets `applied`; `on_released` sets `released`; "Usage counts are the `held` and `applied` rows, worked out when needed"); F/mb-4-ecom-f-067/specification.md:25-27 (`spent` transaction `held` at drafting, `done` at placing, `released`).
- Which side is right, and why: technical. The feature folders are the build specification and the schema has no `used_count`. f-064 specification states that it follows these lifecycle rules, so the two must agree.
- Smallest correction:
  old:
  ```
  - **At placing**, in the same transaction: discount redemptions are recorded and `used_count` raised; gift-card amounts are taken.
  - **At cancellation**: discount redemptions are reversed and `used_count` lowered.
  ```
  new:
  ```
  - **At drafting**, each discount used is held as a `discount_redemptions` row and the gift-card amount is held (`mb-4-ecom-f-064` specification 1.3, `mb-4-ecom-f-067` specification 1.2).
  - **At placing**, in the same transaction, each redemption is set `applied` and the gift-card amount is taken.
  - **When the draft is discarded or expires, or the order is cancelled**, the redemptions and the gift-card amount are set `released`; a discount's uses are counted from its `held` and `applied` rows.
  ```

### REF, EXP, FL — product images are said to be kept in the client's R2 storage
- Kind: contradiction
- Severity: high
- Evidence: REF:84 "Product images and digital files are served from the client's R2 bucket, outside the container." EXP:32 "Product images, digital files, raw provider messages and backups are kept in the client's own Cloudflare R2 storage, in a Cloudflare account set up for that client. When a client leaves Mybizz, all its data is written there and the account is handed to the client." FL:52 "| Files and R2 storage (f-008) | Product images and digital product files |". Against SF/shared-f-029/scope.md:17 "Media library images are not copied to the client's Cloudflare storage, neither in the nightly copies nor in the exit export (f-008); the database's own backups hold them."; SF/shared-f-029/specification.md:26 "Images are served from the instance"; SF/shared-f-008/specification.md:41; SF/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md:26 (account "in the client's own name") and :31 "Nothing is transferred: the account and the bucket were always the client's."
- Which side is right, and why: f-029, f-008, the ADR and suite decision 33. EXP:32 is also wrong about the account: it is the client's from the start and is never handed over.
- Smallest correction:
  - REF old: `Product images and digital files are served from the client's R2 bucket, outside the container.`
    new: `Digital files are served from the client's R2 bucket, outside the container; product images are held and served by the client instance (f-029).`
  - EXP old: `Product images, digital files, raw provider messages and backups are kept in the client's own Cloudflare R2 storage, in a Cloudflare account set up for that client. When a client leaves Mybizz, all its data is written there and the account is handed to the client.`
    new: `Digital files, raw provider messages and backups are kept in the client's own Cloudflare R2 storage, in a Cloudflare account in the client's own name; product images are held in the client instance. When a client leaves Mybizz, its data is written to that storage, except the product images, whose originals the client already holds, and Mybizz leaves the client's account.`
  - FL old: `| Files and R2 storage (f-008) | Product images and digital product files |`
    new: `| Files and R2 storage (f-008, f-029) | Digital product files in the client's R2 storage; product images in the media library (f-029) |`

### REF §11 — the scheduled task makes gift cards expire and gives the cart tasks the wrong times
- Kind: contradiction
- Severity: high
- Evidence: REF:125 "Commerce timed changes (...): stock holds released at expiry (...), carts marked abandoned with the one recovery email, carts expired after 30 days, gift cards expired | Every 5 minutes | f-039, f-060, f-067". Against F/mb-4-ecom-f-067/scope.md:21 "A gift card never expires (decision 38)."; F/mb-4-ecom-f-060/specification.md:19 "`expire_carts` (hourly)", :30 "`find_abandoned_carts` runs every 15 minutes".
- Which side is right, and why: decision 38 and the feature folders. REF is the declared build standard, so a builder would build a gift-card expiry. (This is not the known "incomplete task list" item: the row states wrong behaviour.)
- Smallest correction:
  old: `| Commerce timed changes (`mb-4-ecom-commerce-lifecycles.md`): stock holds released at expiry (`release_expired_stock_holds`, f-039 specification 1.2), carts marked abandoned with the one recovery email, carts expired after 30 days, gift cards expired | Every 5 minutes | f-039, f-060, f-067 |`
  new:
  ```
  | Stock holds: `release_expired_stock_holds` releases each stock hold past its checkout's expiry | Every 5 minutes | f-039 |
  | Abandoned carts: `find_abandoned_carts` fires `cart_abandoned` once per cart (f-060 specification 1.3) | Every 15 minutes | f-060 |
  | Cart expiry: `expire_carts` expires carts unchanged for 30 days | Hourly | f-060 |
  ```

### LC §6 — shipment and collection statuses are missing
- Kind: missing
- Severity: medium
- Evidence: LC:65 "a shipment moves `preparing`, `shipped`, `delivered` or `cancelled`"; LC:67 "collections move `preparing`, `ready`, `collected`"; LC:20 "A transition that is not listed is refused". Against SF/shared-f-042/scope.md:22 and schema.md:33 (also `lost`; specification.md:25 `mark_lost`); SF/shared-f-041/scope.md:20 and schema.md:17 (also `cancelled`).
- Which side is right, and why: technical; the shared features define the statuses.
- Smallest correction:
  - old: `` `preparing`, `shipped`, `delivered` or `cancelled` `` → new: `` `preparing`, `shipped`, `delivered`, `cancelled` or `lost` ``
  - old: `` collections move `preparing`, `ready`, `collected`; `` → new: `` collections move `preparing`, `ready`, `collected`, or `cancelled` while not collected; ``

### LC §4 — Pay on invoice is left out of when an order is placed
- Kind: missing
- Severity: medium
- Evidence: LC:50 "placed when the payment succeeds or when gift cards cover the whole total." Against SF/shared-f-040/specification.md:26 "may choose Pay on invoice instead of Checkout: no payment is opened, the order is placed at once".
- Which side is right, and why: f-040 (the owning specification; LC:50 itself points to it).
- Smallest correction:
  old: `and placed when the payment succeeds or when gift cards cover the whole total.`
  new: `and placed when the payment succeeds, when gift cards cover the whole total, or at once for Pay on invoice (specification 1.2 step 5).`

### LC §4 — the fulfilment status rule is wrong
- Kind: contradiction
- Severity: medium
- Evidence: LC:53 "**Fulfilment status** is worked out from the order's shipments every time a shipment changes; `delivered` when every shipment is delivered or collected." Against SF/shared-f-040/schema.md:57 "`delivered` / `handed_over` (every physical line taken by the customer at the counter or on collection) / `not_required`".
- Which side is right, and why: f-040 schema. Collected lines give `handed_over`, not `delivered`, and delivered shipments do not mean that every line has left.
- Smallest correction:
  old: `**Fulfilment status** is worked out from the order's shipments every time a shipment changes; `delivered` when every shipment is delivered or collected.`
  new: `**Fulfilment status** is worked out from the order's shipments and handovers every time one changes: `delivered` when every physical line has been delivered, `handed_over` when every physical line has been taken at the counter or on collection (f-040 schema).`

### FL — promises emails for tracking updates that no design sends
- Kind: wrong
- Severity: medium
- Evidence: FL:27 "tracking updates arrive automatically, are emailed to the customer and show in the customer portal". Against SF/shared-f-042/scope.md:23 (marking shipped "emails the customer the tracking link"); specification.md:23 (the shipping email is queued at `mark_shipped`); specification.md:30 (later tracking events update the status and the portal; no email).
- Which side is right, and why: f-042 rules and specification, and suite design 5.7 point 2 ("the customer receives the tracking link by email").
- Smallest correction:
  old: `tracking updates arrive automatically, are emailed to the customer and show in the customer portal;`
  new: `the customer is emailed the tracking link, and tracking updates arrive automatically and show in the customer portal;`

### LC §1 — product deletion rule differs from f-038
- Kind: contradiction
- Severity: low
- Evidence: LC:36 "A product is deleted only when the product has never been in a cart or an order." Against SF/shared-f-038/specification.md:19 "`delete_product` is refused `on_orders` once any order line holds a variant, and otherwise removes the product"; scope.md:26.
- Which side is right, and why: f-038; the shared catalogue has no cart check.
- Smallest correction:
  old: `A product is deleted only when the product has never been in a cart or an order. Otherwise the product is archived.`
  new: `A product is deleted only when no variant of the product is on an order (f-038 rule 6). Otherwise the product is archived.`

### LC — every transition is said to be logged, but shopper cart transitions are not
- Kind: contradiction
- Severity: low
- Evidence: LC:20 "applies the change and writes the `activity_log` entry". Against F/mb-4-ecom-f-060/specification.md:36 "writing `activity_log` (f-001) only for transitions made by a team member; shopper transitions are not audited."
- Which side is right, and why: technical; f-060 states the specific rule.
- Smallest correction:
  old: `writes the `activity_log` entry, all inside one Data Tables transaction.`
  new: `writes the `activity_log` entry (a cart transition made by the shopper is not logged, `mb-4-ecom-f-060` specification 1.4), all inside one Data Tables transaction.`

### LC — "a terminal record is never changed" forbids refunds on completed orders
- Kind: contradiction
- Severity: low
- Evidence: LC:21 "A record in a terminal state is never changed again, except where a lifecycle names an exception." Against SF/shared-f-040/specification.md:53 "completed — refund, resend" (refunds change `payment_status` and `refunded_total`). No exception is named.
- Which side is right, and why: f-040.
- Smallest correction:
  old: `A record in a terminal state is never changed again, except where a lifecycle names an exception.`
  new: `The status of a record in a terminal state never changes again, except where a lifecycle names an exception.`

### LC — only a webhook is said to make a payment succeed
- Kind: contradiction
- Severity: low
- Evidence: LC:22 "A payment is `succeeded` only when the payment provider's signed webhook says so". Against SF/shared-f-040/specification.md:97 "An order is paid only on Stripe's signed webhook or a team member's recorded payment"; SF/shared-f-032/schema.md:149 (`bank_transfer`, `cash`, `voucher`).
- Which side is right, and why: the shared features and suite design 5.1 point 2.
- Smallest correction:
  old: `A payment is `succeeded` only when`
  new: `A card payment is `succeeded` only when`

### LC §10 — the chargeback is placed at the wrong point of a dispute
- Kind: contradiction
- Severity: low
- Evidence: LC:73 "a lost or accepted dispute is a chargeback with a Credit Note." Against SF/shared-f-036/scope.md:24 "Money taken by a dispute is a `chargeback` payment ...; money returned on a win is a `chargeback_reversal`" and :25 "A lost or accepted dispute issues a Credit Note".
- Which side is right, and why: f-036.
- Smallest correction:
  old: `and a lost or accepted dispute is a chargeback with a Credit Note.`
  new: `money taken by a dispute is a `chargeback` payment, reversed if the dispute is won, and a lost or accepted dispute issues a Credit Note.`

### REF, EXP — cart and return lifecycles are said to be in the lifecycles document
- Kind: broken-reference
- Severity: low
- Evidence: REF:68 "Lifecycles (cart, order, payment, shipment, return, dispute) are designed as explicit state machines in `mb-4-ecom-commerce-lifecycles.md`." EXP:28 says the same. LC:8 "The lifecycles of the cart, return, discount, price list, gift card and product feed are in those features' folders."
- Which side is right, and why: LC; it holds no cart or return section.
- Smallest correction:
  - REF old: `Lifecycles (cart, order, payment, shipment, return, dispute) are designed as explicit state machines in `mb-4-ecom-commerce-lifecycles.md`.`
    new: `Lifecycles (cart, order, payment, shipment, return, dispute) are explicit state machines, set out in `mb-4-ecom-commerce-lifecycles.md` and, for the cart and the return, in the f-060 and f-063 folders.`
  - EXP old: `moves through fixed states, set out in `mb-4-ecom-commerce-lifecycles.md`.`
    new: `moves through fixed states, set out in `mb-4-ecom-commerce-lifecycles.md` or in the record's feature folder.`

### REF §12 — "never deleted" rule cannot be built as written
- Kind: contradiction
- Severity: low
- Evidence: REF:139 "Rows of `sales_orders`, `order_items`, ... are never deleted; the row's status changes. A product, variant or discount that has been sold or used is archived, never deleted." Against SF/shared-f-040/specification.md:67 (`remove_line`; `order_items` has no status column, schema.md:95-121); SF/shared-f-015/specification.md:46 (Clear sample data "deletes every recorded row"); F/mb-4-ecom-f-064/schema.md:34 (discount `status` is `draft` / `active` / `ended`; there is no `archived`), specification.md:16.
- Which side is right, and why: technical; the schemas and specifications.
- Smallest correction:
  - old: `are never deleted; the row's status changes.` → new: `are never deleted, apart from a line removed from a draft order and sample rows cleared under f-015; a change of state is a change of status.`
  - old: `A product, variant or discount that has been sold or used is archived, never deleted.` → new: `A product or variant that has been sold is archived, never deleted; a discount that has been used is ended, never deleted.`

### REF §3 — database connection limit leaves out Enterprise
- Kind: wrong
- Severity: low
- Evidence: REF:56 "Each client database user holds at most 3 database connections". Against [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md):28 "3; 10 for Enterprise".
- Which side is right, and why: the ADR.
- Smallest correction:
  old: `Each client database user holds at most 3 database connections,`
  new: `Each standard client database user holds at most 3 database connections (10 for Enterprise),`

### REF §6 — heartbeat contents differ from f-012
- Kind: contradiction
- Severity: low
- Evidence: REF:76 "(load, errors, order volume, storage)". Against SF/shared-f-012/specification.md:50-63 (release, schema fingerprint, errors, task failures, running tasks, database size, last team sign-in, waiting and dropped events, account state, registered daily usage figures; no load and no order volume).
- Which side is right, and why: f-012 owns the heartbeat.
- Smallest correction:
  old: `(load, errors, order volume, storage)`
  new: `(release, errors, running tasks, database size, last team sign-in and daily usage figures, f-012)`

### REF §12 — a common table does link to an Ecom table
- Kind: contradiction
- Severity: low
- Evidence: REF:134 "No common table links to an Ecom table." Against SF/shared-f-039/schema.md:62 "`return_id` | link → returns | For `returned` (Mybizz-Ecom returns)". The suite design, section 2 point 3, states the same rule as REF.
- Which side is right, and why: technical. The schema is the build specification (authoritative-schema drops a link column where its target table is not applied), so the document states the one exception.
- Smallest correction:
  old: `No common table links to an Ecom table.`
  new: `No common table links to an Ecom table, except `stock_movements.return_id` (f-039).`

### /mnt/c/dev/dev-mb-4-ecom/README.md — names two files that are not there
- Kind: broken-reference
- Severity: low
- Evidence: README.md:12-13 "a `register-local.md` in the docs repo"; :16-17 "see `mb4ecom-config.yaml` for the exact current state of every config item." Neither file was found: `mb4ecom-config.yaml` not at the project root, in the library root or in app1; `register-local.md` not in the library root or docs-local. (Only those places were tried; no folder listing was available.)
- Which side is right, and why: technical.
- Smallest correction:
  old:
  ```
  **Status: not commenced.** Real scaffolding exists (a `register-local.md` in the docs repo,
  real `client_code/`/`server_code/`/`theme/` folders in the code repo, a real `anvil.yaml`),
  but development has not started — the code repo contains only one real Python file.

  Once development begins, this project will follow the same configuration pattern as `mb-3-cs`
  — see `mb4ecom-config.yaml` for the exact current state of every config item.
  ```
  new:
  ```
  **Status: not commenced.** Project documents are in `mb-4-ecom-project-library`; the code
  repository `mb-4-ecom-app1` holds scaffolding only.
  ```

---

## Files read in full

Audited (count = findings that change that file; two findings change more than one file):

| File | Result |
|---|---|
| LIB/README.md | clean |
| LIB/AGENTS.md | clean |
| LC | 9 |
| REF | 7 |
| EXP | 2 |
| FL | 2 |
| LIB/docs-local/mb-4-ecom-concept.md | clean |
| LIB/docs/agents/domain.md | clean |
| LIB/docs/agents/issue-tracker.md | clean |
| LIB/docs/agents/triage-labels.md | clean |
| LIB/planned-work/enter-pdlf.md | clean |
| /mnt/c/dev/dev-mb-4-ecom/README.md | 1 |
| /mnt/c/dev/dev-mb-4-ecom/mb-4-ecom-app1/README.md (report only) | clean (stock Anvil text) |
| [[[data-mybizz-mgt:business/mybizz-ecom/mybizz-ecom-business-plan]]](C:/data-mybizz-mgt/business/mybizz-ecom/mybizz-ecom-business-plan.md) (features, prices, limits only) | clean |
| [[[data-mybizz-mgt:business/mybizz-ecom/mybizz-ecom-market-position]]](C:/data-mybizz-mgt/business/mybizz-ecom/mybizz-ecom-market-position.md) (features, prices, limits only) | clean |

Read as evidence only (not audited):
- Standards and intent: brief, docstd-feature-scoping, docstd-feature-organisation, feature register, suite design, suite decisions, authoritative-schema, base/tables.txt, adr-tiers-model, adr-fair-use-limits, adr-client-r2-storage-and-exit-handover.
- Project features: f-059, f-060, f-063 to f-067 (scope, specification, schema); f-061, f-062 (scope, specification); f-068, f-069, f-005-a, f-024-a (scope).
- Shared features: f-038 to f-042 (scope, specification, schema); f-005, f-008, f-016, f-029, f-033, f-036 (scope, specification); f-012, f-015, f-018, f-025 (specification); f-032 (scope, schema); f-011, f-013, f-015, f-018, f-019, f-024, f-025, f-026, f-034, f-035, f-037 (scope).
- Other: spec-client-app-and-deploy, spec-client-instance-hosting, scoping-operation, mb-3-cs-architecture-reference, projects-learnings.
