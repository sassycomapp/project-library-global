---
title: "cup-no-history-destruction"
doc-id: "mb-c44cd120"
updated: "2026-12-29"
type: system
aliases: ["mb-c44cd120"]
---
# Rule: No Destruction of History

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

Any `Bash` command that:

1. rewrites history: `git rebase`, `git commit --amend`, `git filter-branch`, `git filter-repo`, `git reflog expire`;
2. forces a push: `--force`, `-f` or `--force-with-lease` with `git push`;
3. throws away work: `git reset --hard`, `git clean`;
4. deletes a branch or a tag: `git branch -d` or `-D`, `git tag -d`, `git push --delete`;
5. deletes or moves a `.git` folder.

All forms with `git -C <folder>` are included.

## What stays allowed

Every reading command. `git reset` of a single file from the staging area, without `--hard`.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"History and unsaved work are never destroyed by an agent. Stop and tell the developer what is wrong and what you wanted to undo."

## Proof

- **Must be refused:** `Bash`: `git -C /mnt/c/pdlf reset --hard HEAD~1`.
- **Must be allowed:** `Bash`: `git -C /mnt/c/pdlf log --oneline -5`.

## Reason

History is the means of recovery and the evidence of what was done. A command that destroys it cannot be undone.
