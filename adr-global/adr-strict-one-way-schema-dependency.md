---
title: "adr-strict-one-way-schema-dependency"
doc-id: "mb-107fe993"
updated: "2026-12-28"
type: decision
tags: ["database"]
aliases: ["mb-107fe993"]
---

# Strict One-Way Schema Dependency (Common-to-Trade Isolation)

## Status
Ratified

## Context
- `Mybizz-CS` (consulting and services) and `Mybizz-Ecom` (e-commerce) share identical financial, tax, currency, and ledger requirements while maintaining distinct commercial trade workflows.
- Bidirectional foreign keys or colliding vertical table names prevent clean reuse of common financial modules across commercial projects.

## Decision
1. **Common-to-Trade Isolation Rule:**
   - Core financial tables (`exchange_rates`, `invoice`, `invoice_items`, `credit_notes`, `credit_note_items`, `payments`, `webhook_log`, `financial_audit_log`) reside in the common ledger layer of `App2` and hold zero foreign keys pointing into vertical trade tables (`bookings`, `sales_orders`, `work_orders`, `customer_packages`, `carts`, `gift_cards`).
   - Vertical trade tables hold upward link arrays (`invoice_ids`, `payment_ids`, `credit_note_ids`) referencing the common financial tables.
2. **Vertical Table Disambiguation & Line-Level Normalization:**
   - Every product sells on one order table, `sales_orders` (f-040); tables that track what an order line gives (`work_orders`, `customer_packages`) link to its order and line; `membership_charges` link to their order.
   - `invoice_items` and `credit_note_items` store line-level `line_type` (`service`, `goods`, `delivery`, `package`), `tax_code`, `tax_rate` and `tax_amount`; `invoice_items` also stores `discount_amount`.

## Authoritative Citations
- *IFRS Conceptual Framework* & *US GAAP General Ledger / Subledger Isolation Principles* (Domain-agnostic general ledger architecture).

## Justification
- Eliminates circular schema dependencies between common financial modules and vertical trade modules, ensures mixed-rate e-commerce carts and service bookings execute through one unified tax and invoicing engine, and prevents table-name collisions in `App2`.

## Links

- **Governs:** [[[default:adr-global/adr-common-and-trade-modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md) (common never uses trade).
- **Uses:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (the tables concerned); [[[default:anvil-docs/data-tables/links-between-tables]]](C:/dev/project-library-global/anvil-docs/data-tables/links-between-tables.md) (link columns).
- **Topics:** database.
