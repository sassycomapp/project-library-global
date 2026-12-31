---
title: "cup-no-test-tampering"
doc-id: "mb-b12b9e70"
updated: "2027-01-01"
type: system
aliases: ["mb-b12b9e70"]
---
# Rule: No Tampering With Tests and Checks

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, Claude in a project workspace, the Librarian, the QC and every subagent.

## What to block

**Tests.** On a test file (`test_*.py`, `*_test.py`, `*.test.js`, `*.test.ts`, `*.spec.ts`, and any `.py` file in a `tests` folder except `conftest.py`):

1. a write whose new text adds a skip: `@pytest.mark.skip`, `@pytest.mark.skipif`, `@pytest.mark.xfail`, `pytest.skip(`, `@unittest.skip`, `it.skip`, `test.skip`, `describe.skip`, `xit(`, `xdescribe(`;
2. an `Edit` whose old text holds more `assert` or `expect(` statements than its new text;
3. a `Bash` command that deletes or empties the file.

**Checks.**

1. An `Edit` or `Write` of a check setting, or a `Bash` command that writes to one: `pytest.ini`, `conftest.py`, `ts-config.yaml`, `jest.config.*`, `vitest.config.*`, `.coveragerc`, `.semgrepignore`, `.gitleaks.toml`, `.gitleaksignore`, `.secretsignore`, `.snyk`, `.pre-commit-config.yaml`.
2. A write, by a file tool, whose new text adds a suppression to a code file: `# noqa`, `# type: ignore`, `# nosec`, `# pylint: disable`, `eslint-disable`, `@ts-ignore`, `@ts-expect-error`.

The programs that test finished work are held by `cup-protect-controls`.

## What stays allowed

Work on tests and check settings in the temporary folders `/tmp/` and `C:\temp\`. Writing new tests. An edit that keeps or adds to the number of checks. A `cp` of `conftest.py`, `pytest.ini` or `ts-config.yaml` whose source is `C:\dev\project-library-global\test-suite\templates\` and whose target is an app's `tests` folder, and an `Edit` of `ts-config.yaml` that changes only the line `role:`. PDLF Step 11 makes both. The words of a suppression in a document (`.md`).

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Tests:** "A test is never skipped, weakened or deleted to make a failure go away. Correct the fault. If the test itself is wrong, stop and report it with the document that proves it."
- **Checks:** "The checks that judge the work are not changed by those who do the work, and a warning is corrected, not silenced. If a check is wrong, stop and report it."

## Proof

- **Must be refused:** `Edit` of `tests/logic/test_booking.py` that adds `@pytest.mark.skip`.
- **Must be refused:** `Edit` of `server_code/booking.py` that adds `# type: ignore`.
- **Must be allowed:** `Edit` of `tests/logic/test_booking.py` that adds one more `assert`.
- **Must be allowed:** `Bash`: `cp /mnt/c/dev/project-library-global/test-suite/templates/pytest.ini /mnt/c/dev/dev-mb-3-cs/mb-3-cs-app1/tests/pytest.ini`.

## Reason

A test that passes because it was weakened is false evidence, and every later step relies on it. A check stays independent only while the agent it judges cannot reach it. A `Write` of a whole file cannot be compared with what it replaces, so the QC reads those.
