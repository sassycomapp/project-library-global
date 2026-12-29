---
title: "shared-f-032-schema"
updated: "2026-12-28"
doc-id: "mb-90bb0899"
type: feature
tags: ["database", "payments"]
aliases: ["mb-90bb0899"]
---
# shared-f-032 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `payment_config`
One row: payment gateways (f-032). Secret keys are in the Vault.

| Column | Type | Notes |
|---|---|---|
| `test_mode` | bool | Test or live, for the card gateway |
| `stripe_publishable_key` | string | Public key |
| `stripe_connected` | bool | |
| `stripe_connected_at` | datetime | |
| `stripe_account_id` | string | `acct_…`; from Stripe |
| `stripe_account_country` | string | ISO 3166-1 alpha-2; from Stripe |
| `stripe_default_currency` | string | ISO 4217, lower case as Stripe returns it; from Stripe |
| `stripe_charges_enabled` | bool | From Stripe |
| `stripe_payouts_enabled` | bool | From Stripe |
| `stripe_requirements_due` | simpleObject | List of Stripe requirement codes; from Stripe |
| `stripe_tax_status` | string | `active` / `pending`; from Stripe Tax settings |
| `stripe_tax_registrations` | simpleObject | List of `{country, state, status, active_from, expires_at}`; from Stripe Tax |
| `stripe_webhook_endpoint_id` | string | Endpoint of the current mode |
| `card_payment_available` | bool | All availability conditions of `stripe-config` section 6 hold |
| `card_payment_failed_condition` | string | First failed condition, `A-1` to `A-7`; empty when available |
| `stripe_status_checked_at` | datetime | Last refresh from Stripe |
| `stripe_status_error` | string | Last Stripe API error |
| `configured_at` | datetime | |
| `bank_details` | string | The client's bank details for transfers, shown on invoices and the pay page |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

## `invoice`
Invoices (f-032).

| Column | Type | Notes |
|---|---|---|
| `invoice_id` | string | Unique id |
| `invoice_number` | string | `INV-{year}-{sequence}` |
| `contact_id` | link → contacts | |
| `source_type` | string | `booking` / `order` / `quote` / `package` / `time` / `membership` / `manual` |
| `test_mode` | bool | Written while Stripe was connected in test mode; left out of figures, reports and exports in live mode |
| `pay_token_hash` | string | Hash of the pay link's token (specification 1.3 step 2) |
| `invoice_date` | datetime | Issue date |
| `issued_at` | datetime | When the invoice was issued (UTC); empty while draft |
| `payment_terms_days` | number | `0` = due on receipt |
| `due_date` | datetime | `invoice_date` + `payment_terms_days` |
| `subtotal_amount` | number | Sum of line totals before tax |
| `discount_amount` | number |  |
| `tax_amount` | number | From Stripe Tax |
| `total_amount` | number | Total charged |
| `amount_paid` | number | Sum of succeeded payments less refunds, in `currency` |
| `currency` | string | The currency of every amount on the invoice |
| `system_amount` | number | Total in the system currency at `exchange_rate`; locked at issue |
| `exchange_rate` | string | Official rate at issue |
| `exchange_rate_source` | string | `rate_source` used |
| `tax_amount_system` | number | Tax total in the system currency; locked at issue |
| `tax_calculation_id` | string | Stripe Tax |
| `tax_transaction_id` | string | Stripe Tax |
| `customer_tax_id` | string | Validated by Stripe Tax |
| `reverse_charge` | bool |  |
| `tax_country_mismatch` | bool | Billing or shipping country differs from the confirmed one after payment (f-033) |
| `supply_date` | date |  |
| `status` | string | `draft` / `sent` / `partially_paid` / `paid` / `overdue` / `cancelled` (drafts only); an issued invoice never changes except `status`, `amount_paid` and its timestamps |
| `sent_at` | datetime | |
| `paid_at` | datetime | |
| `overdue_reminder_sent_at` | datetime | |
| `pdf_r2_key` | string | Private R2 |
| `einvoice_xml_r2_key` | string | EN 16931 XML, when `customer_tax_id` is set |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

