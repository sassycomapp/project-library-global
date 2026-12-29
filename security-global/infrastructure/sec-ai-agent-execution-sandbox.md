---
title: "sec-ai-agent-execution-sandbox"
doc-id: "mb-b4c0c169"
updated: "2026-12-28"
type: security-rule
tags: ["security", "PDLF"]
aliases: ["mb-b4c0c169"]
---
# AI Agent Execution Sandbox

## Applicable Threat

The AI agent's own actions — which tools it can call, which sub-agents it can spawn, which directories it can reach — are not automatically constrained by good intentions. Confirmed real, structural gap in OpenCode: sub-agent-spawned tool calls bypass the `tool.execute.before` interception mechanism entirely.

## Security Requirement

Claude Code's helper agents are held to the same permission rules and sandbox as the main session. In OpenCode, the `task` tool (the sole real mechanism for sub-agent creation) is denied globally, at three independent layers — native config, Cupcake policy hook, and a standing review habit for any new tool discovered to have the same capability.

## Approved Pattern

`opencode.json` global `task: deny`, confirmed to remove the tool from the model's visible tool set entirely — not merely to block the call after it's attempted.

## Prohibited Pattern

Relying on a single layer (e.g. the Cupcake policy alone) without the redundant config-level deny, since a config mistake in one layer should not silently remove all protection.

## Implementation Guidance

Any new skill or plugin considered for this environment is checked for a tool that creates an isolated session before being trusted, per the standing habit already established.

## Verification Requirements

Confirm `task` does not appear in OpenCode's visible tool set. Confirm any known third-party spawn-tool name is refused by the Cupcake policy.

## Authoritative Sources

This document is the authority.

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:security-global/infrastructure/sec-local-filesystem-access-boundary]]](C:/dev/project-library-global/security-global/infrastructure/sec-local-filesystem-access-boundary.md) (directory limits); [[[default:security-global/threat-models/sec-ai-agent-introduced-vulnerabilities]]](C:/dev/project-library-global/security-global/threat-models/sec-ai-agent-introduced-vulnerabilities.md) (agent risks).
- **Topics:** security; PDLF.
