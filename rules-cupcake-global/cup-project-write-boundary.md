---
title: "cup-project-write-boundary"
doc-id: "mb-ea4532dd"
updated: "2026-12-29"
type: system
aliases: ["mb-ea4532dd"]
---
# Rule: Writes Stay Inside the Project

## Harness

claude

## Who it governs

Every session, agent and subagent of a session that was opened in a project workspace, `/home/dev-p/claude-workspace/Projects-CS`, `-FDA`, `-Subs`, `-Ecom` or `-Mgmt`, or in a folder below `C:\dev\dev-{slug}\`. A session keeps the project it was opened in, whatever folder a command moves to.

## What to block

Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to a place outside:

1. the project's own folder, `C:\dev\dev-{slug}\`: `Projects-CS` is `dev-mb-3-cs`, `Projects-FDA` is `dev-mb-1-fda`, `Projects-Subs` is `dev-mb-2-subs`, `Projects-Ecom` is `dev-mb-4-ecom`, `Projects-Mgmt` is `dev-mb-5-mgmt`;
2. `C:\dev\project-library-global\`;
3. `/home/dev-p/.gstack/`, where GStack keeps its working files;
4. `/tmp/`, the session's temporary folder and `C:\temp\`.

A path is judged by its real location, after links are followed.

## What stays allowed

Reading everywhere, except where `cup-no-secret-access` blocks it. The Controller and the Librarian, for documents (`.md`) in `C:\pdlf\`, `C:\mybizz\mybizz-os-docs\` and `C:\mybizz\mybizz-config-docs\`, because correcting a document at its source and keeping the maps is their work.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This place is outside the project. Prepare the file under pdlf-outputs, in the step's outside folder, as spec-execution-discipline sets out, and give the developer the command that puts it in place."

## Proof

- **Must be refused:** From `Projects-FDA`, `Write` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/x.md`.
- **Must be allowed:** From `Projects-FDA`, `Write` of `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/x.md`.

## Reason

A run for one product must not change another product or the system itself. `project-library-global` is open because it is the hub that every project corrects and builds from.
