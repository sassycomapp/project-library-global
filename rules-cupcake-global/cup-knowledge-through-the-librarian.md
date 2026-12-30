---
title: "cup-knowledge-through-the-librarian"
doc-id: "mb-96cd3c09"
updated: "2026-12-30"
type: system
aliases: ["mb-96cd3c09"]
---
# Rule: Knowledge Comes Through the Librarian

## Harness

claude

## Who it governs

`controller`, `orchestrator`, `qc` and every subagent.

## What to block

1. Any GBrain search or reading tool: `query`, `search`, `get_page`, `get_chunks`, `get_links`, `get_backlinks`, `traverse_graph`, `list_pages`, `recall`, `think`, `ask`, and the same through `Bash` with `gbrain`.
2. `WebSearch` and `WebFetch`, for the `controller`, the `orchestrator` and the `qc`.
3. A `Grep`, `Glob`, or `Bash` search with `grep`, `rg` or `find`, that starts at the top of a library or above it: `C:\mybizz`, `C:\pdlf`, `C:\dev` or `C:\dev\project-library-global`; and one that looks inside the documents from the top of a project, `C:\dev\dev-{slug}`, or of its `{slug}-project-library`.
4. The GBrain tool `query`, and `gbrain query` through `Bash`, for every agent, the `librarian` included. It pays an outside AI to reword each question.

## What stays allowed

The Librarian's searches with `search`. Listing the names of a project's files, with `find` or `Glob`. Opening a file by its address, as an extract or a task gives it. Searching inside the application code of the project, and inside a folder that the task names.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Do not search for rules yourself. Ask the Librarian, a subagent through the Orchestrator, and say what the work is and what it must produce. The answer comes with the exact text and its address."

## Proof

- **Must be refused:** `qc` calls `mcp__gbrain__query`.
- **Must be refused:** `librarian` calls `mcp__gbrain__query`.
- **Must be allowed:** `librarian` calls `mcp__gbrain__search`.

## Reason

Searching by each agent fills its memory and gives each a different answer. One agent with a complete catalogue gives all of them the same rules.
