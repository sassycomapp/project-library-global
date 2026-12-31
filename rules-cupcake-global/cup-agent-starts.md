---
title: "cup-agent-starts"
doc-id: "mb-66b8b774"
updated: "2027-01-01"
type: system
tags: ["PDLF"]
aliases: ["mb-66b8b774"]
---
# Rule: Who Starts Agents, and How Many

## Harness

claude

## Who it governs

Every session, the Librarian, the QC and every subagent. `claude` is the session itself, opened in one of the five project workspaces.

## What to block

**Lines.** A call of the `Agent` tool or a message with `SendMessage` outside this table:

| Acting | May start | May send a message to |
|---|---|---|
| `claude` | `librarian`, as often as needed; `qc`, with the message below | none |
| `qc` | `librarian` | none |
| `librarian` | none | none |
| a subagent | helpers that its task or its skill needs, but not `librarian` or `qc` | its helpers, and the subagent that started it |

The message with which `claude` starts the `qc` is exactly `INSPECTION {slug} {run} {step}` or `SENTINEL {slug} {run} {step}`, with the ticket behind it where there is one, and nothing else.

Also blocked in a project workspace, and for every agent: starting a session of the app with `start_session`. Also blocked for all: starting an agent under a definition of its own, through `claude --agents` or `claude --agent`.

**The limit on agents.**

1. Outside a project workspace: the start of a ninth agent in one session, whoever starts it, counted from Claude Code's own record of the session. In a project workspace there is no number.
2. In every session: the start of an agent on Opus or on Fable, of a `fork`, of a `controller` or of an `orchestrator`.
3. In every session: the start of an agent without a `model`, except `librarian`, `qc` and `web-fetch`, whose definitions carry their own.
4. In every session: the commands `claude -p` and `claude --print`, which start a session outside the count.

## What stays allowed

Every start and message in the table. In the developer's own session, an agent within the number, on Haiku or Sonnet, with its model named, and a message to an agent that already runs.

## Decision

Block (deny), always. No approval in the session unlocks it. A new session starts a new count.

## Message shown to the agent on block

- **Lines:** "In a project workspace Claude does the whole step itself. It starts only the Librarian, for rules and facts, and the QC, with the message that pdlf-task.py finish gives and nothing else. Both are started fresh and never messaged."
- **Limit:** "This start is outside the limit on agents. Either this session has already had its 8 agents, or the agent would run on Opus, or the call names no model. Name the lightest model that does the work. When the number or Opus is the reason, stop, tell the developer what is done, what is left and how many agents it needs, and do not get the work done another way."

## Proof

- **Must be refused:** `claude` calls `Agent` with `subagent_type` `qc` and the prompt `INSPECTION mb-1-fda app1 23. All tests pass.`
- **Must be refused:** `claude` calls `Agent` with `subagent_type` `general-purpose`, or `SendMessage`.
- **Must be refused:** a ninth `Agent` call in the developer's own session; an `Agent` call with `model` `opus`; a `general-purpose` agent without a `model`.
- **Must be allowed:** `claude` calls `Agent` with `subagent_type` `qc` and the prompt `INSPECTION mb-1-fda app1 23`.
- **Must be allowed:** `claude` calls `Agent` with `subagent_type` `librarian`, also as the ninth agent of the session.
- **Must be allowed:** the eighth `Agent` call in the developer's own session.

## Reason

One Claude that does a step whole keeps the whole step in view, and each fault has one owner. The QC judges only what it opened itself, so it is told the name of the step and nothing that could steer it. The Librarian and the QC start with an empty memory each time. Every agent reads its whole material anew and uses the developer's allowance, and an agent without a named model takes over the model of the session, which is often the heaviest.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) (the agents and their models); [[[default:rules-cupcake-global/cup-agent-duties]]](C:/dev/project-library-global/rules-cupcake-global/cup-agent-duties.md) (what each may do).
- **Topics:** PDLF; Cupcake.
