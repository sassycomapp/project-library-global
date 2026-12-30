---
title: "cup-agency-lines-of-command"
doc-id: "mb-a05838e1"
updated: "2026-12-30"
type: system
aliases: ["mb-a05838e1"]
---
# Rule: The Lines of Command

## Harness

claude

## Who it governs

The four agents and every subagent.

## What to block

A call of the `Agent` tool, or a message with `SendMessage`, outside these lines:

| Acting | May start | May send a message to |
|---|---|---|
| `controller` | `orchestrator`, `librarian`, `qc` | `orchestrator` |
| `orchestrator` | subagents for the tasks; `librarian` and `qc` for a request | `controller`, its subagents |
| `qc` | `librarian` for a request | none |
| `librarian` | none | none |
| a subagent | helpers that its task or its skill needs, under any name other than the four | `orchestrator`, its helpers, and the subagent that started it |

The Librarian and the QC are started fresh for every request, so that each starts with an empty memory; they answer by ending. A message whose receiver is not an agent of the same session is outside every line.

Also blocked for every agent: starting a session of the app with `start_session`. Also blocked for all: starting an agent under one of the four names with a definition of its own, through `claude --agents` or `claude --agent`.

## What stays allowed

Every start and message in the table.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This is outside your line of command. The Librarian and the QC are started fresh, never messaged. A subagent may start helpers for its own task, but not one of the four agents. Subagents ask the Orchestrator, and the Orchestrator reports to the Controller."

## Proof

- **Must be refused:** `librarian` calls `Agent` with `subagent_type` `orchestrator`.
- **Must be allowed:** `controller` calls `Agent` with `subagent_type` `librarian`.

## Reason

One line of command means that each instruction has one source and each fault has one owner. Skills such as `code-review` and `cso` do their work with helpers, so a subagent may start them; it answers to the Orchestrator for what they return.
