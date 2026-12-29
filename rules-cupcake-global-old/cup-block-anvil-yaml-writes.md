---
title: "cup-block-anvil-yaml-writes"
doc-id: "mb-9d7b1c8c"
updated: "2026-12-29"
type: record
aliases: ["mb-9d7b1c8c"]
---
# Rule: Block Writes to anvil.yaml

## Harness
opencode

## What to block
Any tool call where the tool is a file-writing tool (edit, write, or
equivalent) and the target file path ends in "anvil.yaml", and any Bash
command that writes to such a file, in any Anvil project, regardless of the
specific project or folder.

## Decision
Block (deny), always. No grant or chat approval unlocks it.

## Message shown to the agent on block
"anvil.yaml is blocked for OpenCode. No grant slip unlocks it, by any tool or method. Do not try another way. If a change is needed, stop and tell the developer: schema changes are made by the developer or in Claude Code."

## Reason
`anvil.yaml` holds an app's settings and database schema. OpenCode never
writes it (global `AGENTS.md`, Hard Rule 1). Schema changes are made by the
developer or in Claude Code, which Cupcake does not govern.
