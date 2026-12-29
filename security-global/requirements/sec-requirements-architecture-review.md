---
title: "sec-requirements-architecture-review"
doc-id: "mb-82d65965"
updated: "2026-12-28"
type: security-rule
tags: ["security", "PDLF"]
aliases: ["mb-82d65965"]
---
# Requirement — Architecture Review

Maps to Sentinel's own step-intensity table, Step 34 — Very High scrutiny: "Where are the trust boundaries?"

## Applicable Threat

An architecture is locked (per PDLF's own gate discipline) without its trust boundaries having been explicitly identified, leaving security review at later steps with nothing concrete to check against.

## Security Requirement

Before architecture is locked, all of the following are explicitly documented:

1. Every point where data crosses from one trust level to another (client to server, this application to an external service, one role's data to another's) is named explicitly.
2. For each named boundary, which document in this library governs it is identified — or, if none exists yet, that gap is flagged for a new document.
3. Responsibility for each boundary is assigned per [[[default:security-global/principles/sec-explicit-responsibility-assignment]]](C:/dev/project-library-global/security-global/principles/sec-explicit-responsibility-assignment.md) — platform, or application code, never left implicit.

## Approved Pattern

A real, explicit list of trust boundaries produced as part of the architecture step's own deliverable, not reconstructed after the fact during code review.

## Prohibited Pattern

Treating "no trust boundaries were mentioned" as equivalent to "there are none" — every real application has boundaries; an architecture that names none has not actually examined this.

## Implementation Guidance

Cross-reference every named boundary against this library's existing documents before assuming a new one is needed — most real boundaries in this project already have a governing document.

## Verification Requirements

Confirm the architecture's own deliverable contains an explicit trust-boundary list, not just infer one from the diagram.

## Authoritative Sources

- `mb-sentinel-review` step-intensity table — Step 34
- [[[default:security-global/principles/sec-explicit-responsibility-assignment]]](C:/dev/project-library-global/security-global/principles/sec-explicit-responsibility-assignment.md)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:security-global/principles/sec-explicit-responsibility-assignment]]](C:/dev/project-library-global/security-global/principles/sec-explicit-responsibility-assignment.md) (naming who handles each control); [[[default:security-global/cloud/sec-anvil-platform-responsibility-boundary]]](C:/dev/project-library-global/security-global/cloud/sec-anvil-platform-responsibility-boundary.md) (platform boundary).
- **Topics:** security; PDLF.
