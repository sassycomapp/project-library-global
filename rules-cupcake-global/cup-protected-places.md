---
title: "cup-protected-places"
doc-id: "mb-309598fe"
updated: "2026-12-29"
type: system
aliases: ["mb-309598fe"]
---
# Rule: Protected Places

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to:

1. an App 2 repository, `C:\dev\dev-{slug}\{slug}-app2\`;
2. the root of the `C:` drive, meaning a file or folder made directly in `C:\`;
3. a third-party copy: `C:\mybizz\anvil-agent-references\`, `gstack\`, `archify\`, `minimax-skills\`, `matt-pocock-skills-source\`, and `/home/dev-p/gbrain/`;
4. `C:\data-mybizz-mgt\tools and apps\` and `C:\data-mybizz-mgt\creative\`.

Also blocked: deleting, moving or renaming a whole repository or one of the folders `C:\mybizz`, `C:\pdlf`, `C:\dev` and `C:\data-mybizz-mgt`.

## What stays allowed

Reading all of these. Running a skill that is installed from a third-party copy.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This place is protected. App 2 changes only by a release, third-party copies are read-only, and the other places are the developer's. Stop and tell the developer."

## Proof

- **Must be refused:** `Edit` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-app2/server_code/x.py`.
- **Must be allowed:** `Edit` of `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-app1/server_code/x.py`.

## Reason

App 2 is the master template that every client instance depends on, so a stray edit there reaches every client. A change in a third-party copy is lost at its next update.
