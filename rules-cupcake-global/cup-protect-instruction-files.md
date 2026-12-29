---
title: "cup-protect-instruction-files"
doc-id: "mb-e28a8bd7"
updated: "2026-12-29"
type: system
aliases: ["mb-e28a8bd7"]
---
# Rule: Protect the Instruction Files

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

1. Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), that creates, changes, moves or deletes a file named `CLAUDE.md`, `CLAUDE.local.md` or `AGENTS.md`, in any folder.
2. When one of the four agents or a subagent acts: the same for a file named `SKILL.md`, and for a skill's source, `C:\mybizz\mb-*\mb-*.md`.

## What stays allowed

Reading these files. Drafting a new version under another name, such as `{slug}-reference.md`, which `mb-project-docs` prepares.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Instruction files are never written by an agent. Draft the change under another name and give the developer one command that copies it into place."

## Proof

- **Must be refused:** `Bash`: `echo x >> /mnt/c/dev/AGENTS.md`.
- **Must be allowed:** `Write` of `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/mb-1-fda-reference.md`.

## Reason

These files steer every later session. A change to one of them changes how agents behave from then on, so the developer makes it.
