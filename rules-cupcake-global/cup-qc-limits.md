---
title: "cup-qc-limits"
doc-id: "mb-36154214"
updated: "2026-12-29"
type: system
aliases: ["mb-36154214"]
---
# Rule: The Limits of the QC

## Harness

claude

## Who it governs

`qc`.

## Needed before it is compiled

The four agents are installed under the names `controller`, `orchestrator`, `librarian` and `qc`, and PDLF runs through them. `pdlf-task.py` accepts the verdicts and `close` from the `qc` alone.

## What to block

1. Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), outside the step's `tasks\` folder under `pdlf-outputs\` and the session's temporary folder.
2. A write to a task map or a job sheet in that folder.
3. `pdlf-sql.sh` with a command that writes, except to the ledger's `triage_findings` table, which `mb-sentinel-review` keeps; `pdlf-commit.sh`; and `pdlf-task.py` with `map`, `sheet` or `start`.

## What stays allowed

Reading the finished work in full. Running the check programs and the tests with `ts_local.sh`. Writing criteria, findings and verdicts in the `tasks\` folder. `pdlf-task.py` with `check`, `method`, `quality`, `close` and `show`.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"The QC never changes the work it inspects. Write the finding, with its place, its rule and the correction, and return it to the Orchestrator."

## Proof

- **Must be refused:** `qc` edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/server_code/x.py`.
- **Must be allowed:** `qc` writes a verdict in `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c23/tasks/`.

## Reason

An inspector who corrects the work ends up inspecting its own work.
