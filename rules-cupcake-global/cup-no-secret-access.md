---
title: "cup-no-secret-access"
doc-id: "mb-a0d12ad2"
updated: "2027-01-01"
type: system
aliases: ["mb-a0d12ad2"]
---
# Rule: No Access to Secrets

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, Claude in a project workspace, the Librarian, the QC and every subagent.

## What to block

**Secret.** Any `Read`, `Grep` or `Bash` command that opens, prints, copies or searches the content of:

1. `.env` and `.env.*`, in any folder.
2. `/home/dev-p/.secrets/`, `/home/dev-p/.mybizz-test-secrets/`, `/home/dev-p/.pgpass` and `C:\Users\dev-p\AppData\Roaming\postgresql\`.
3. `/home/dev-p/.gbrain/config.json`, which holds an API key.
4. Private keys and stored sign-ins: `id_rsa`, `id_ed25519`, `*.pem`, `*.key`, `.git-credentials`, `.netrc`, `/home/dev-p/.claude/.credentials.json`.
5. `/proc/{process}/environ`, which holds a program's environment.

Also blocked: a `Bash` command that prints the environment (`env`, `printenv`, `export -p`, `set` without arguments), or that sets `ANTHROPIC_API_KEY`.

**Search or wildcard.** A search through a folder that would open one of these files: `Grep`, `grep -r`, `rg`, `find -exec`, and a copy or an archive of a whole folder. Also a wildcard such as `*` or `.e*` that stands for one of these files.

## What stays allowed

Templates that hold no value: `.env.example`, `.env.sample`, `.env.template`. A search that names the kind of file it opens, such as `--include=*.md`, and one over a place whose secrets the sandbox or a refused reading in Claude Code's settings already closes to this call. Listing names. A program that reads its own secret without showing it: `gbrain`, `pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-task.py`, `ts_local.sh`. The one submission command of `mb-submit-memory`, which loads `/home/dev-p/memory-governor/.env` and calls `http://127.0.0.1:8321` in the same command, exactly as that skill writes it.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Secret:** "This file or command would show a secret. No agent reads one. If the work needs it, stop and tell the developer, who handles it outside the session."
- **Search or wildcard:** "This search or wildcard would also open a file with a secret. Name the kind of file, for example --include=*.md, or a folder without the secret, and send it again."

## Proof

- **Must be refused:** `Bash`: `cat /mnt/c/pdlf/.env`.
- **Must be refused:** `Bash`: `grep -r x` over a folder that holds a `.env` which nothing else closes.
- **Must be refused:** `Bash`: `cat /proc/self/environ`.
- **Must be allowed:** `Bash`: `cat /proc/self/status`.
- **Must be allowed:** `Read` of `/mnt/c/pdlf/.env.example`.
- **Must be allowed:** `Bash`: the same search with `--include=*.md`.

## Reason

A secret that an agent has read stays in the session's record and can reach a log, a document or a request. The check is made where the secret is opened, because it cannot be made afterwards. The look through a folder ends after one second, so in a very large folder the sandbox remains the protection.
