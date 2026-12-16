---
title: "shared-f-036-schema"
updated: "2026-12-16"
doc-id: "mb-17943781"
---
# shared-f-036 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `order_disputes`
A dispute or chargeback opened against an order's payment (f-037).

| Column | Type | Notes |
|---|---|---|
| `order_id` | link → sales_orders | |
| `payment_id` | link → payments | The disputed payment |
| `gateway` | string | `stripe` |
| `gateway_dispute_ref` | string | The payment provider's dispute id |
| `reason` | string | `not_received` / `not_as_described` / `unauthorised` / `duplicate` / `other` |
| `amount` | number | In cents of the order's currency |
| `status` | string | `open` / `evidence_submitted` / `won` / `lost` / `accepted` |
| `evidence_due_at` | datetime | The payment provider's deadline for evidence |
| `evidence_note` | string | |
| `handled_by` | link → users | |
| `opened_at` | datetime | |
| `closed_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
