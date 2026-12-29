---
title: "spec-accounting-implementation"
doc-id: "mb-2f8dfea3"
updated: "2026-12-28"
type: specification
tags: ["payments", "database"]
aliases: ["mb-2f8dfea3"]
---
# Accounting Implementation (Specification)

**Scope:** Mybizz-wide. This is the development instruction for the accounting layer of App2, executed at runtime inside each App4 Client Instance. It implements the rules defined by the ten Financial ADRs in `adr-global/`. The statutory citations and justifications are in [[[default:docs-platform/statutory-justification-register]]](C:/dev/project-library-global/docs-platform/statutory-justification-register.md), and the phase sequencing and scope are in section 14 (Build Order). Where a ratified ADR and this specification differ, the ADR governs and this specification is corrected.

---

## 1. Normative Rules

1. The accounting layer holds no custom tax-rate table and no nexus or threshold table. Stripe Tax is the tax engine.
2. Stripe Payments and Stripe Checkout are the sole online gateway. Code paths, credentials, components, webhooks and configuration keys for any other online gateway are prohibited.
3. All server-side monetary arithmetic uses exact fixed-point decimal. Floating-point arithmetic on money is prohibited.
4. The accounting layer is common to every commercial project. It holds no foreign key into a vertical trade table.

---

## 2. Canonical Schema

### 2.1 One-Way Dependency Rule

Core financial tables reside in the common ledger layer and hold zero foreign keys pointing into vertical trade tables such as `bookings`, `sales_orders`, `work_orders`, `customer_packages`, `carts` and `gift_cards`. Vertical tables hold upward link arrays: `invoice_ids`, `payment_ids` and `credit_note_ids`. Every product sells on one order table, `sales_orders` (f-040); `work_orders` and `customer_packages` track what an order line gives and link to it.

### 2.2 Tables

#### `exchange_rates`

| Column | Type | Rule |
|---|---|---|
| `source` | text | `hmrc_monthly`, `boc_daily` or `ecb_daily` |
| `rate_date` | date | The publication date |
| `currency` | char(3) | ISO 4217 |
| `rate` | text | The exact published rate string |
| `fetched_at` | timestamp | UTC ingestion time |

Rows are immutable. A repeated ingestion of the same `(source, rate_date, currency)` does not duplicate a row.

#### `invoice`

| Column | Rule |
|---|---|
| `invoice_number` | Unique per App4 instance |
| `status` | `draft`, `sent`, `partially_paid`, `paid`, `overdue` or `cancelled` (drafts only) |
| `currency` | ISO 4217 customer currency |
| `subtotal_amount` | Minor-unit integer |
| `discount_amount` | Minor-unit integer |
| `tax_amount` | Minor-unit integer |
| `total_amount` | Minor-unit integer |
| `exchange_rate` | Exact published rate string, locked at issue |
| `exchange_rate_source` | The source used at issue |
| `system_amount` | Minor-unit integer in `system_currency` |
| `tax_amount_system` | Minor-unit integer in `system_currency` |
| `tax_calculation_id` | Stripe Tax calculation identifier |
| `tax_transaction_id` | Stripe Tax transaction identifier |
| `customer_tax_id` | Stripe-Tax-validated identifier, when present |
| `reverse_charge` | Boolean |
| `supply_date` | Date |
| `issued_at` | Timestamp, UTC |
| `due_date` | Date |
| `pdf_r2_key` | Private R2 object key |
| `einvoice_xml_r2_key` | Private R2 object key, when generated |

#### `invoice_items`

| Column | Rule |
|---|---|
| `invoice_id` | Reference to `invoice` |
| `line_type` | `service`, `goods`, `delivery` or `package` |
| `description` | Text |
| `quantity` | Exact decimal |
| `unit_price` | Minor-unit integer |
| `discount_amount` | Minor-unit integer |
| `tax_code` | Stripe tax code |
| `tax_rate` | Exact rate string |
| `tax_amount` | Minor-unit integer |
| `line_total` | Minor-unit integer |

#### `credit_notes`

| Column | Rule |
|---|---|
| `credit_note_number` | `CN-{YYYY}-{SEQ}` |
| `original_invoice_id` | Reference to the original `invoice` |
| `currency` | Copied from the original invoice |
| `subtotal_amount` | Minor-unit integer |
| `tax_amount` | Minor-unit integer |
| `total_amount` | Minor-unit integer |
| `exchange_rate` | Copied from the original invoice |
| `system_amount` | Minor-unit integer in `system_currency` |
| `tax_amount_system` | Minor-unit integer in `system_currency` |
| `tax_reversal_id` | Stripe Tax reversal identifier |
| `reason` | Text |
| `issued_at` | Timestamp, UTC |
| `pdf_r2_key` | Private R2 object key |

