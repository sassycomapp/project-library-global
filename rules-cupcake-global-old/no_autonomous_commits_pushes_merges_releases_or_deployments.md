---
title: "no_autonomous_commits_pushes_merges_releases_or_deployments"
doc-id: "mb-64321f1a"
updated: "2026-12-29"
type: record
aliases: ["mb-64321f1a"]
---
# Rule: No Autonomous Commits, Pushes, Merges, Releases, or Deployments

## Harness
opencode

## What to block
Any bash tool call whose command does any of the following:
- performs a git commit, push, or merge (`git commit`, `git push`,
  `git merge`, with or without flags such as `git -C <path>`);
- runs the developer's commit script, `commit-all.sh`, which commits and
  pushes (reading the script is not blocked);
- publishes a package (`npm`/`yarn`/`pnpm publish`);
- runs a named deploy command (`fly`, `vercel`, `cdk` or `serverless
  deploy`, `npm run deploy`, `deploy.sh`).

## Decision
Block (deny), always. No grant or chat approval unlocks it. The
developer does these actions outside this session.

## Message shown to the agent on block
"OpenCode never commits, pushes, merges, publishes or deploys, including by running commit-all.sh. No grant slip unlocks this. The developer does it outside this session."

## Reason
Preparing a change and making that change authoritative are separate
actions. Consequential actions belong to the developer, who commits and
pushes with `commit-all.sh`.
