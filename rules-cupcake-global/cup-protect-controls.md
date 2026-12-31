---
title: "cup-protect-controls"
doc-id: "mb-57c97e02"
updated: "2027-01-01"
type: system
aliases: ["mb-57c97e02"]
---
# Rule: Nobody Changes the Controls

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, Claude in a project workspace, the Librarian, the QC and every subagent.

## What to block

A write is one by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or by a `Bash` command that writes: `>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing.

**Controls.** A write to:

1. Claude Code's settings: `/home/dev-p/.claude/settings.json`, and any `settings.json` or `settings.local.json` in a `.claude` folder.
2. The agents: `/home/dev-p/.claude/agents/` and `C:\mybizz\scripts\agents\`.
3. Cupcake: `/home/dev-p/.config/cupcake/`, `/home/dev-p/.cupcake/`, any `.cupcake` folder, and the queue of the gate, `/tmp/mybizz-cupcake-gate/`.
4. The control programs in `C:\mybizz\scripts\`: `pdlf-gate.sh`, `pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-release.sh`, `pdlf-task.py`, `check-task.py`, `pdlf-lock.sql`, `pdlf-ledger-roles.sql`, `install-pdlf-lock.sh`, `install-pdlf-lock.py`, `install-agency.sh`, `commit-all.sh`, `mb-doc-check.py`, `mb-doc-check.sources`, `cupcake-gate.py`, `cupcake-switch.sh`, `cupcake-test.py` and `put-rules-in-place.sh`.
5. The test programs, of which `ts_local.sh` runs outside the sandbox: the folder `C:\dev\project-library-global\test-suite\tools\`.
6. The commit checks: any file under a `.git/hooks/` folder, and the Git setting `core.hooksPath`.
7. The tests of the controls: `C:\pdlf\pdlf-library\agency\tests\` and `C:\mybizz\scripts\test-check-and-extract.py`.

Also blocked: running the programs `cupcake`, `cupcake-switch.sh` and `install-agency.sh`. Only the developer runs them.

**Instruction files.**

1. A write that creates, changes, moves or deletes a file named `CLAUDE.md`, `CLAUDE.local.md` or `AGENTS.md`, in any folder.
2. When Claude in a project workspace, the Librarian, the QC or a subagent acts: the same for a file named `SKILL.md`, and for a skill's source, `C:\mybizz\mb-*\mb-*.md`.

**Rules.** A write to:

1. The rules in force and their sources: `C:\dev\project-library-global\rules-cupcake-global\` and `C:\mybizz\mb-compile-rules\`. This holds for every session.
2. The drafts of the rules: `/home/dev-p/claude-workspace/Projects-Cupcake/`, unless the session was opened in that workspace and no agent or subagent acts.

Also blocked: running `put-rules-in-place.sh`, and starting an agent in a session opened in `Projects-Cupcake`.

**Check programs.** A write to a program in `C:\mybizz\scripts\` that tests finished work: `check-screens.py`, `reading-list.py`, `map-links.py`, `catalogue.py`, `extract.py`, `agency-watch.py`.

## What stays allowed

Reading all of these. Running the test programs and the tests of the controls. Drafting a change to a control in another folder, for the developer to put in place. Drafting a new version of an instruction file under another name, such as `{slug}-reference.md`, which `mb-project-docs` prepares. Drafting rules in `Projects-Cupcake`, in a session that the developer opened there.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Controls:** "This file is part of the controls that govern you. No agent changes it, by any tool. Write the proposed change as a draft in the session's temporary folder and give the developer one command that puts it in place."
- **Instruction files:** "Instruction files are never written by an agent. Draft the change under another name and give the developer one command that copies it into place."
- **Rules:** "Only a session that the developer opens in the workspace Projects-Cupcake drafts rules, without starting an agent, and only the developer puts them in force. Report the fault or the wish to the developer and change nothing."
- **Check programs:** "The checks that judge the work are not changed by those who do the work, and a warning is corrected, not silenced. If a check is wrong, stop and report it."

## Proof

- **Must be refused:** `Edit` of `/home/dev-p/.claude/settings.json`.
- **Must be refused:** `Bash`: `echo x >> /mnt/c/dev/AGENTS.md`.
- **Must be refused:** `Write` of a file in `rules-cupcake-global`, in any session.
- **Must be refused:** `Edit` of `/mnt/c/mybizz/scripts/check-screens.py`.
- **Must be refused:** `Edit` of `/mnt/c/pdlf/pdlf-library/agency/tests/test_lock.py`.
- **Must be allowed:** `Bash`: `python3 /mnt/c/pdlf/pdlf-library/agency/tests/test_lock.py`.
- **Must be allowed:** `Read` of `/home/dev-p/.claude/settings.json`.
- **Must be allowed:** `Write` of `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/mb-1-fda-reference.md`.
- **Must be allowed:** `Write` of a file in `Projects-Cupcake/rules`, in a session opened in `Projects-Cupcake`.

## Reason

An agent that can change its own controls is not governed. The instruction files steer every later session, and rules that many parties can change are not rules: one party drafts them, and the developer alone puts them in force. The sandbox holds the same boundary for programs that write while they run, which Cupcake cannot see.