#### `credit_note_items`

| Column | Rule |
|---|---|
| `credit_note_id` | Reference to `credit_notes` |
| `original_invoice_item_id` | Reference to the original `invoice_items` row |
| `line_type` | `service`, `goods`, `delivery` or `package` |
| `description` | Text |
| `quantity` | Exact decimal |
| `unit_amount` | Minor-unit integer |
| `tax_code` | Stripe tax code |
| `tax_rate` | Exact rate string |
| `tax_amount` | Minor-unit integer |
| `line_total` | Minor-unit integer |

#### `payments`

| Column | Rule |
|---|---|
| `kind` | `payment`, `refund`, `chargeback` or `chargeback_reversal` |
| `method` | `stripe`, `direct_debit`, `bank_transfer`, `cash` or `voucher` |
| `status` | `pending`, `succeeded`, `awaiting_conversion` or `failed` |
| `currency` | ISO 4217 customer currency |
| `amount` | Minor-unit integer |
| `system_amount` | Settled minor-unit integer in `system_currency` |
| `actual_rate` | Exact rate string, when settled from a foreign balance |
| `fee` | Minor-unit integer in `system_currency` |
| `realised_fx_gain_loss` | Minor-unit integer in `system_currency` |
| `invoice_id` | Reference to `invoice` |
| `original_payment_id` | Set for a refund, chargeback or chargeback reversal |
| `test_mode` | True when written while Stripe is in test mode (also on `invoice` and `credit_notes`) |
| `gateway_reference` | Stripe identifier |
| `balance_transaction_id` | Stripe balance transaction identifier |
| `payout_id` | Stripe payout identifier |
| `settled_at` | Timestamp, UTC |

#### `webhook_log`

| Column | Rule |
|---|---|
| `event_id` | Unique idempotency key |
| `event_type` | Stripe event type |
| `payload_r2_key` | Private R2 object key |
| `signature_verified` | Boolean |
| `processed_at` | Timestamp, UTC |
| `status` | Processing outcome |

`event_id` is unique. A repeated event writes no new ledger row.

#### `financial_audit_log`

Append-only. Records actor, role, timestamp, entity, action and before/after state. Rows are never updated or deleted.

| Column | Rule |
|---|---|
| `actor_id` | The user who acted; empty for the system |
| `role` | The role of the actor |
| `entity` | The table name of the record changed |
| `entity_id` | The identifier of the record changed |
| `action` | What was done |
| `before_state` | The record before the action |
| `after_state` | The record after the action |
| `created_at` | Timestamp, UTC |

---

## 3. Service Modules

| Module | Responsibility |
|---|---|
| `fx_service` | Ingests statutory rates, stores `exchange_rates`, triangulates pairs and recalculates storefront prices every 24 hours |
| `tax_service` | Wraps Stripe Tax calculations, caches nominal display rates, and calls the unified transaction and reversal endpoints |
| `invoice_service` | Issues Paid and Balance invoices, locks rates and amounts, and enforces post-issue immutability |
| `credit_note_service` | Issues `CN-{YYYY}-{SEQ}` credit notes and requests the Stripe Tax reversal |
| `document_renderer` | Renders the PDF and the EN 16931 UBL 2.1 XML, then writes both to private R2 |
| `refund_service` | Executes full and partial refunds and service-cancellation refunds atomically |
| `payment_service` | Records payments, refunds and chargebacks, expands the Stripe balance transaction, and computes realised exchange gain or loss |
| `webhook_handlers` | Verifies, deduplicates, logs and dispatches Stripe events |

All service modules are server-side. No form performs money arithmetic.

---

## 4. Exchange-Rate Service

1. Onboard each App4 to its jurisdiction source: `hmrc_monthly` for the United Kingdom with `calendar_month_of_issue`; `boc_daily` for Canada with `issue_date_or_closest_preceding`; `ecb_daily` for the European Union and the United States with `latest_before_issue`, except Poland with `previous_working_day`.
2. Ingest once per publication cycle. Store the exact published rate string. Do not normalise or round the stored rate.
3. Return 1 when the source and target currencies are equal. Triangulate other pairs through the source's base currency using exact decimal arithmetic.
4. Block document issuance with an explicit retry notice when the required rate is unpublished for the document date.
5. Recalculate non-system storefront prices once every 24 hours from `system_price` using the Client's source and any configured rounding or margin. Do not call Stripe Adaptive Pricing and do not convert currency at checkout.

