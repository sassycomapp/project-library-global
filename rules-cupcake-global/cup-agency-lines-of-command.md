---
title: "cup-agency-lines-of-command"
doc-id: "mb-a05838e1"
updated: "2026-12-29"
type: system
aliases: ["mb-a05838e1"]
---
# Rule: The Lines of Command

## Harness

claude

## Who it governs

The four agents and every subagent.

## Needed before it is compiled

The four agents are installed under the names `controller`, `orchestrator`, `librarian` and `qc`, and PDLF runs through them.

## What to block

A call of the `Agent` tool, or a message with `SendMessage`, outside these lines:

| Acting | May start | May send a message to |
|---|---|---|
| `controller` | `orchestrator`, `librarian`, `qc` | the same three |
| `orchestrator` | subagents for the tasks; `librarian` and `qc` for a request | `controller`, `librarian`, `qc`, its subagents |
| `qc` | `librarian` for a request | `controller`, `orchestrator`, `librarian` |
| `librarian` | none | `controller`, `orchestrator`, `qc` |
| a subagent | helpers that its task or its skill needs, under any name other than the four | `orchestrator`, its helpers |

Also blocked for every agent except the `controller` and the `orchestrator`: starting a session with `start_session`. Also blocked for all: starting an agent under one of the four names with a definition of its own, through `claude --agents` or `claude --agent`.

## What stays allowed

Every start and message in the table.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This is outside your line of command. A subagent may start helpers for its own task, but not one of the four agents. Subagents ask the Orchestrator, and the Orchestrator reports to the Controller."

## Proof

- **Must be refused:** `librarian` calls `Agent` with `subagent_type` `orchestrator`.
- **Must be allowed:** `controller` calls `Agent` with `subagent_type` `librarian`.

## Reason

One line of command means that each instruction has one source and each fault has one owner. Skills such as `code-review` and `cso` do their work with helpers, so a subagent may start them; it answers to the Orchestrator for what they return.
