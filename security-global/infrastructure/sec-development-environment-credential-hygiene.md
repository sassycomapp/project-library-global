---
title: "sec-development-environment-credential-hygiene"
doc-id: "mb-24a86330"
updated: "2026-12-28"
type: security-rule
tags: ["security"]
aliases: ["mb-24a86330"]
---
# Development Environment Credential Hygiene

## Applicable Threat

Real database and service credentials are stored in plaintext `.env` files across this development environment — confirmed directly, this session, reading `PGPASSWORD` from `C:\pdlf\.env`. A `.env` file accidentally committed to git, or read by an unintended process, exposes the credential immediately.

## Security Requirement

`.env` files are never committed to a tracked repository. Every repository containing one must have it explicitly excluded via `.gitignore`, verified, not assumed.

## Approved Pattern

`.env` present locally, excluded from git tracking, read only by the specific processes that need it (never an agent for the ledger password, which stays on the Windows side).

## Prohibited Pattern

A `.env` file with no corresponding `.gitignore` entry, or a credential value hardcoded directly into a script instead of read from `.env` at runtime.

## Implementation Guidance

For every real `.env` file in this environment, confirm its parent repository's `.gitignore` actually excludes it — check directly, don't assume the standard pattern was applied.

## Verification Requirements

For each repository containing a `.env` file, run `git status` and confirm the file does not appear as trackable; check `git log` for the filename to confirm it was never previously committed.

## Authoritative Sources

- The Connection table of [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (PDLF): the ledger password is held on the Windows side

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) (if a credential leaks); [[[default:security-global/secrets/sec-secret-rotation-policy]]](C:/dev/project-library-global/security-global/secrets/sec-secret-rotation-policy.md) (rotating credentials).
- **Topics:** security.
