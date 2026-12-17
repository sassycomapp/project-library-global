---
title: "sec-master-encryption-key-protection"
doc-id: "mb-e441ad3d"
updated: "2026-12-17"
---
# Master Encryption Key Protection

## Applicable Threat

The instance's encryption key is the App Server `encryption-key` option; the platform credentials are `secret` options (f-002 rule 2). Only `vault_service` reads either (f-002 rule 6). The encryption key encrypts and decrypts everything in the Vault. Its compromise is categorically worse than any single Vault secret's compromise — it exposes every secret the Vault holds, at once, retroactively, for as long as those encrypted values have existed.

## Security Requirement

The master key is never rotated, per [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1 — this is intentional, since rotating it would require re-encrypting every Vault secret. Its protection instead relies on three things. First, the key is held in the client's settings file on the Mybizz Hetzner application server, readable only by the system administrator account, and passed to the client's App Server as its encryption key when the container starts ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 3). Second, no application code calls any `anvil.secrets` function outside `vault_service` (f-002 rule 6). Third, a copy is kept for disaster recovery only in Mgmt, inside the client's encrypted settings backup ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 3). It is readable only with Mybizz's backup private key, held only in the developer's password manager.

## Approved Pattern

Only `vault_service` calls `anvil.secrets` (f-002 rule 6).

## Prohibited Pattern

Any code outside `vault_service` calling an `anvil.secrets` function — even for debugging, even temporarily.

## Implementation Guidance

Treat any new code that calls an `anvil.secrets` function outside `vault_service` as a Sentinel-relevant finding automatically, regardless of intent — this key's isolation to one module is the entire basis of the Vault's own security model.

## Verification Requirements

Grep the full codebase for `anvil.secrets`; confirm every call is inside `vault_service`. Confirm Mgmt holds only encrypted settings copies, and never the backup private key.

## Authoritative Sources

- [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1 — two-level secrets model

## Known Exceptions

None — this is the one absolute rule in the entire secrets architecture.

## Lessons Learned

None yet. Populated as real findings occur.
