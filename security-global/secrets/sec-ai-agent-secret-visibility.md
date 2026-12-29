---
title: "sec-ai-agent-secret-visibility"
doc-id: "mb-a35bafbd"
updated: "2026-12-28"
type: security-rule
tags: ["security"]
aliases: ["mb-a35bafbd"]
---
# AI Agent Secret Visibility

**Scope note:** distinct from [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md), which covers secrets leaking through logs, git, or errors. This document covers the AI agent's own direct visibility to real secret values during ordinary operation.

## Applicable Threat

The AI agent building and maintaining this project reads files, runs commands, and debugs issues directly. A real secret can become visible to the agent while it does a real task. This is not always avoidable, but it is a real exposure surface that needs its own explicit handling. The ledger password is never such a case: an agent never sets, reads or passes it.

## Security Requirement

When an agent must read or use a real secret to accomplish a legitimate task, the exposure is minimized: the value is used for the immediate purpose and not echoed, logged, or repeated back in the conversation or any output beyond what's operationally necessary.

## Approved Pattern

An agent reaches the ledger through `pdlf-sql.sh`, and never sets, reads or passes its password. Any other secret a task needs is used in the one command that needs it, and is not repeated, echoed or included in any other output.

## Prohibited Pattern

An agent printing a secret's value in a status report, a log, or a summary "for confirmation," when the value itself was never actually needed in that output.

## Implementation Guidance

When a task genuinely requires a real secret, scope the agent's access to exactly what's needed for that task, and treat any output containing the secret's actual value as something to avoid unless the immediate action itself requires it.

## Verification Requirements

Review any session transcript or log where a real secret was used; confirm the value itself does not appear anywhere beyond the specific command or call that required it.

## Authoritative Sources

- `pdlf-library/specifications-local/spec-postgres-ledger.md` (PDLF) — the ledger connection

## Known Exceptions

A secret's value necessarily appears in the specific command or API call that uses it — this is unavoidable and not itself a violation; the requirement is about avoiding *unnecessary* repetition beyond that.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) (if a secret is exposed); [[[default:security-global/infrastructure/sec-development-environment-credential-hygiene]]](C:/dev/project-library-global/security-global/infrastructure/sec-development-environment-credential-hygiene.md) (where credentials sit).
- **Topics:** security.
