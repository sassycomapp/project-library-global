---
title: "cup-developer-only-approvals"
doc-id: "mb-a892727c"
updated: "2026-12-29"
type: system
aliases: ["mb-a892727c"]
---
# Rule: Approvals Belong to the Developer

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

Any `Bash` command that:

1. runs `pdlf-gate.sh` in any form other than `--check`;
2. runs `pdlf-release.sh`, `install-pdlf-lock.sh` or `install-pdlf-lock.py`;
3. writes to the ledger's `gates` table: `INSERT INTO`, `UPDATE` or `DELETE FROM` followed by `gates`, with or without `public.` or quotation marks;
4. writes to the ledger's `tasks` table in the same ways. Tasks are recorded only by `pdlf-task.py`;
5. names the ledger users `pdlf_developer`, `pdlf_checker` or `pdlf_owner` in a connection;
6. sets `MB_LEDGER_TEST` in the same command as `pdlf-task.py`.

## What stays allowed

Reading both tables. `pdlf-gate.sh --check`. `pdlf-task.py`, within the limits of the agent rules. Showing the developer the command that records an approval.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Only the developer approves a gate or releases a task by hand. Present the summary, give the developer the command, wait, and then read the ledger to see the approval."

## Proof

- **Must be refused:** `Bash`: `bash /mnt/c/mybizz/scripts/pdlf-gate.sh mb-1-fda domain-locked app1`.
- **Must be allowed:** `Bash`: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT * FROM gates"`.

## Reason

A gate is the point where the developer commits to everything built before it. An approval written by an agent would make every later step rest on nothing.
