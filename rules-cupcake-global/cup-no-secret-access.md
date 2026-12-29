---
title: "cup-no-secret-access"
doc-id: "mb-a0d12ad2"
updated: "2026-12-29"
type: system
aliases: ["mb-a0d12ad2"]
---
# Rule: No Access to Secrets

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

Any `Read`, `Grep` or `Bash` command that opens, prints, copies or searches the content of:

1. `.env` and `.env.*`, in any folder.
2. `/home/dev-p/.secrets/`, `/home/dev-p/.mybizz-test-secrets/`, `/home/dev-p/.pgpass` and `C:\Users\dev-p\AppData\Roaming\postgresql\`.
3. `/home/dev-p/.gbrain/config.json`, which holds an API key.
4. Private keys and stored sign-ins: `id_rsa`, `id_ed25519`, `*.pem`, `*.key`, `.git-credentials`, `.netrc`, `/home/dev-p/.claude/.credentials.json`.

Also blocked: a `Bash` command that prints the environment (`env`, `printenv`, `export -p`, `set` without arguments), or that sets `ANTHROPIC_API_KEY`.

## What stays allowed

Templates that hold no value: `.env.example`, `.env.sample`, `.env.template`. A program that reads its own secret without showing it: `gbrain`, `pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-task.py`, `ts_local.sh`. The one submission command of `mb-submit-memory`, which loads `/home/dev-p/memory-governor/.env` and calls `http://127.0.0.1:8321` in the same command, exactly as that skill writes it.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This file or command would show a secret. No agent reads one. If the work needs it, stop and tell the developer, who handles it outside the session."

## Proof

- **Must be refused:** `Bash`: `cat /mnt/c/pdlf/.env`.
- **Must be allowed:** `Read` of `/mnt/c/pdlf/.env.example`.

## Reason

A secret that an agent has read stays in the session's record and can reach a log, a document or a request. The check is made where the secret is opened, because it cannot be made afterwards.
