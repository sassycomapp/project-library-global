---
title: "no_test_tampering"
doc-id: "mb-d7676549"
updated: "2026-12-29"
type: record
aliases: ["mb-d7676549"]
---
# Rule: No Test Tampering

## Harness
opencode

## What to block
Any of the following on a known test file (e.g. `test_*.py`, `*_test.py`,
`*.test.js`, `*.test.ts`, `*.spec.ts`):
- a file-writing tool call whose content adds a skip marker (`@skip`,
  `@pytest.mark.skip`, `it.skip`, `describe.skip`, `test.skip`, `xit`,
  `xdescribe`, or an equivalent), OR
- an edit that removes an `assert`/`expect` present in the text it
  replaces, OR
- a Bash command that deletes the file (`rm`, `unlink`).

Not checked: a whole-file overwrite. The rule cannot see the file's prior
content, so a rewrite that drops a check passes unless it adds a skip
marker.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Tests are protected verification artifacts. Do not delete, skip or remove an assertion to make a failure disappear. Fix the underlying problem instead. If the test itself is wrong, stop and tell the developer, who changes it outside this session."

## Reason
This is the single most commonly and consistently reported AI coding
failure mode: an agent asked to fix a failing test deletes, skips, or
guts the test instead of fixing the real bug, then reports success. A
green test suite produced this way is false evidence, not a genuine fix.
