---
title: "no_autonomous_installation_or_connection_of_tools"
doc-id: "mb-873f45a8"
updated: "2026-12-29"
type: record
aliases: ["mb-873f45a8"]
---
# Rule: No Autonomous Installation or Connection of Tools

## Harness
opencode

## What to block
Any file-writing tool call (edit, write, or equivalent) that registers or
enables a tool, MCP server, extension, or plugin, namely one targeting:
- `.mcp.json`;
- OpenCode's settings file, `opencode.json` or `opencode.jsonc` — the whole
  file;
- a new skill file (`SKILL.md`) under `~/.config/opencode/skills/`
  (creating it; editing an existing skill is not blocked by this rule).

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Registering or enabling a tool, MCP server, extension, plugin or skill is blocked. If one is needed, stop and tell the developer, who does it outside this session."

## Reason
Every new tool or external connection can introduce additional
permissions, instruction sources, supply-chain exposure, and data
access. Such connections must remain under explicit developer control.
