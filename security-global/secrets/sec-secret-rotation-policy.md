---
title: "sec-secret-rotation-policy"
doc-id: "mb-a7d05c2d"
updated: "2026-12-28"
type: security-rule
tags: ["security"]
aliases: ["mb-a7d05c2d"]
---
# Secret Rotation Policy

**Scope note:** [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) covers rotation triggered by a confirmed exposure. This document covers rotation as a routine practice, independent of any known incident.

## Applicable Threat

A secret that has never been rotated remains valid indefinitely. If it was ever exposed without detection — through a channel nobody caught — it stays usable by whoever obtained it, forever, with no expiry to limit the damage.

## Security Requirement

Every secret has a defined maximum age before rotation is required, even with no known incident.

## Approved Pattern

A real, tracked rotation schedule per secret type, checked periodically — not left indefinite because nothing has gone wrong yet.

## Prohibited Pattern

Treating "no known compromise" as equivalent to "no need to rotate" — the two are different facts; the first cannot be verified with certainty, which is exactly why routine rotation exists.

## Implementation Guidance

Client keys in the Vault reach their maximum age after one year, and platform credentials are replaced by Mgmt once a year (f-002 rules 14 and 18, [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md)).

**Platform keys.** Each runner's server token is replaced every year by Mgmt itself. Mgmt's Hetzner, Ubicloud, Paddle and Groq API keys and the Polly keys ([[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md)) are replaced every year. Mgmt sends the developer the rotation instructions 14 days before each key is due. The developer creates the replacement key with the same scope, enters it in Mgmt's Vault, confirms Mgmt's next check succeeds, and deletes the old key. The task takes about 10 minutes.

## Verification Requirements

For each secret, confirm its actual age against its defined maximum; confirm any secret past its maximum age is flagged, not silently carried forward.

## Authoritative Sources

- [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §2 — token lifecycle
- [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1.1 — where each credential is held

## Known Exceptions

Each instance's two container keys are never replaced, and the master encryption key in Anvil Secrets is explicitly never rotated (`mb-5-mgmt` f-071 rule 12). The key is described in [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1.1. This is a deliberate design decision, not an oversight; see [[[default:security-global/secrets/sec-master-encryption-key-protection]]](C:/dev/project-library-global/security-global/secrets/sec-master-encryption-key-protection.md) for why.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) (rotation after exposure); [[[default:security-global/secrets/sec-master-encryption-key-protection]]](C:/dev/project-library-global/security-global/secrets/sec-master-encryption-key-protection.md) (the key that is never rotated); [[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md) (tokens created at provisioning); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (token lifecycle); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (where secrets are held).
- **Topics:** security.
