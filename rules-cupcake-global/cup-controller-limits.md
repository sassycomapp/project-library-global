---
title: "cup-controller-limits"
doc-id: "mb-f9226175"
updated: "2026-12-30"
type: system
aliases: ["mb-f9226175"]
---
# Rule: The Limits of the Controller

## Harness

claude

## Who it governs

`controller`.

## Needed before it is compiled

The four agents are installed under the names `controller`, `orchestrator`, `librarian` and `qc`, and PDLF runs through them. `pdlf-task.py` accepts `map` from the `controller`.

## What to block

1. Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to an app repository (`{slug}-app1`, `{slug}-app3`, `mb-5-mgmt`), to `{slug}-deploy`, or to a step's output under `pdlf-outputs\`, except a task map in the step's `tasks\` folder.
2. A write to a job sheet, the criteria (`task-{nn}-criteria.yaml`) or a verdict (`task-{nn}-verdict.yaml`) in a `tasks\` folder, or to anything in a step's `librarian\` folder.
3. `bash /mnt/c/mybizz/scripts/pdlf-sql.sh` with a command that writes; `pdlf-commit.sh`; and `pdlf-task.py` with anything but `map`, `show`, `check` and `progress`.

## What stays allowed

Reading everything that no other rule blocks. `pdlf-task.py` with `map`, `show`, `check` and `progress`. Reading the ledger. Correcting a PDLF or library document at its source.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"The Controller directs. It does not do, record, inspect or release the work of a task. Give this to the Orchestrator or the QC."

## Proof

- **Must be refused:** `controller` edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/server_code/x.py`.
- **Must be allowed:** `controller` writes a task map in `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c23/tasks/`.

## Reason

An agent that directs the work and also does it has nobody above it to see its faults.