Status lifecycle: specification 1.2 step 6.

## `invoice_items`
Invoice lines.

| Column | Type | Notes |
|---|---|---|
| `invoice_id` | link → invoice | |
| `line_type` | string | `service` / `goods` / `delivery` / `package` |
| `item_type` | string | `service` / `physical` / `digital` / `package` / `shipping` (f-042) / `gift_card` (Mybizz-Ecom); sets the default Stripe tax code of the line, `package` taking the `service` code (`shared-features/shared-f-033/decisions/adr-explicit-product-tax-code-per-catalog-item.md`) |
| `description` | string |  |
| `quantity` | number | |
| `unit_price` | number | |
| `discount_amount` | number |  |
| `tax_code` | string |  |
| `tax_rate` | string |  |
| `tax_amount` | number |  |
| `line_total` | number |  |
| `sort_order` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `credit_notes`
Corrections to issued invoices. Append-only.

| Column | Type | Notes |
|---|---|---|
| `credit_note_number` | string | `CN-{year}-{sequence}` |
| `original_invoice_id` | link → invoice |  |
| `test_mode` | bool | Written while Stripe was connected in test mode; left out of figures, reports and exports in live mode |
| `currency` | string | As the invoice |
| `subtotal_amount` | number |  |
| `tax_amount` | number |  |
| `total_amount` | number |  |
| `exchange_rate` | string | Copied from the invoice |
| `system_amount` | number |  |
| `tax_amount_system` | number |  |
| `tax_reversal_id` | string | Stripe Tax |
| `reason` | string |  |
| `issued_at` | datetime |  |
| `pdf_r2_key` | string | Private R2 |
| `created_at` | datetime |  |
| `metadata` | simpleObject |  |

## `credit_note_items`
Credit Note lines. Append-only.

| Column | Type | Notes |
|---|---|---|
| `credit_note_id` | link → credit_notes |  |
| `original_invoice_item_id` | link → invoice_items |  |
| `line_type` | string |  |
| `description` | string |  |
| `quantity` | number |  |
| `unit_amount` | number |  |
| `tax_code` | string |  |
| `tax_rate` | string |  |
| `tax_amount` | number |  |
| `line_total` | number |  |
| `created_at` | datetime |  |

## `payments`
Every payment, refund and chargeback (f-032).

| Column | Type | Notes |
|---|---|---|
| `kind` | string | `payment` / `refund` / `chargeback` / `chargeback_reversal` (funds returned on a won dispute, f-036) |
| `invoice_id` | link → invoice | |
| `contact_id` | link → contacts | |
| `method` | string | `stripe` (Stripe Checkout by card, online or by QR code) / `direct_debit` (Stripe Direct Debit: Bacs, SEPA, ACH or pre-authorised debit; Mybizz-Subs memberships only) / `bank_transfer` / `cash` / `voucher` (a prepaid voucher's balance, Mybizz-Ecom gift cards; no money moves) |
| `amount` | number | In `currency`: what the customer paid, or what the customer received back |
| `currency` | string | The customer's currency |
| `system_amount` | number | The amount actually received or paid out: Stripe balance transaction, or entered for a manual payment |
| `actual_rate` | string |  |
| `realised_fx_gain_loss` | number | Zero in the system currency |
| `status` | string | `pending` / `succeeded` / `awaiting_conversion` / `failed` |
| `gateway_reference` | string | The gateway's transaction id; empty for manual |
| `fee` | number | Stripe's fee, in the system currency; empty for manual |
| `balance_transaction_id` | string |  |
| `payout_id` | string |  |
| `original_payment_id` | link → payments | For a refund or chargeback |
| `test_mode` | bool | Written while Stripe was connected in test mode; left out of figures, reports and exports in live mode |
| `recorded_by` | link → users | For a manual payment or refund |
| `settled_at` | datetime |  |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md).
- **Built from:** [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md).
- **Topics:** database; payments.
