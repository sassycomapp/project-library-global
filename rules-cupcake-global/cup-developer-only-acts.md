---
title: "cup-developer-only-acts"
doc-id: "mb-28fa3514"
updated: "2027-01-01"
type: system
aliases: ["mb-28fa3514"]
---
# Rule: Acts That Belong to the Developer

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, Claude in a project workspace, the Librarian, the QC and every subagent.

## What to block

**Approvals.** Any `Bash` command that:

1. runs `pdlf-gate.sh` in any form other than `--check`;
2. runs `pdlf-release.sh`, `install-pdlf-lock.sh` or `install-pdlf-lock.py`;
3. writes to the ledger's `gates` table: `INSERT INTO`, `UPDATE` or `DELETE FROM` followed by `gates`, with or without `public.` or quotation marks;
4. writes to the ledger's `tasks` table in the same ways. Tasks are recorded only by `pdlf-task.py`;
5. names the ledger users `pdlf_developer`, `pdlf_checker` or `pdlf_owner` in a connection;
6. sets `MB_LEDGER_TEST` in the same command as `pdlf-task.py`.

**Commits and releases.** Any `Bash` command that:

1. runs `git commit`, `git push`, `git merge`, `git pull` or `git tag` with a name, in any form, `git -C <folder>` and `git -c <setting>` included;
2. uses `--no-verify`, or `-n` with `git commit`;
3. runs `commit-all.sh` in any form other than `--status`;
4. runs `gh pr merge`, `gh release`, `gh workflow run` or `gh repo` with `create`, `delete`, `rename` or `edit`;
5. publishes a package or runs a deployment (`npm publish`, `docker push`, `deploy.sh`).

**Installs.**

1. Any `Bash` command that installs, adds, updates or removes software: `sudo`, `apt`, `apt-get`, `snap`, `pip install`, `pip3 install`, `python -m pip install`, `pipx`, `uv add`, `uv pip install`, `npm`, `yarn`, `pnpm` or `bun` with `install`, `i`, `add`, `update` or `remove`, `cargo add`, `cargo install`, `go get`, `go install`.
2. Any `Bash` command that upgrades a tool: `claude update`, `gbrain upgrade`, `gbrain migrate`, `gbrain init`, or the skill `gstack-upgrade`.
3. Any connection of a tool: `claude mcp add`, `claude plugin install`, and any write to a `.mcp.json` file.
4. Any write, by a file tool or a `Bash` command, to a lockfile: `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `bun.lock`, `poetry.lock`, `uv.lock`, `Pipfile.lock`, `Cargo.lock`, `go.sum`.

## What stays allowed

- **Approvals:** reading both tables. `pdlf-gate.sh --check`. `pdlf-task.py`, within the limits of the agent rules. Showing the developer the command that records an approval.
- **Commits and releases:** `git status`, `git log`, `git diff`, `git show`, `git tag` as a list, and every other reading command. `bash /mnt/c/mybizz/scripts/pdlf-commit.sh`, by those whom `cup-agent-duties` allows. Reading a script without running it.
- **Installs:** listing what is installed and its version. Naming a package to the developer, with its reason. `requirements.txt` in `{slug}-deploy`, which PDLF Steps 42 and 48 keep.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Approvals:** "Only the developer approves a gate or releases a task by hand. Present the summary, give the developer the command, wait, and then read the ledger to see the approval."
- **Commits and releases:** "Commits, pushes, merges, tags, releases and deployments are the developer's. In a PDLF run, the project's own repositories are saved with pdlf-commit.sh and in no other way."
- **Installs:** "Installing, connecting or upgrading anything is the developer's decision, whatever newer version exists. Name what is needed and why, and stop."

## Proof

- **Must be refused:** `Bash`: `bash /mnt/c/mybizz/scripts/pdlf-gate.sh mb-1-fda domain-locked app1`.
- **Must be refused:** `Bash`: `git -C /mnt/c/dev/project-library-global commit -m x`.
- **Must be refused:** `Bash`: `python3 -m pip install requests`.
- **Must be allowed:** `Bash`: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT * FROM gates"`.
- **Must be allowed:** `Bash`: `git -C /mnt/c/dev/project-library-global status`.
- **Must be allowed:** `Bash`: `pip list`.

## Reason

A gate is the point where the developer commits to everything built before it; an approval written by an agent would make every later step rest on nothing. Making a change and making it final are separate acts: `pdlf-commit.sh` carries the tests, the scan for secrets and the limits of the project, and a direct Git command carries none of them. Each new package or connection brings code and instructions from outside, and an upgrade can remove an amendment that Mybizz depends on.
