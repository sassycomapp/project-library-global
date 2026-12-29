---
title: "anvil.stripe"
doc-id: "mb-81b720f8"
updated: "2026-12-28"
type: manual-page
tags: ["payments"]
aliases: ["mb-81b720f8"]
---
## `anvil.stripe` Module

#### Functions

[`get_customer`](#get_customer) [`new_customer`](#new_customer)

## Functions

#### `get_customer(customer_id) → stripe..Customer instance`

Retrieve a Stripe Customer record by its ID

---

#### `new_customer(email_address, [token]) → stripe..Customer instance`

Create a new Stripe Customer record

## Links

- **Governs:** [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md) (this module is never used).
- **Uses:** [[[default:anvil-docs/api/_index]]](C:/dev/project-library-global/anvil-docs/api/_index.md) (all modules); [[[default:anvil-docs/integrations/stripe/_index]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/_index.md) (Anvil's Stripe service).
- **Topics:** payments.
