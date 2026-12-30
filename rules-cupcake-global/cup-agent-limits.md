---
title: "cup-agent-limits"
doc-id: "mb-9580ff67"
updated: "2026-12-30"
type: system
tags: ["PDLF"]
aliases: ["mb-9580ff67"]
---
# Rule: The Limit on Agents

## Harness

claude

## Who it governs

Every session, the four agents and every subagent.

## What to block

1. The start of an agent, with the `Agent` tool, when the session has already started its full number. The standard is 5, counted from Claude Code's own record of the session; an agent started by another agent counts.
2. The start of an agent on Opus or Fable, of a `fork` or of a `controller`, while the developer has not allowed Opus.
3. The start of an agent without a `model`, except `orchestrator`, `librarian`, `qc` and `web-fetch`, whose definitions carry their own.
4. The commands `claude -p` and `claude --print`, which start a session outside the count.
5. The command `agent-limits.sh`. Only the developer runs it.

## What stays allowed

An agent within the number, on Haiku or Sonnet, with its model named. A message to an agent that already runs.

## Decision

Block (deny). The developer raises the number or allows Opus with `bash /mnt/c/mybizz/scripts/agent-limits.sh`, for 5 hours; then the standard returns. An approval in the session does not unlock it.

## Message shown to the agent on block

"This start is outside the limit on agents, which only the developer sets. Either this session has started its full number, or the agent would run on Opus without permission, or the call names no model. Name the lightest model that does the work. When the number or Opus is the reason, stop, tell the developer what is done, what is left and how many agents it needs, and do not get the work done another way."

## Proof

- **Must be refused:** a sixth `Agent` call in one session; an `Agent` call with `model` `opus`; a `general-purpose` agent without a `model`.
- **Must be allowed:** `controller` calls `Agent` with `subagent_type` `librarian`, as the first of the session.

## Reason

Every agent reads its whole material anew and uses the developer's allowance. An agent without a named model takes over the model of the session, which is often the heaviest. The number and the use of Opus are therefore the developer's decision, taken before the work starts.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) (the agents and their models); [[[default:rules-cupcake-global/cup-agency-lines-of-command]]](C:/dev/project-library-global/rules-cupcake-global/cup-agency-lines-of-command.md) (who starts whom).
- **Topics:** PDLF; Cupcake.
