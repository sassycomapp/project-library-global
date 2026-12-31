---
title: "cup-rules-one-party"
doc-id: "mb-5aa8d86f"
updated: "2026-12-31"
type: system
aliases: ["mb-5aa8d86f"]
---
# Rule: One Party Drafts the Rules

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own sessions, each of the four agents and every subagent.

## What to block

Any write, by a file tool or a `Bash` command that writes, to:

1. The rules in force and their sources: `C:\dev\project-library-global\rules-cupcake-global\` and `C:\mybizz\mb-compile-rules\`. This holds for every session.
2. The drafts of the rules: `/home/dev-p/claude-workspace/Projects-Cupcake/`, unless the session was opened in that workspace and no agent or subagent acts.

Also blocked: running `put-rules-in-place.sh`, and starting an agent in a session opened in `Projects-Cupcake`.

## What stays allowed

Reading all of these, in every session. Drafting rules in `Projects-Cupcake`, in a session that the developer opened there.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Only a session that the developer opens in the workspace Projects-Cupcake drafts rules, without starting an agent, and only the developer puts them in force. Report the fault or the wish to the developer and change nothing."

## Proof

- **Must be refused:** `Write` of a file in `rules-cupcake-global`, in any session.
- **Must be allowed:** `Write` of a file in `Projects-Cupcake/rules`, in a session opened in `Projects-Cupcake`.

## Reason

Rules that many parties can change are not rules. One party drafts them, and the developer alone puts them in force with `put-rules-in-place.sh`. The sandbox holds the same boundary for programs that write while they run, which Cupcake cannot see.

## Links

- [[[default:rules-cupcake-global/cup-protect-governance-controls]]](C:/dev/project-library-global/rules-cupcake-global/cup-protect-governance-controls.md)
- [[[default:rules-cupcake-global/cup-agent-limits]]](C:/dev/project-library-global/rules-cupcake-global/cup-agent-limits.md)
