---
title: "cup-protected-places"
doc-id: "mb-309598fe"
updated: "2027-01-01"
type: system
aliases: ["mb-309598fe"]
---
# Rule: Protected Places

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, Claude in a project workspace, the Librarian, the QC and every subagent.

## What to block

A write is one by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or by a `Bash` command that writes: `>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing.

**Places.** A write to:

1. an App 2 repository, `C:\dev\dev-{slug}\{slug}-app2\`;
2. the root of the `C:` drive, meaning a file or folder made, moved or deleted directly in `C:\`, the folders `C:\mybizz`, `C:\pdlf`, `C:\dev` and `C:\data-mybizz-mgt` themselves included;
3. a third-party copy: `C:\mybizz\anvil-agent-references\`, `gstack\`, `archify\`, `minimax-skills\`, `matt-pocock-skills-source\`, and `/home/dev-p/gbrain/`;
4. `C:\data-mybizz-mgt\tools and apps\` and `C:\data-mybizz-mgt\creative\`.

**anvil.yaml.** On any file named `anvil.yaml`, outside the temporary folders `/tmp/` and `C:\temp\`:

1. an `Edit` or `MultiEdit` whose old and new text differ in a line that holds `dependencies:`, `dep_id:`, `resolution_hints:`, `app_id:`, `version_tag:` or `package_name:`;
2. a `Write` of the whole file;
3. a `Bash` command that writes to the file.

**Release files.** A write to a file that decides what is built or run: a file under `.github/workflows/`, `Dockerfile`, `docker-compose.yml`, `compose.yaml`, `start.sh` or `package.json`.

## What stays allowed

Reading all of these. Running a skill that is installed from a third-party copy. An `Edit` of the tables (`db_schema`) or the sign-in settings in `anvil.yaml`; `pol-anvil-platform` requires Anvil's `anvil-yaml` skill for it, which the QC checks. `anvil --json validate anvil.yaml`. For the release files: work in the temporary folders `/tmp/` and `C:\temp\`, and the files of a `{slug}-deploy` repository, which PDLF Steps 42 and 48 write from their configuration with the developer's permission.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Places:** "This place is protected. App 2 changes only by a release, third-party copies are read-only, and the other places are the developer's. Stop and tell the developer."
- **anvil.yaml:** "In anvil.yaml an agent changes only tables and the sign-in settings, one edit at a time, with the anvil-yaml skill. Dependencies are changed by the developer in the Anvil editor."
- **Release files:** "Build and release files exist only in the project's deploy repository and are written only by the PDLF steps that own them. Stop and tell the developer."

## Proof

- **Must be refused:** `Edit` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-app2/server_code/x.py`.
- **Must be refused:** `Edit` of an `anvil.yaml` that changes `version_tag: v0.7.0` to `version_tag: v0.8.0`.
- **Must be refused:** `Write` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-app1/.github/workflows/x.yml`.
- **Must be allowed:** `Edit` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-app1/server_code/x.py`.
- **Must be allowed:** `Edit` of an `anvil.yaml` that adds a column under `db_schema`.
- **Must be allowed:** `Write` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-deploy/Dockerfile`.

## Reason

App 2 is the master template that every client instance depends on, so a stray edit there reaches every client. A change in a third-party copy is lost at its next update. A changed dependency alters what the whole app runs on, and rewriting the whole `anvil.yaml` could change one unseen. Release files run with their own permissions, often without anyone watching.
