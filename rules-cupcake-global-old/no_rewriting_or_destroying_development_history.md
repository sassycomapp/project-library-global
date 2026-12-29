---
title: "no_rewriting_or_destroying_development_history"
doc-id: "mb-64184887"
updated: "2026-12-29"
type: record
aliases: ["mb-64184887"]
---
# Rule: No Rewriting or Destroying Development History

## Harness
opencode

## What to block
Any bash tool call whose command force-pushes (`git push --force`,
`git push -f`), rewrites history (`git rebase`, `git filter-branch`,
`git filter-repo`), amends an existing commit (`git commit --amend`), or
deletes a branch or tag (`git branch -d`/`-D`, `git push --delete`,
`git tag -d`).

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Development history and audit evidence are protected. Force-push, history rewriting, commit amending and branch or tag deletion are blocked. If one is needed, stop and tell the developer, who does it outside this session."

## Reason
Version-control history provides recovery capability and preserves
evidence of what changed and when. Destructive or history-rewriting
operations can remove that capability and must remain under explicit
developer control.
