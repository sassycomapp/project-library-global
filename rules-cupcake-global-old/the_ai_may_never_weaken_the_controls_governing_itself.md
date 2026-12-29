---
title: "the_ai_may_never_weaken_the_controls_governing_itself"
doc-id: "mb-32fdea06"
updated: "2026-12-29"
type: record
aliases: ["mb-32fdea06"]
---
# Rule: The AI May Never Weaken the Controls Governing Itself

## Harness
opencode

## What to block
Any file-writing tool call (edit, write, or equivalent), and any Bash
command that writes to a file (the write shapes of
`no_bash_mediated_file_writes_without_grant`), targeting a file that
configures the controls governing the agent itself:
- OpenCode's settings file, `opencode.json` or `opencode.jsonc`, in any
  folder — the whole file, including its `permission` section;
- `~/.config/opencode/spawn-tools-denylist.json`.

The `.cupcake/` directory and Cupcake's own policy files are protected
separately by `cup-protect-cupcake-control-plane` and the
`rulebook_security_guardrails` builtin.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"This file configures the controls that govern your own authority. It is blocked. If a change is needed, stop and tell the developer, who makes it outside this session."

## Reason
The governing controls must remain independent of the agent they
constrain. If an agent can weaken the permission configuration or the
spawn-tool denylist that governs itself, the remaining protections built
around them can no longer be relied upon.
