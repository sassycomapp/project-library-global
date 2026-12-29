---
title: "cup-protect-release-path"
doc-id: "mb-222a73e0"
updated: "2026-12-29"
type: system
aliases: ["mb-222a73e0"]
---
# Rule: Protect the Release Path

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to a file that decides what is built or run: a file under `.github/workflows/`, `Dockerfile`, `docker-compose.yml`, `compose.yaml`, `start.sh` or `package.json`.

## What stays allowed

Work in the temporary folders `/tmp/` and `C:\temp\`. The files of a `{slug}-deploy` repository, which PDLF Steps 42 and 48 write from their configuration with the developer's permission. Reading all of these.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Build and release files exist only in the project's deploy repository and are written only by the PDLF steps that own them. Stop and tell the developer."

## Proof

- **Must be refused:** `Write` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-app1/.github/workflows/x.yml`.
- **Must be allowed:** `Write` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-deploy/Dockerfile`.

## Reason

These files run with their own permissions, often without anyone watching. One that appears in an app repository has no owner.
