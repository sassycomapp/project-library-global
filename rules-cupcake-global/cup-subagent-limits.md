---
title: "cup-subagent-limits"
doc-id: "mb-401a3ed4"
updated: "2026-12-30"
type: system
aliases: ["mb-401a3ed4"]
---
# Rule: The Limits of a Subagent

## Harness

claude

## Who it governs

Every subagent: a call that carries an `agent_id`, made by an agent under any name other than the four.

## Needed before it is compiled

The four agents are installed under the names `controller`, `orchestrator`, `librarian` and `qc`, and PDLF runs through them.

## What to block

1. `pdlf-sql.sh`, `pdlf-commit.sh`, and `pdlf-task.py` with anything but `start`, `check` and `show`.
2. Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to a step's `tasks\` or `librarian\` folder, to the devlog, or to `step-progress-log.md`.
3. `start_session`, and the question tool `AskUserQuestion`.

## What stays allowed

Starting its own task in the ledger with `pdlf-task.py start`. The work of the task: the project's app repositories, the step's outputs and the project library, within `cup-project-write-boundary`. Running the project's tests. Starting helpers, as `cup-agency-lines-of-command` sets out; a helper is itself a subagent and has the same limits.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"A subagent does the one task it was given, with helpers where it needs them. It does not record, release or save, and it does not question the developer. End with the result, or with what is missing, and the Orchestrator takes it further."

## Proof

- **Must be refused:** A subagent runs `bash /mnt/c/mybizz/scripts/pdlf-commit.sh mb-1-fda mb-1-fda-app1 "x"`.
- **Must be allowed:** A subagent edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/server_code/x.py`.

## Reason

The one who does the work is the one with the most reason to call it finished. Recording and releasing are therefore in other hands.
