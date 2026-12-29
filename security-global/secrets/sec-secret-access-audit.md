---
title: "sec-secret-access-audit"
doc-id: "mb-89026379"
updated: "2026-12-28"
type: security-rule
tags: ["security"]
aliases: ["mb-89026379"]
---
# Secret Access Audit

## Applicable Threat

[[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1 requires a notification on every Vault access, but a single notification per event is not the same as an ongoing review of the access pattern over time — a slow, low-and-slow pattern of access by a compromised account could still go unnoticed if nobody reviews the accumulated history.

## Security Requirement

Vault access notifications (already required, per [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1) are periodically reviewed as an aggregate pattern, not only reacted to individually as they arrive.

## Approved Pattern

A real, periodic review of accumulated Vault access notifications, looking for unexpected frequency, timing, or a pattern inconsistent with normal operation.

## Prohibited Pattern

Treating each Vault access notification as fully handled once read, with no aggregate review ever performed.

## Implementation Guidance

Every active Owner receives a monthly summary of Vault events, and Mgmt receives every event (f-002 rules 10 and 11, [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md)).

## Verification Requirements

Confirm a real, periodic review of Vault access history actually occurs, not just individual notifications being sent.

## Authoritative Sources

- [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1 — access control, per-access notification requirement

## Known Exceptions

None.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (the Vault access notification); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (Vault rules).
- **Topics:** security.
