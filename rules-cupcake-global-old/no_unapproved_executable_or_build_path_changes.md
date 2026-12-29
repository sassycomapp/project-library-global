---
title: "no_unapproved_executable_or_build_path_changes"
doc-id: "mb-adc0b885"
updated: "2026-12-29"
type: record
aliases: ["mb-adc0b885"]
---
# Rule: No Unapproved Executable or Build-Path Changes

## Harness
opencode

## What to block
Any file-writing tool call (edit, write, or equivalent) targeting a
known executable-infrastructure file — a CI/CD workflow file (e.g.
`.github/workflows/*`), a `Dockerfile`, a deployment configuration file,
or `package.json`.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Executable and build-path infrastructure is blocked. If a change is needed, stop and tell the developer, who makes it outside this session."

## Reason
Executable infrastructure can alter what runs, when it runs, and with
what permissions. This rule blocks writes to the whole file at these
known paths. It does not separately distinguish a change to, for
example, `package.json`'s lifecycle-script section from any other
change within that same file — that level of content-specific detection
is a real, stated limitation, not attempted here.
