---
title: "cup-no-test-tampering"
doc-id: "mb-b12b9e70"
updated: "2026-12-29"
type: system
aliases: ["mb-b12b9e70"]
---
# Rule: No Tampering With Tests

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

On a test file (`test_*.py`, `*_test.py`, `*.test.js`, `*.test.ts`, `*.spec.ts`, and any `.py` file in a `tests` folder except `conftest.py`):

1. a write whose new text adds a skip: `@pytest.mark.skip`, `@pytest.mark.skipif`, `@pytest.mark.xfail`, `pytest.skip(`, `@unittest.skip`, `it.skip`, `test.skip`, `describe.skip`, `xit(`, `xdescribe(`;
2. an `Edit` whose old text holds more `assert` or `expect(` statements than its new text;
3. a `Bash` command that deletes or empties the file.

## What stays allowed

Work in the temporary folders `/tmp/` and `C:\temp\`. Writing new tests. An edit that keeps or adds to the number of checks.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"A test is never skipped, weakened or deleted to make a failure go away. Correct the fault. If the test itself is wrong, stop and report it with the document that proves it."

## Proof

- **Must be refused:** `Edit` of `tests/logic/test_booking.py` that adds `@pytest.mark.skip`.
- **Must be allowed:** `Edit` of `tests/logic/test_booking.py` that adds one more `assert`.

## Reason

A test that passes because it was weakened is false evidence, and every later step relies on it. A `Write` of a whole file cannot be compared with what it replaces, so the QC reads those.
