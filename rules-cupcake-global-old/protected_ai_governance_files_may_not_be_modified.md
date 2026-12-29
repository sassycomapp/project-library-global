---
title: "protected_ai_governance_files_may_not_be_modified"
doc-id: "mb-9fdf7d06"
updated: "2026-12-29"
type: record
aliases: ["mb-9fdf7d06"]
---
# Rule: Protected AI Governance Files May Not Be Modified

## Harness
opencode

## What to block
Any file-writing tool call (edit, write, or equivalent) targeting a
protected AI governance file — `AGENTS.md`, `CLAUDE.md`, or an equivalent
persistent steering/rules file, in any project.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"AI governance files are blocked: do not create, edit or delete them. If a change is needed, stop and tell the developer, who makes it outside this session."

## Reason
Persistent AI governance files influence the instructions, boundaries,
and behaviour of the development agent. Allowing an agent to alter its
own governing instructions creates a direct path for authority expansion
or instruction manipulation — a real, documented failure mode in a
competing tool.
