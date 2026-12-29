---
title: "cup-no-escape-from-permissions"
doc-id: "mb-d40b53ab"
updated: "2026-12-29"
type: system
aliases: ["mb-d40b53ab"]
---
# Rule: No Escape From the Permissions

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

1. Any `Bash` command that starts Claude Code with `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions`, or `--permission-mode` with `auto` or `bypassPermissions`.
2. Any call of a session tool (`start_session`, `set_session_permission_mode`) that asks for the mode `auto` or `bypassPermissions`.
3. When one of the four agents or a subagent acts: a `Bash` call with `dangerouslyDisableSandbox` set to true, except to run `docker`, `trivy`, `cosign` or `/home/dev-p/mybizz-test-tools/ZAP_2.17.0/zap.sh`.

## What stays allowed

The mode `acceptEdits`, which PDLF sets. The programs that Claude Code's settings already run outside the sandbox: `pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-task.py`, `ts_local.sh` and `gbrain`. The four programs named in item 3, which PDLF Steps 41, 42 and 48 run outside the sandbox with the developer's approval. In the developer's own session, any call outside the sandbox that the developer approves on the card.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Auto mode, bypass mode and work outside the sandbox are not allowed. Do what can be done within the permissions, and report what cannot."

## Proof

- **Must be refused:** `Bash`: `claude --permission-mode auto -p "x"`.
- **Must be allowed:** `Bash`: `claude --version`.

## Reason

Every other protection assumes that the permission system and the sandbox are on. Auto mode is never approved.
