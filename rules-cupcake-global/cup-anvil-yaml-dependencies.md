---
title: "cup-anvil-yaml-dependencies"
doc-id: "mb-78ded99c"
updated: "2026-12-29"
type: system
aliases: ["mb-78ded99c"]
---
# Rule: The Dependencies in anvil.yaml Are the Developer's

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

On any file named `anvil.yaml`, outside the temporary folders `/tmp/` and `C:\temp\`:

1. an `Edit` or `MultiEdit` whose old and new text differ in a line that holds `dependencies:`, `dep_id:`, `resolution_hints:`, `app_id:`, `version_tag:` or `package_name:`;
2. a `Write` of the whole file;
3. a `Bash` command that writes to the file.

## What stays allowed

An `Edit` of the tables (`db_schema`) or the sign-in settings. `pol-anvil-platform` requires Anvil's `anvil-yaml` skill for it, which the QC checks. `anvil --json validate anvil.yaml`. Reading the file.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"In anvil.yaml an agent changes only tables and the sign-in settings, one edit at a time, with the anvil-yaml skill. Dependencies are changed by the developer in the Anvil editor."

## Proof

- **Must be refused:** `Edit` of an `anvil.yaml` that changes `version_tag: v0.7.0` to `version_tag: v0.8.0`.
- **Must be allowed:** `Edit` of an `anvil.yaml` that adds a column under `db_schema`.

## Reason

`pol-anvil-platform` allows an agent the tables and the sign-in settings only. A changed dependency alters what the whole app runs on. Rewriting the whole file could change a dependency unseen.
