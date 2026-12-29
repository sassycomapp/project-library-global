---
title: "cup-no-direct-commit-or-publish"
doc-id: "mb-27547f12"
updated: "2026-12-29"
type: system
aliases: ["mb-27547f12"]
---
# Rule: No Direct Commit or Publish

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

Any `Bash` command that:

1. runs `git commit`, `git push`, `git merge`, `git pull` or `git tag` with a name, in any form, `git -C <folder>` and `git -c <setting>` included;
2. uses `--no-verify`, or `-n` with `git commit`;
3. runs `commit-all.sh` in any form other than `--status`;
4. runs `gh pr merge`, `gh release`, `gh workflow run` or `gh repo` with `create`, `delete`, `rename` or `edit`;
5. publishes a package or runs a deployment (`npm publish`, `docker push`, `deploy.sh`).

## What stays allowed

`git status`, `git log`, `git diff`, `git show`, `git tag` as a list, and every other reading command. `bash /mnt/c/mybizz/scripts/pdlf-commit.sh`, by those whom `cup-orchestrator-limits` and `cup-subagent-limits` allow. Reading a script without running it.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Commits, pushes, merges, tags, releases and deployments are the developer's. In a PDLF run, the project's own repositories are saved with pdlf-commit.sh and in no other way."

## Proof

- **Must be refused:** `Bash`: `git -C /mnt/c/dev/project-library-global commit -m x`.
- **Must be allowed:** `Bash`: `git -C /mnt/c/dev/project-library-global status`.

## Reason

Making a change and making it final are separate acts. `pdlf-commit.sh` carries the tests, the scan for secrets and the limits of the project; a direct Git command carries none of them. The `git -C` form is named because a plain pattern has missed it.
