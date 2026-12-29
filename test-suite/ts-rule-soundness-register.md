---
title: "ts-rule-soundness-register"
updated: "2026-12-28"
doc-id: "mb-c1bc4bab"
type: test
tags: ["testing"]
aliases: ["mb-c1bc4bab"]
---
# Test Suite — Rule Soundness Register

## What it is

The rules Mybizz tests against must be sound. This register holds any rule found contradictory, out of date or unsafe. Each entry gives what was found and the fix: the tests apply the fix now, and the source document is corrected with the developer's approval. Once a source is corrected, its entry is deleted.

| RS | Found | Fix (applied by the tests; source to correct) |
|---|---|---|

No entry is open.

## Links

- **Uses:** [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests apply a fix); [[[default:test-suite/ts-conformance-checks]]](C:/dev/project-library-global/test-suite/ts-conformance-checks.md) (the rules checked).
- **Topics:** testing.
