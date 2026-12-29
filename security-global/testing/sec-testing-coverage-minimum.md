---
title: "sec-testing-coverage-minimum"
doc-id: "mb-6298bddf"
updated: "2026-12-28"
type: security-rule
tags: ["security", "testing"]
aliases: ["mb-6298bddf"]
---
# Security Test Coverage Minimum

## Applicable Threat

A feature is considered complete without any explicit decision about which security tests it needs, leaving coverage to chance rather than a deliberate check against this library's own documents.

## Security Requirement

Every new server function or Data Table is checked against the relevant `requirements/` documents ([[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md), [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md)) and, where it touches a documented threat class, has at least one real test corresponding to that threat-model document's own Verification Requirements.

## Approved Pattern

A feature's test plan explicitly lists which `security-global` documents it was checked against, and which of their Verification Requirements were actually executed — a real, traceable link, not an implicit assumption of coverage.

## Prohibited Pattern

Writing functional tests only, with no explicit consideration of which security documents in this library apply to the feature.

## Implementation Guidance

This is the concrete coverage check underneath [[[default:security-global/requirements/sec-requirements-release-readiness]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-release-readiness.md) — confirming, before release, that every relevant document's testing requirement was actually addressed, not just that no `triage_findings` row happens to be open.

## Verification Requirements

For a sample of recently completed features, confirm an explicit record exists of which security documents were checked and which tests were run against them.

## Authoritative Sources

- [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md), [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md), [[[default:security-global/requirements/sec-requirements-release-readiness]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-release-readiness.md)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (checks for server functions); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (checks for tables); [[[default:security-global/requirements/sec-requirements-release-readiness]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-release-readiness.md) (checks before release); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run).
- **Topics:** security; testing.
