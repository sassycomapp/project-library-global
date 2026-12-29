---
title: "sec-testing-live-verification-standard"
doc-id: "mb-b80f0b98"
updated: "2026-12-28"
type: security-rule
tags: ["security", "testing"]
aliases: ["mb-b80f0b98"]
---
# Live Verification Standard

**Scope note:** the testing-specific application of [[[default:security-global/principles/sec-verify-dont-trust-claims]]](C:/dev/project-library-global/security-global/principles/sec-verify-dont-trust-claims.md) — that principle stated generally; this document states what it means specifically for security testing.

## Applicable Threat

A security test exists as a written plan or description but was never actually executed against real, running code — indistinguishable, on paper, from a test that genuinely passed.

## Security Requirement

A security test is not considered complete until it has been run for real, against real, running code, with a real, observed result — not merely written, described, or reasoned through.

## Approved Pattern

This session's own repeated standard: a claim ("this is fixed," "this is blocked") is followed by a real, independent action confirming it — a direct query, a live attempt, a real command — not accepted from the claim alone.

## Prohibited Pattern

Describing a test plan in prose and treating that description as equivalent to having run it.

## Implementation Guidance

For any security test, the actual, real output of running it is what gets recorded — not a restatement of what the test was intended to check.

## Verification Requirements

For any claimed security test, confirm real, observed output exists — a real error message, a real HTTP status, a real query result — not a description of expected behavior.

## Authoritative Sources

- [[[default:security-global/principles/sec-verify-dont-trust-claims]]](C:/dev/project-library-global/security-global/principles/sec-verify-dont-trust-claims.md) — the general principle this document specializes

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:security-global/principles/sec-verify-dont-trust-claims]]](C:/dev/project-library-global/security-global/principles/sec-verify-dont-trust-claims.md) (claims are verified).
- **Uses:** [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (evidence a test needs).
- **Topics:** security; testing.