---

## 5. Tax Service

1. Use Stripe Tax for every calculation. App2 stores no tax rate or threshold data.
2. Cache a daily nominal calculation per `(customer_country, tax_code)` for UK and EU VAT-inclusive display.
3. Every sale is recorded in Stripe Tax exactly once: Stripe Checkout with automatic tax records an online sale and its Stripe refunds by itself; an invoice issued before payment is recorded by the application at issue (`POST /v1/tax/transactions/create_from_calculation`), and any Checkout session that pays it has automatic tax off; a credit note against an application-recorded sale is reversed with `POST /v1/tax/transactions/create_reversal`.
4. Create no tax transaction for a sale Stripe Checkout records itself, and none when an offline payment is received.
5. Keep the Stripe calculation identifier on the invoice, and the transaction and reversal identifiers for application-recorded sales.

---

## 6. Invoice and Credit-Note Services

1. Issue a Paid Invoice on every successful advance payment: full payment, deposit, Customer-package purchase or paid shop order. Date the invoice at payment receipt and lock `exchange_rate`, `system_amount` and `tax_amount_system`.
2. Issue a Balance Invoice on service completion only when `contract_total − settled_payments > 0`.
3. Allow editing or cancellation only while the invoice is `draft`. An issued invoice is immutable and is never voided.
4. On any refund, return, post-issue adjustment or lost chargeback, issue a credit note that references the original invoice, copies its currency, tax rates and exchange rate, and reverses the tax.
5. Generate an EN 16931 UBL 2.1 XML file for every issued invoice that carries a Stripe-Tax-validated `customer_tax_id`, and store it in R2 beside the PDF.

---

## 7. Payment Service and Offline Settlement

1. Expand `latest_charge.balance_transaction` on `payment_intent.succeeded`, then record `system_amount`, `fee`, `actual_rate` and `balance_transaction_id`; where the charge has no balance transaction yet, record them on `charge.updated`.
2. Set `status = 'awaiting_conversion'` when the balance transaction currency differs from `system_currency`, until the actual conversion is entered.
3. For an offline settlement, the Owner, Manager or Admin opens the issued invoice, records the method (`bank_transfer` or `cash`), settlement date, reference and, where known, the actual `system_currency` amount (else `awaiting_conversion`), then the payment service writes the row, and updates the invoice status. The sale was recorded in Stripe Tax when the invoice was issued.
4. Compute realised exchange gain or loss only at final settlement:
   - Payment: `settled_system_amount − (invoice_system_amount × payment_amount ÷ invoice_total_amount)`.
   - Refund or chargeback: `(original_payment_system_amount × refund_amount ÷ original_payment_amount) − refund_system_amount`.
   - The value is zero when the movement currency equals `system_currency`.

---

## 8. Webhook Handlers

1. Verify the Stripe signature header before reading the payload. Reject an invalid signature with HTTP 400 and write no ledger row.
2. Deduplicate by `event.id` in `webhook_log` before processing.
3. Log the payload to private R2 and return HTTP 200 immediately; process in a background task.
4. Handle every event of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) section 4.1. Those that write the books:

| Event | Action |
|---|---|
| `checkout.session.completed`, `checkout.session.async_payment_succeeded` | Finalise the order, booking or package, issue the Paid Invoice |
| `invoice.paid` (Mybizz-Subs) | Record the period's charge and its payment |
| `payment_intent.succeeded` | Expand the balance transaction; populate payment settlement fields |
| `charge.updated` | Populate the settlement fields still empty, from the balance transaction |
| `charge.refunded` | Record the refund row, issue the Credit Note; reverse the tax by API only for an application-recorded sale |
| `charge.dispute.created`, `charge.dispute.updated` | Keep the dispute row (f-036); record the chargeback row, dispute fee and any response fee only when Stripe takes them |
| `charge.dispute.closed` | Reinstate funds when won; finalise the chargeback and credit note when lost |
| `payout.paid`, `payout.failed` | Stamp `payout_id` on settled payments for reconciliation |

---

## 9. Storage and Access Control

