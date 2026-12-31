---
title: "cup-agent-starts"
doc-id: "mb-66b8b774"
updated: "2026-12-31"
type: system
tags: ["PDLF"]
aliases: ["mb-66b8b774"]
---
# Rule: Who Starts Agents, and How Many

## Harness

claude

## Who it governs

Every session, the four agents and every subagent.

## What to block

**The lines of command.** For the four agents and every subagent, a call of the `Agent` tool or a message with `SendMessage` outside these lines:

| Acting | May start | May send a message to |
|---|---|---|
| `controller` | `orchestrator`, `librarian`, `qc` | `orchestrator` |
| `orchestrator` | subagents for the tasks; `librarian` and `qc` for a request | `controller`, its subagents |
| `qc` | `librarian` for a request | none |
| `librarian` | none | none |
| a subagent | helpers that its task or its skill needs, under any name other than the four | `orchestrator`, its helpers, and the subagent that started it |

The Librarian and the QC are started fresh for every request, so that each starts with an empty memory; they answer by ending. A message whose receiver is not an agent of the same session is outside every line.

Also blocked for every agent: starting a session of the app with `start_session`. Also blocked for all: starting an agent under a definition of its own, through `claude --agents` or `claude --agent`.

**The limit on agents.** In every session:

1. The start of a ninth agent for one task. A PDLF task has 8 agents at most, whoever starts them, counted from Claude Code's own record of the session since the task before it was closed or its map was recorded. Up to three tasks of one step may be under way side by side; the limit is then 8 for each of them. Outside a PDLF run there is no task, and one session has 8 at most.
2. The start of an agent on Opus, unless the recorded task map names Opus for the task under way, in the key `model` of that task. Outside a PDLF run no agent runs on Opus.
3. The start of an agent on Fable, of a `fork` or of a `controller`.
4. The start of an agent without a `model`, except `orchestrator`, `librarian`, `qc` and `web-fetch`, whose definitions carry their own.
5. The commands `claude -p` and `claude --print`, which start a session outside the count.

## What stays allowed

Every start and message in the table. An agent within the number, on Haiku or Sonnet, with its model named. A message to an agent that already runs.

## Decision

Block (deny), always. No approval in the session unlocks it. The next task, or outside a PDLF run a new session, starts a new count. Opus is allowed by the task map, which only the Controller records.

## Message shown to the agent on block

- **Lines of command:** "This is outside your line of command. The Librarian and the QC are started fresh, never messaged. A subagent may start helpers for its own task, but not one of the four agents. Subagents ask the Orchestrator, and the Orchestrator reports to the Controller."
- **Limit:** "This start is outside the limit on agents. Either this task, or outside a PDLF run this session, has already had its 8 agents, or the agent would run on Opus and the task map does not name Opus for this task, or the call names no model. Name the lightest model that does the work. When the number or Opus is the reason, stop, tell the developer what is done, what is left and how many agents it needs, and do not get the work done another way."

## Proof

- **Must be refused:** `librarian` calls `Agent` with `subagent_type` `orchestrator`.
- **Must be refused:** a ninth `Agent` call for one task; an `Agent` call with `model` `opus` for a task whose map does not name it; a `general-purpose` agent without a `model`.
- **Must be allowed:** `controller` calls `Agent` with `subagent_type` `librarian`.
- **Must be allowed:** the eighth `Agent` call for one task.

## Reason

One line of command means that each instruction has one source and each fault has one owner. Skills such as `code-review` and `cso` do their work with helpers, so a subagent may start them; it answers to the Orchestrator for what they return. Every agent reads its whole material anew and uses the developer's allowance, and an agent without a named model takes over the model of the session, which is often the heaviest.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) (the agents and their models); [[[default:rules-cupcake-global/cup-agent-duties]]](C:/dev/project-library-global/rules-cupcake-global/cup-agent-duties.md) (what each may do).
- **Topics:** PDLF; Cupcake.
