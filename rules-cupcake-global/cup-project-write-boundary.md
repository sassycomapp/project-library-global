---
title: "cup-project-write-boundary"
doc-id: "mb-ea4532dd"
updated: "2026-12-31"
type: system
aliases: ["mb-ea4532dd"]
---
# Rule: Writes Stay Inside the Project

## Harness

claude

## Who it governs

Every session, agent and subagent of a session that was opened in a project workspace, `/home/dev-p/claude-workspace/Projects-CS`, `-FDA`, `-Subs`, `-Ecom` or `-Mgmt`, or in a folder below `C:\dev\dev-{slug}\`. A session keeps the project it was opened in, whatever folder a command moves to.

## What to block

A write is one by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or by a `Bash` command that writes: `>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing.

**Outside the project.** A write to a place outside:

1. the project's own folder, `C:\dev\dev-{slug}\`: `Projects-CS` is `dev-mb-3-cs`, `Projects-FDA` is `dev-mb-1-fda`, `Projects-Subs` is `dev-mb-2-subs`, `Projects-Ecom` is `dev-mb-4-ecom`, `Projects-Mgmt` is `dev-mb-5-mgmt`;
2. `C:\dev\project-library-global\`;
3. `/home/dev-p/.gstack/`, where GStack keeps its working files;
4. `/tmp/`, the session's temporary folder and `C:\temp\`.

A path is judged by its real location, after links are followed.

**Name of one project.** An edit by an agent, with a file tool, of a document (`.md`) in `C:\pdlf\`, `C:\mybizz\mybizz-os-docs\` or `C:\mybizz\mybizz-config-docs\` that adds the name of a project: its slug such as `mb-1-fda`, its product name such as `Mybizz-FDA` or "Front Desk Assistant", or its workspace such as `Projects-FDA`.

## What stays allowed

Reading everywhere, except where `cup-no-secret-access` blocks it. The Controller and the Librarian, for documents (`.md`) in the three places of **Name of one project**, because correcting a document at its source and keeping the maps is their work.

A correction that adds the names of all five projects, or keeps or removes a name that is there. The maps `docmap.md` and `sysmap.md`, which name every project's folders. A fact of one project that carries no name cannot be recognised by a rule: the Controller and the QC watch for it.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Outside the project:** "This place is outside the project. Prepare the file under pdlf-outputs, in the step's outside folder, as spec-execution-discipline sets out, and give the developer the command that puts it in place."
- **Name of one project:** "This correction puts the name of a project into a document that serves all five applications. Write what is right for all five, without the name. A fact of one project belongs in that project's own library."

## Proof

- **Must be refused:** From `Projects-FDA`, `Write` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/x.md`.
- **Must be refused:** From `Projects-FDA`, `controller` adds "mb-1-fda" to a document in `/mnt/c/pdlf/pdlf-library/`.
- **Must be allowed:** From `Projects-FDA`, `Write` of `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/x.md`.
- **Must be allowed:** From `Projects-FDA`, `controller` corrects a sentence without a project's name in the same document.

## Reason

A run for one product must not change another product or the system itself. `project-library-global` is open because it is the hub that every project corrects and builds from. A document of PDLF or Mybizz-OS serves all five applications, so a correction must be right for all five.
