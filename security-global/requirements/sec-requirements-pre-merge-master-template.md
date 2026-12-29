---
title: "sec-requirements-pre-merge-master-template"
doc-id: "mb-5b61d0dc"
updated: "2026-12-28"
type: security-rule
tags: ["security", "testing"]
aliases: ["mb-5b61d0dc"]
---
# Requirement — Before a Release into master_template

## Applicable Threat

A release copied into `master_template` (Step 42) is built into the release image and reaches every live client instance through Mgmt's Release action, per [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md)'s Update Deployment Model. A security gap released here reaches every client at once, with no per-client review step to catch it.

## Security Requirement

Items 1 to 3 are explicitly true before a release is committed to `master_template`; items 4 and 5 are true before Mgmt's Release action moves any client instance:

1. Every new or modified server function meets [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) in full.
2. Every new Data Table meets [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) in full.
3. Every open Sentinel finding (`triage_findings`) tied to this change has `triage_label = 'wontfix'` or `resolved_at IS NOT NULL` — the same real condition PDLF's own `build-verified` gate already enforces, per [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (PDLF).
4. The release goes out by the staged rollout of [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) §3, as every release does.
5. The whole test suite passes on the release image, and every ASVS Level 2 requirement has passing evidence and the Level 3 register holds (tests RL-01, SC-19).

## Approved Pattern

Commit the release to `master_template` only after items 1–3 are confirmed, and run Mgmt's Release action only after items 4 and 5, not released first and verified after.

## Prohibited Pattern

Releasing because the feature works correctly in testing, without confirming the five items above explicitly.

## Implementation Guidance

This document exists specifically because a release here is the single highest-consequence action in the whole deployment model — everything before it can be caught locally; once Mgmt's Release action has moved client instances to it, a fault has reached every client, and only a rollback to the previous release image withdraws it.

## Verification Requirements

Before the commit to `master_template` (items 1–3) and before Mgmt's Release action (items 4–5), confirm each item directly, not from memory of having done them earlier.

## Authoritative Sources

- [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) — Update Deployment Model
- `spec-postgres-ledger.md` (PDLF) — `build-verified` gate condition
- [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md), [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (each server function); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (each new table); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (release steps); [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (the release path).
- **Topics:** security; testing.
