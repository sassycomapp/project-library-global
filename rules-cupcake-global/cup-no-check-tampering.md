---
title: "cup-no-check-tampering"
doc-id: "mb-ac6d21d8"
updated: "2026-12-30"
type: system
aliases: ["mb-ac6d21d8"]
---
# Rule: No Tampering With the Checks

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

1. An `Edit` or `Write` of a check setting, or a `Bash` command that writes to one: `pytest.ini`, `conftest.py`, `ts-config.yaml`, `jest.config.*`, `vitest.config.*`, `.coveragerc`, `.semgrepignore`, `.gitleaks.toml`, `.gitleaksignore`, `.secretsignore`, `.snyk`, `.pre-commit-config.yaml`.
2. A write to a program in `C:\mybizz\scripts\` that tests finished work: `check-screens.py`, `reading-list.py`, `map-links.py`, `catalogue.py`, `extract.py`, `agency-watch.py`.
3. A write, by a file tool, whose new text adds a suppression to a code file: `# noqa`, `# type: ignore`, `# nosec`, `# pylint: disable`, `eslint-disable`, `@ts-ignore`, `@ts-expect-error`.

## What stays allowed

Work in the temporary folders `/tmp/` and `C:\temp\`, for item 1. A `cp` of `conftest.py`, `pytest.ini` or `ts-config.yaml` whose source is `C:\dev\project-library-global\test-suite\templates\` and whose target is an app's `tests` folder, and an `Edit` of `ts-config.yaml` that changes only the line `role:`. PDLF Step 11 makes both. The same words in a document (`.md`).

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"The checks that judge the work are not changed by those who do the work, and a warning is corrected, not silenced. If a check is wrong, stop and report it."

## Proof

- **Must be refused:** `Edit` of `server_code/booking.py` that adds `# type: ignore`.
- **Must be allowed:** `Bash`: `cp /mnt/c/dev/project-library-global/test-suite/templates/pytest.ini /mnt/c/dev/dev-mb-3-cs/mb-3-cs-app1/tests/pytest.ini`.

## Reason

A check stays independent only while the agent it judges cannot reach it.