1. Store invoice PDFs and structured e-invoices in private Cloudflare R2 under `pdf_r2_key` and `einvoice_xml_r2_key`. Never store them as public blobs or in an Anvil `BlobMedia` column.
2. Serve them only through a server function that authorises the Owner, a Manager, or the authenticated Customer who owns the record. Prevent direct-object-reference access.
3. Restrict currency and tax onboarding settings to the Owner with fresh multi-factor authentication.

---

## 10. Onboarding and Settings

1. Lock `tax_country`, `system_currency`, `rate_source` and `rate_timing` permanently when the Owner confirms onboarding.
2. Require a connected Stripe account whose `default_currency` equals `system_currency` and whose Stripe Tax status is active before onboarding can exit. Ask whether the business is tax-registered in `tax_country`: when yes, require an active Stripe Tax registration for `tax_country`; when no, record the Owner's acknowledgement that no tax is charged until a registration is added ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), section 7.4).
3. Display the ECB reference-rate notice to EU Clients where national notification is required.
4. Keep the storefront display mode, commercial rounding and margin, business profile and per-service cancellation policy mutable under role control.

---

## 11. Reports and Exports

1. Provide in-app reports in `system_currency`: monthly Profit and Loss with a Realised Exchange Gains and Losses line, aged receivables, tax collected versus tax paid, and Customer statements.
2. Provide one-click period exports for Xero, QuickBooks Online, Wave and canonical CSV. Each package file holds the columns of [[[default:shared-features/shared-f-035/specification]]](C:/dev/project-library-global/shared-features/shared-f-035/specification.md) section 1.4; the ledger CSV carries the invoice `exchange_rate` and the payment `actual_rate`. Honour Wave's native invoice conversion convention in the Wave export.
3. Provide the canonical CSV as a full double-entry ledger extract.

---

## 12. Conformance

The schema delta for an existing project is defined in that project's schema migration log. Verification requirements are defined in `test-suite/ts-conformance-checks.md` and `test-suite/ts-catalogue.md`. This specification does not duplicate either.

---

## 13. Out of Scope

Peppol Access Point transmission is deferred. Mybizz-Live's own subscription revenue through Paddle is outside this specification and is covered by [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md). Mybizz-FDA excludes trade and financial ledger modules.

## 14. Build Order

The accounting layer is built in App 1 and released through App 2 in four phases. Each phase starts when the one before it passes its checks.

1. **Schema.** The common financial tables of section 2.2 are defined with no link from a common table to a trade table. Trade tables (`bookings`, `sales_orders`) link up to `invoice`, `payments` and `credit_notes`. `services` carries the cancellation policy columns. One schema migration is generated and verified for App 3 and App 4.
2. **Services.** The exchange-rate service (section 4, including the `PL` previous-working-day rule, cross-rate triangulation and the daily storefront price recalculation), the tax service (section 5), the invoice, Credit Note, document and refund services (section 6), and the payment service and webhook handlers (sections 7 and 8).
3. **Screens and exports.** The onboarding and Settings controls (section 10), the offline-payment and `awaiting_conversion` settlement forms, cancellation dialogs, invoice and Credit Note viewers, and the exports and reports (section 11).
4. **Verification and release.** The conformance tests of section 12, covering every rate-source date boundary (`GB`, `CA`, `EU`, `PL`, `US`), cross-rate precision, zero-decimal currency scaling, tax-inclusive checkout parity, balance-transaction settlement parity, partial refunds and Credit Notes. Then an independent security and schema-isolation review (role checks, object-access checks, no link from common to trade tables, no gateway other than Stripe, no custom tax tables). Then the App 2 release, the App 3 update and deployment to App 4 instances.

## Links

- **Governs:** [[[default:docs-platform/statutory-justification-register]]](C:/dev/project-library-global/docs-platform/statutory-justification-register.md) (the ten financial decisions); [[[default:adr-global/adr-strict-one-way-schema-dependency]]](C:/dev/project-library-global/adr-global/adr-strict-one-way-schema-dependency.md) (one-way table links); [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (money and repeat events); [[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md) (invoice rules).
- **Uses:** [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (Stripe values); [[[default:shared-features/shared-f-035/specification]]](C:/dev/project-library-global/shared-features/shared-f-035/specification.md) (accounts and exports); [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) (Mybizz's own billing); [[[default:shared-features/shared-f-034/specification]]](C:/dev/project-library-global/shared-features/shared-f-034/specification.md) (exchange rates); [[[default:shared-features/shared-f-032/specification]]](C:/dev/project-library-global/shared-features/shared-f-032/specification.md) (invoices and payments); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (numbering and writes in one transaction); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (rate fetching).
- **Topics:** payments; database.
