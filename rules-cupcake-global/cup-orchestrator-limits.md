---
title: "cup-orchestrator-limits"
doc-id: "mb-cfaeedf6"
updated: "2026-12-30"
type: system
aliases: ["mb-cfaeedf6"]
---
# Rule: The Limits of the Orchestrator

## Harness

claude

## Who it governs

`orchestrator`.

## Needed before it is compiled

The four agents are installed under the names `controller`, `orchestrator`, `librarian` and `qc`, and PDLF runs through them. `pdlf-task.py` accepts `sheet` from the `orchestrator`.

## What to block

1. Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to an app repository (`{slug}-app1`, `{slug}-app3`, `mb-5-mgmt`) or to `{slug}-deploy`.
2. A write to a task map, the criteria (`task-{nn}-criteria.yaml`) or a verdict (`task-{nn}-verdict.yaml`) in a step's `tasks\` folder, or to anything in a step's `librarian\` folder.
3. `pdlf-task.py` with anything but `sheet`, `show`, `check` and `progress`.

## What stays allowed

Writing the ledger's `steps` rows with `pdlf-sql.sh`, the devlog, the receipts and the handovers. The job sheet of a task, and `pdlf-task.py` with `sheet`, `show`, `check` and `progress`. `pdlf-commit.sh`, which only the Orchestrator runs.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"The Orchestrator assigns, records and reports. The work is a subagent's, the task map is the Controller's, and the release is the QC's."

## Proof

- **Must be refused:** `orchestrator` runs `python3 /mnt/c/mybizz/scripts/pdlf-task.py close SHEET`.
- **Must be allowed:** `orchestrator` runs `python3 /mnt/c/mybizz/scripts/pdlf-task.py show mb-1-fda app1`.

## Reason

The Orchestrator answers for the run being finished, so it must not be the one who decides that the work is good enough.
