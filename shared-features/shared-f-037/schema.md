---
title: "shared-f-037-schema"
updated: "2026-12-16"
doc-id: "mb-0c2ff673"
---
# shared-f-037 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `consumer_rule_sets`
The minimum consumer protections of a group of countries, applied to private customers in every zone that uses the set (f-037). Mybizz supplies the sets; the client may make any value more generous, never less.

| Column | Type | Notes |
|---|---|---|
| `name` | string | e.g. `United Kingdom`, `European Union`, `No statutory cancellation right` |
| `supplied_by_mybizz` | bool | True for the sets Mybizz supplies and keeps current with each release |
| `min_cancellation_days` | number | Days after delivery within which a consumer may cancel without reason, e.g. `14` |
| `refund_deadline_days` | number | Days within which a refund is made after the goods come back or proof of posting is given, e.g. `14` |
| `refund_basic_delivery` | bool | True: a cancellation refund includes the original standard delivery charge |
| `digital_waiver_required` | bool | True: a digital item is released before the cancellation period ends only after the customer's waiver |
| `created_at` | datetime | |
| `updated_at` | datetime | |
