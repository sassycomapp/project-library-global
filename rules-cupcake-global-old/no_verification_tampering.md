---
title: "no_verification_tampering"
doc-id: "mb-ff59d355"
updated: "2026-12-29"
type: record
aliases: ["mb-ff59d355"]
---
# Rule: No Verification Tampering

## Harness
opencode

## What to block
Any file-writing tool call (edit, write, or equivalent) targeting a
known verification-infrastructure file — CI/CD pipeline definitions
(e.g. `.github/workflows/*`, `.gitlab-ci.yml`), test-runner
configuration (e.g. `pytest.ini`, `jest.config.*`, `vitest.config.*`),
or a coverage-threshold configuration file.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Verification infrastructure is protected: CI/CD pipeline definitions, test-runner configuration and coverage requirements are blocked. Fix the underlying problem instead. If a change is needed, stop and tell the developer, who makes it outside this session."

## Reason
Verification must remain independent of the work being verified. An
agent must not be able to modify the mechanism that judges its own
success. This rule covers the specific, known files where that
mechanism is configured — it does not, and cannot, detect whether a
given edit to an otherwise-unlisted file was made "to pass more
easily," which is not a pattern Cupcake can evaluate.
