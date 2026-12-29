---
title: "no_unverified_dependencies"
doc-id: "mb-ca7a4363"
updated: "2026-12-29"
type: record
aliases: ["mb-ca7a4363"]
---
# Rule: No Unverified Dependency Installation

## Harness
opencode

## What to block
Any bash tool call whose command installs a new package or dependency
(e.g. `npm install`, `npm add`, `pip install`, `yarn add`, `cargo add`,
`go get`, `poetry add`). Installing from the project's own requirements
file or manifest is not blocked.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Installing a new package or dependency is blocked. Propose the package to the developer, who installs it outside this session."

## Reason
AI-generated dependency recommendations can be incorrect, hallucinated,
or introduce supply-chain risk. A dependency must be independently
verified before it becomes part of the development environment or
application. See also the separate rule covering the lockfile writes
these commands typically produce.
