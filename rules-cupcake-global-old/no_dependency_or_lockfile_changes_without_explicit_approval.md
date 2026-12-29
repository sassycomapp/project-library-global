---
title: "no_dependency_or_lockfile_changes_without_explicit_approval"
doc-id: "mb-886318f2"
updated: "2026-12-29"
type: record
aliases: ["mb-886318f2"]
---
# Rule: No Lockfile Changes Without Explicit Approval

## Harness
opencode

## What to block
Any file-writing tool call (edit, write, or equivalent) targeting a
known dependency lockfile — `package-lock.json`, `yarn.lock`,
`pnpm-lock.yaml`, `poetry.lock`, `Pipfile.lock`, `Cargo.lock`, `go.sum`,
or an equivalent.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Lockfiles are blocked. Do not add, remove, upgrade, downgrade, replace or regenerate one. If a change is needed, stop and tell the developer, who makes it outside this session."

## Reason
Lockfile changes can introduce supply-chain risk, compatibility
problems, and unexpected transitive changes that are easy to miss in
review. They are consequential changes and must remain under explicit
developer control. See also the separate rule covering the install
commands that typically produce these changes.
