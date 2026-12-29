---
title: "no_suppression_directives_without_approval"
doc-id: "mb-9f0bb921"
updated: "2026-12-29"
type: record
aliases: ["mb-9f0bb921"]
---
# Rule: No Suppression Directives Without Explicit Approval

## Harness
opencode

## What to block
Any file-writing tool call (edit, write, or equivalent) where the content
being written adds a lint, type-check, compiler, or security suppression
directive — including but not limited to `eslint-disable`,
`eslint-disable-next-line`, `# type: ignore`, `# noqa`, `@ts-ignore`,
`@ts-expect-error`, or an equivalent compiler warning suppression comment.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Suppression directives are blocked. Fix the underlying problem instead. If a suppression is genuinely necessary, stop and tell the developer, who adds it outside this session."

## Reason
Suppression directives can conceal defects, security findings, and
incorrect code while making automated checks appear successful. They must
therefore not be used as an autonomous escape mechanism.
