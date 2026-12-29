---
title: "sec-service-lifecycle-management"
doc-id: "mb-c710aa8a"
updated: "2026-12-28"
type: security-rule
tags: ["security"]
aliases: ["mb-c710aa8a"]
---
# Service Lifecycle Management

## Applicable Threat

The memory governor's API and its worker run as systemd services (`memory-governor-api` and `memory-governor-worker`), started at boot. `systemctl status` shows whether each one is running.

## Security Requirement

Before relying on any security-relevant service being active, its actual running state is verified directly — not assumed from a prior start command having been issued.

## Approved Pattern

Direct verification before use: `ss -tlnp` to confirm the process is actually listening, a real request to confirm it responds correctly — the same verification actually performed this session before trusting the governor was genuinely reachable.

## Prohibited Pattern

Assuming a service is running and correctly configured because it was started earlier in the session, without re-verifying, especially after any environment change.

## Implementation Guidance

Any workflow step that depends on the governor, or any other service, should verify that service's real state immediately before depending on it, not rely on an earlier confirmation from earlier in the same session.

## Verification Requirements

Before any governed submission, confirm the governor process is actually listening and its credential resolution actually works — the same check already performed this session after the misconfigured first launch was discovered.

## Authoritative Sources

- This session's own real incident: the governor's first launch, missing `.env`, silent failure, manual restart

## Known Exceptions

None identified. systemd starts both services and restarts either one that fails.

## Lessons Learned

Confirmed this session: a service appearing to have started successfully does not guarantee it is correctly configured. `.env` must be explicitly sourced before launch, verified, not assumed.

## Links

- **Governs:** [[[default:security-global/principles/sec-verify-dont-trust-claims]]](C:/dev/project-library-global/security-global/principles/sec-verify-dont-trust-claims.md) (verify before relying).
- **Uses:** [[[default:security-global/infrastructure/sec-local-network-exposure]]](C:/dev/project-library-global/security-global/infrastructure/sec-local-network-exposure.md) (what a service is bound to).
- **Topics:** security.
