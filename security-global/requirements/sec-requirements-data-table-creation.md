---
title: "sec-requirements-data-table-creation"
doc-id: "mb-81c33fe4"
updated: "2026-12-28"
type: security-rule
tags: ["security", "database"]
aliases: ["mb-81c33fe4"]
---
# Requirement — New Data Table Creation

Maps to Sentinel's own step-intensity table (the step-intensity table in `mb-sentinel-review`), Step 17 — High scrutiny: "What data exists? Who can access it? What isolation is required?"

## Applicable Threat

A new Data Table is created without its access pattern being deliberately decided, leaving it open to whatever the first server function written against it happens to do.

## Security Requirement

Before a new Data Table is considered complete, all of the following are explicitly true:

1. Which roles (per [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) rule 3) can read it, and which can write it, is explicitly decided — not left to whatever the first function happens to implement.
2. If it holds role-scoped data (each user should only see their own rows), the ownership-filtering requirement in [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) is confirmed to apply.
3. No column intended to hold a secret (API key, credential) is a plain column — it goes through the Vault, per [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md).
4. Table-level access is set to "No access" for client code, per [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) §1 — all access goes through server functions.
5. `credit_notes`, `credit_note_items`, `exchange_rates` and `financial_audit_log` are append-only: no server function updates or deletes their rows, except f-008's nightly move of `financial_audit_log` rows older than 30 days to the client's bucket.

## Approved Pattern

Access pattern decided and documented before the first server function is written against the table, not inferred afterward from whatever was implemented.

## Prohibited Pattern

Creating a Data Table and writing server functions against it without having explicitly decided who can access what.

## Implementation Guidance

This is a Sentinel checkpoint (`mb-sentinel-review` Section 1, Step 17) — treat it as a real gate, not a formality.

## Verification Requirements

For each new Data Table, confirm items 1–5 above are each explicitly answered, not silently assumed.

## Authoritative Sources

- `mb-sentinel-review` step-intensity table — Step 17
- [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) rule 3, [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md), [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (access pattern).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (secrets never in tables); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (table permissions); [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) (the threat addressed).
- **Topics:** security; database.
