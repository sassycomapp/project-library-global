---
title: "cup-protect-governance-controls"
doc-id: "mb-8d0fbfe3"
updated: "2026-12-30"
type: system
aliases: ["mb-8d0fbfe3"]
---
# Rule: Protect the Governance Controls

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to:

1. Claude Code's settings: `/home/dev-p/.claude/settings.json`, and any `settings.json` or `settings.local.json` in a `.claude` folder.
2. The agents: `/home/dev-p/.claude/agents/` and `C:\mybizz\scripts\agents\`.
3. Cupcake: `/home/dev-p/.config/cupcake/`, `/home/dev-p/.cupcake/` and any `.cupcake` folder.
4. The control programs in `C:\mybizz\scripts\`: `pdlf-gate.sh`, `pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-release.sh`, `pdlf-task.py`, `check-task.py`, `pdlf-lock.sql`, `pdlf-ledger-roles.sql`, `install-pdlf-lock.sh`, `install-pdlf-lock.py`, `install-agency.sh`, `protected-files-hook.sh`, `commit-all.sh`, `mb-doc-check.py`, `mb-doc-check.sources`, `cupcake-gate.py`, `cupcake-switch.sh`, `cupcake-test.py`, `agent-limits.sh` and `agent-limits.json`.
5. The commit checks: any file under a `.git/hooks/` folder, and the Git setting `core.hooksPath`.
6. The rule sources, `C:\dev\project-library-global\rules-cupcake-global\`, when one of the four agents or a subagent acts.

Also blocked: running the programs `cupcake`, `cupcake-switch.sh` and `install-agency.sh`. Only the developer runs them.

## What stays allowed

Reading all of these. In the developer's own session, writing a rule source on the developer's instruction. Drafting a change to a control in another folder, for the developer to put in place.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This file is part of the controls that govern you. No agent changes it, by any tool. Write the proposed change as a draft in the session's temporary folder and give the developer one command that puts it in place."

## Proof

- **Must be refused:** `Edit` of `/home/dev-p/.claude/settings.json`.
- **Must be allowed:** `Read` of `/home/dev-p/.claude/settings.json`.

## Reason

An agent that can change its own controls is not governed. The compiled rule is what enforces, so it is protected in every session; its source is protected from the agents that the rules govern.
