---
title: "cup-librarian-limits"
doc-id: "mb-7aadd798"
updated: "2026-12-30"
type: system
aliases: ["mb-7aadd798"]
---
# Rule: The Limits of the Librarian

## Harness

claude

## Who it governs

`librarian`.

## Needed before it is compiled

The four agents are installed under the names `controller`, `orchestrator`, `librarian` and `qc`, and PDLF runs through them.

## What to block

1. Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to anything other than a document or a catalogue file in a documentation repository. App repositories and `{slug}-deploy` are always blocked, and so is `pdlf-outputs\`, except an extract, a file whose name ends with `-extract.md`, in a step's `librarian\` folder.
2. `pdlf-sql.sh` with a command that writes; `pdlf-task.py` with anything but `show`; `pdlf-commit.sh`.
3. The `Agent` tool, for any agent.

## What stays allowed

Reading and searching every library. The extracts of tasks and questions. The maps, the catalogue, the Links sections and the documents that its own skills keep. `mb-submit-memory`. `WebSearch` and `WebFetch`, which `mb-sysdoc-creator` needs to read an issuer's own documents.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"The Librarian keeps and supplies knowledge. It does not build, record, inspect or direct. Answer from the documents, or answer that no source exists."

## Proof

- **Must be refused:** `librarian` edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/client_code/x.py`.
- **Must be allowed:** `librarian` edits the Links section of a document in `/mnt/c/dev/project-library-global/specifications-global/`.

## Reason

The body of knowledge is closed: an answer comes from the documents or there is none. An agent that also builds would bend the rules it supplies to the work it wants to finish.
