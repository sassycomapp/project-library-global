---
title: "cup-knowledge-through-the-librarian"
doc-id: "mb-96cd3c09"
updated: "2026-12-31"
type: system
tags: ["PDLF"]
aliases: ["mb-96cd3c09"]
---
# Rule: Knowledge Comes Through the Librarian

## Harness

claude

## Who it governs

`controller`, `orchestrator`, `qc` and every subagent. The ban on `query` holds for the `librarian` too.

## What to block

**Searching.**

1. Any GBrain search or reading tool: `query`, `search`, `get_page`, `get_chunks`, `get_links`, `get_backlinks`, `traverse_graph`, `list_pages`, `recall`, `think`, `ask`, and the same through `Bash` with `gbrain`.
2. `WebSearch` and `WebFetch`, for the `controller`, the `orchestrator` and the `qc`.
3. A `Grep`, `Glob`, or `Bash` search with `grep`, `rg` or `find`, that starts at the top of a library or above it: `C:\mybizz`, `C:\pdlf`, `C:\dev` or `C:\dev\project-library-global`; and one that looks inside the documents from the top of a project, `C:\dev\dev-{slug}`, or of its `{slug}-project-library`.
4. The GBrain tool `query`, and `gbrain query` through `Bash`, for every agent, the `librarian` included. It pays an outside AI to reword each question.

**Closed documents.** For the `qc` and every subagent, in a session opened in a project's workspace: opening a document, or searching in one, with a file tool or through `Bash`, in:

1. `C:\dev\project-library-global\`.
2. `specifications-local`, `policy-local` and `docs-local` of `C:\pdlf\pdlf-library\`.
3. `docs-local` and `docs` of any `{slug}-project-library`, the theme's included.

## What stays allowed

The Librarian's searches with `search`. Listing the names of a project's files, with `find` or `Glob`. Opening a file by its address, as the Librarian's files or a task give it. Searching inside the application code of the project, and inside a folder that the task names.

For the `qc` and a subagent: the Librarian's files in the step's `librarian\` folder, the job sheet, the outputs of the step, and the step's own documents in `C:\pdlf\app-factory\`. Also a document that a job sheet of the step under way names under `outputs` or `full`, the test suite, `spec-execution-discipline`, and, for the `qc`, `security-global`.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Searching:** "Do not search for rules yourself. Ask the Librarian, a subagent through the Orchestrator, and say what the work is and what it must produce. The answer comes with the exact text and its address."
- **Closed documents:** "The documents are closed to you. Everything that governs this task is in the Librarian's files in the step's librarian folder; work only from them. Is something missing in them, say what: a subagent ends with QUESTION, the QC asks the Librarian once. The Librarian adds the passage to those files."

## Proof

- **Must be refused:** `qc` or `librarian` calls `mcp__gbrain__query`.
- **Must be refused:** `qc` or a subagent opens a `screens.md` of `shared-features`.
- **Must be allowed:** `librarian` calls `mcp__gbrain__search`.
- **Must be allowed:** `librarian` opens the same `screens.md`.

## Reason

Searching by each agent fills its memory and gives each a different answer. The Librarian, with a complete catalogue, retrieves what governs once and supplies everything the others need. An agent that opens the documents again repeats that work and loses its memory to it.

## Links

- **Uses:** [[[default:rules-cupcake-global/cup-agent-duties]]](C:/dev/project-library-global/rules-cupcake-global/cup-agent-duties.md) (the duty of the Librarian).
- **Topics:** PDLF; Cupcake.
