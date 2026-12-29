---
title: "cup-knowledge-graph-upkeep"
doc-id: "mb-3529212c"
updated: "2026-12-29"
type: system
aliases: ["mb-3529212c"]
---
# Rule: Only the Librarian Keeps the Knowledge Graph

## Harness

claude

## Who it governs

`controller`, `orchestrator`, `qc` and every subagent.

## Needed before it is compiled

The four agents are installed under the names `controller`, `orchestrator`, `librarian` and `qc`, and PDLF runs through them.

## What to block

1. Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to `docmap.md` or `sysmap.md` in `C:\mybizz\mybizz-os-docs\os-reference-docs\`, and to any file of the Librarian's catalogue.
2. Running `build-docmap.py`, `build-sysmap.py` or `sync-gbrain.sh`.
3. In every session, the Librarian's included: writing or changing the value of `doc-id` or `updated` in a document.

## What stays allowed

The Librarian: items 1 and 2. An author who writes a new document with its own `## Links` section. `mb-doc-check`, which writes `doc-id` and `updated` at commit.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"The maps, the catalogue and the index are kept by the Librarian alone, and doc-id and updated are written only by mb-doc-check. Tell the Librarian what changed."

## Proof

- **Must be refused:** `orchestrator` runs `python3 /mnt/c/mybizz/scripts/build-sysmap.py`.
- **Must be allowed:** `librarian` runs `python3 /mnt/c/mybizz/scripts/build-sysmap.py`.

## Reason

The catalogue is complete only if one agent answers for it. A code written by hand could give two documents one identity.
