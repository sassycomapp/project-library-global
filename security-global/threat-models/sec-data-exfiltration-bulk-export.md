---
title: "sec-data-exfiltration-bulk-export"
doc-id: "mb-3f1e54d4"
updated: "2026-12-28"
type: security-rule
tags: ["security", "personal data and law"]
aliases: ["mb-3f1e54d4"]
---
# Threat Model — Data Exfiltration via Bulk Export Abuse

## Applicable Threat

A legitimate reporting or export feature, intended for normal operational use by Manager/Owner roles, is used to extract the entire customer database at once — a real risk distinct from a technical exploit, since the access itself is authorized; only the scale and intent are abusive.

## Security Requirement

Any bulk export or reporting feature returning customer data logs the export event itself (who, when, how much), separate from ordinary read access, so an unusual export can be identified after the fact even though the access was technically authorized.

## Approved Pattern

Export functions write a real log entry recording the requesting user, timestamp, and approximate scope of data exported, in addition to performing the export itself.

## Prohibited Pattern

A bulk export function that performs the export with no record of the event beyond ordinary, routine data access, indistinguishable from a single customer's normal detail view.

## Implementation Guidance

Distinguish, in logging, between routine single-record access and a bulk export touching many records at once — the second is a meaningfully different event, even when performed by an authorized role.

## Verification Requirements

Perform a real bulk export; confirm a distinct log entry exists recording it, separate from ordinary access logging.

## Authoritative Sources

- [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) rule 3 — RBAC roles (Manager/Owner have broader access, which is exactly what makes this risk real for those roles specifically)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles allowed to export).
- **Uses:** [[[default:anvil-docs/data-tables/csv-and-excel]]](C:/dev/project-library-global/anvil-docs/data-tables/csv-and-excel.md) (exports from tables).
- **Topics:** security; personal data and law.
