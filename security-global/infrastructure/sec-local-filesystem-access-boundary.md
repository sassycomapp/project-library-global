---
title: "sec-local-filesystem-access-boundary"
doc-id: "mb-7ba3ee3f"
updated: "2026-12-28"
type: security-rule
tags: ["security"]
aliases: ["mb-7ba3ee3f"]
---
# Local Filesystem Access Boundary

## Applicable Threat

This environment spans two real, distinct filesystems — WSL's native Linux filesystem and the Windows-mounted drive (`/mnt/c/...`) — with tools and processes crossing between them. An agent action assumed to be scoped to one project's folder could reach further than intended if the boundary isn't explicitly enforced.

## Security Requirement

For every project, Claude Code's workspace permission rules and sandbox, and OpenCode's `external_directory` scoping, are correctly configured and verified, not assumed.

## Approved Pattern

The already-built and verified native permission config — confirmed this project, a real file survived an attempted destructive command via OpenCode chat, blocked at the permission level, physically confirmed in WSL.

## Prohibited Pattern

Assuming a project's file access is scoped correctly without the same kind of live verification already performed once — a written config rule is not itself proof it's actually enforced.

## Implementation Guidance

Any new project onboarded should have its `external_directory` scoping explicitly checked, the same way the existing verification was performed, not assumed correct because it follows the same template as an already-verified project.

## Verification Requirements

Attempt a file operation outside the intended project boundary; confirm it is blocked, physically verified on disk, not merely assumed from the permission config's written rule.

## Authoritative Sources

This document is the authority.

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:security-global/infrastructure/sec-ai-agent-execution-sandbox]]](C:/dev/project-library-global/security-global/infrastructure/sec-ai-agent-execution-sandbox.md) (agent limits); [[[default:security-global/principles/sec-verify-dont-trust-claims]]](C:/dev/project-library-global/security-global/principles/sec-verify-dont-trust-claims.md) (verifying a rule is enforced).
- **Topics:** security.
