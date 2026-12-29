---
title: "adr-plan-summary-display-text"
status: Accepted
date: 2026-11-12
doc-id: "mb-f22fd6c4"
updated: "2026-12-28"
type: feature
tags: ["payments", "database"]
aliases: ["mb-f22fd6c4"]
---
# The plan summary's amounts are display text

Every money record of the client's business is stored as whole cents of the currency named on the record, because Anvil's number column is floating-point and decimal amounts would round wrongly. The plan summary is the one exception: its amounts are display text in the subscription's currency, exactly as Paddle states them, written only by Mgmt through the management endpoint's `plan_summary` action (f-012). We decided this so the Owner sees precisely what Paddle will charge — the mock-up invoice must match Paddle's next-transaction preview — and because the plan summary is not a money record of the client's business: the money rules (whole cents, the currency rule of f-034) govern the trade tables, not this display. Reversing it would mean a schema change and a writer change in Mgmt and every client instance.


## Considered options

- **Store Paddle's display text verbatim** (chosen): the preview the Owner sees is byte-for-byte Paddle's own.
- **Store whole cents and re-render** — rejected: the instance would restate Paddle's figures and could drift from them, and the plan summary is not the client's money record.

## Consequences

- The money rules of the schema do not apply to the plan summary's `lines` and `total`; every other amount in the instance stays in whole cents.
- The Plan and billing page renders the stored text; it never reformats it.

*End of `adr-plan-summary-display-text` ADR*

## Links

- **Uses:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (the plan_summary management action); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (the money rules this is an exception to); [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) (the Plan and billing page).
- **Topics:** payments; database.
