---
title: "cup-no-installs-or-upgrades"
doc-id: "mb-7a509ce0"
updated: "2026-12-29"
type: system
aliases: ["mb-7a509ce0"]
---
# Rule: No Installs or Upgrades

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

1. Any `Bash` command that installs, adds, updates or removes software: `sudo`, `apt`, `apt-get`, `snap`, `pip install`, `pip3 install`, `python -m pip install`, `pipx`, `uv add`, `uv pip install`, `npm`, `yarn`, `pnpm` or `bun` with `install`, `i`, `add`, `update` or `remove`, `cargo add`, `cargo install`, `go get`, `go install`.
2. Any `Bash` command that upgrades a tool: `claude update`, `gbrain upgrade`, `gbrain migrate`, `gbrain init`, or the skill `gstack-upgrade`.
3. Any connection of a tool: `claude mcp add`, `claude plugin install`, and any write to a `.mcp.json` file.
4. Any write, by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or a `Bash` command that writes (`>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing), to a lockfile: `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `bun.lock`, `poetry.lock`, `uv.lock`, `Pipfile.lock`, `Cargo.lock`, `go.sum`.

## What stays allowed

Listing what is installed and its version. Naming a package to the developer, with its reason. `requirements.txt` in `{slug}-deploy`, which PDLF Steps 42 and 48 keep.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Installing, connecting or upgrading anything is the developer's decision, whatever newer version exists. Name what is needed and why, and stop."

## Proof

- **Must be refused:** `Bash`: `python3 -m pip install requests`.
- **Must be allowed:** `Bash`: `pip list`.

## Reason

Each new package or connection brings code and instructions from outside. An upgrade can also remove an amendment that Mybizz depends on.
