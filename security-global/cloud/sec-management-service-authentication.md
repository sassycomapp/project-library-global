---
title: "sec-management-service-authentication"
doc-id: "mb-620f1f5e"
updated: "2026-12-28"
type: security-rule
tags: ["security", "access and roles"]
aliases: ["mb-620f1f5e"]
---
# Management Service Authentication

## Applicable Threat

`mb-5-mgmt` communicates with every client instance via bearer-token-authenticated HTTP endpoints ([[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §3). A leaked or guessable token would let an attacker suspend a client instance, push false notifications, or query its health/status data.

## Security Requirement

Per [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §2: a unique bearer token per client instance, stored in Mgmt's Vault (`mb-5-mgmt-f-002-a`), validated server-side on every management endpoint call, with invalid tokens rejected at HTTP 401.

## Approved Pattern

Per-client token isolation — compromise of one client's token does not affect any other client, since each is independently generated and independently revocable.

## Prohibited Pattern

A shared token across multiple client instances, or a management endpoint that trusts the request without validating the token first.

## Implementation Guidance

Mgmt replaces each client's management token once a year, and at once for a client whose credential is exposed (`mb-5-mgmt` f-071 specification 1.7), per [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §2. A suspected compromise of a token is handled that way, not left to the yearly replacement.

## Verification Requirements

Attempt a management endpoint call with an invalid or missing token; confirm HTTP 401 and no state change. Confirm one client's token cannot be used to act on a different client's instance.

## Authoritative Sources

- [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) §3 — management endpoints
- [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) §2 — token security, lifecycle

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) (the management endpoints); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (token rules); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/authentication]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/authentication.md) (checking the token on an endpoint).
- **Topics:** security; access and roles.
