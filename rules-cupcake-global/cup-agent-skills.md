---
title: "cup-agent-skills"
doc-id: "mb-0dbcf8ae"
updated: "2026-12-29"
type: system
aliases: ["mb-0dbcf8ae"]
---
# Rule: Each Agent Uses Its Own Skills

## Harness

claude

## Who it governs

The four agents and every subagent.

## Needed before it is compiled

The four agents are installed under the names `controller`, `orchestrator`, `librarian` and `qc`, and PDLF runs through them.

## What to block

A call of the `Skill` tool, or a `Read` of the skill's `SKILL.md`, for a skill that belongs to another:

| Skills | Only for |
|---|---|
| `mb-step-breakdown`, `mb-agent-direction`, `mb-run-monitor`, `mb-fault-correction`, `mb-developer-report` | `controller` |
| `mb-catalogue`, `mb-extract`, `mb-map-keeper`, `mb-project-docs`, `mb-sysdoc-creator`, `mb-submit-memory` | `librarian` |
| `pdlf-init`, `mb-task-assignment`, `mb-correction-round`, `mb-ledger-record`, `mb-planned-stop` | `orchestrator` |
| `mb-acceptance-criteria`, `mb-output-inspection`, `mb-findings-report`, `mb-task-release`, `mb-fault-tracing`, `mb-sentinel-review` | `qc` |
| `mb-compile-rules` | the developer |

The four agents use no skill outside their own row. A subagent uses none of the skills in this table.

## What stays allowed

In the developer's own session, every skill. For a subagent, the production skills the Orchestrator names in the task, such as `mb-form-builder` and Anvil's skills.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This skill belongs to another agent. Do your own part with your own skills, and pass the rest along your line of command."

## Proof

- **Must be refused:** `orchestrator` calls `Skill` with `mb-task-release`.
- **Must be allowed:** `qc` calls `Skill` with `mb-task-release`.

## Reason

The skill says how a duty is done. An agent that can borrow another's skill can take over its duty, and with it the check on its own work.
