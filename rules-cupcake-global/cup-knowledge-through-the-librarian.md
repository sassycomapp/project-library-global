---
title: "cup-knowledge-through-the-librarian"
doc-id: "mb-96cd3c09"
updated: "2027-01-01"
type: system
tags: ["PDLF"]
aliases: ["mb-96cd3c09"]
---
# Rule: Knowledge Comes Through the Librarian

## Harness

claude

## Who it governs

`claude`, the session itself in one of the five project workspaces, the `qc` and every subagent. The ban on `query` holds for every Claude Code session, the developer's own included.

## What to block

**Searching.**

1. Any GBrain search or reading tool: `query`, `search`, `get_page`, `get_chunks`, `get_links`, `get_backlinks`, `traverse_graph`, `list_pages`, `recall`, `think`, `ask`, and the same through `Bash` with `gbrain`.
2. `WebSearch` and `WebFetch`, for `claude` and the `qc`.
3. A `Grep`, `Glob`, or `Bash` search with `grep`, `rg` or `find`, that starts at the top of a library or above it: `C:\mybizz`, `C:\pdlf`, `C:\dev` or `C:\dev\project-library-global`; and one that looks inside the documents from the top of a project, `C:\dev\dev-{slug}`, or of its `{slug}-project-library`.
4. The GBrain tool `query`, and `gbrain query` through `Bash`, in every session. It pays an outside AI to reword each question.
5. A search through a folder of the documents named under **Closed documents**, in any session: `Grep`, `grep`, `rg` or `git grep`. Claude may search inside one named file.

**Closed documents.** For the `qc` and every subagent, in a session opened in a project's workspace: opening a document, or searching in one, with a file tool or through `Bash`, in:

1. `C:\dev\project-library-global\`.
2. `specifications-local`, `policy-local` and `docs-local` of `C:\pdlf\pdlf-library\`.
3. `docs-local` and `docs` of any `{slug}-project-library`, the theme's included.
4. `C:\mybizz\mybizz-os-docs\`, `C:\mybizz\mybizz-config-docs\` and `C:\data-mybizz-mgt\`.

Reading a closed document out of Git, with `git show`, `git cat-file`, `git diff`, `git log -p` or `git grep`, counts as opening it. Without a named path, `git show`, `git diff` and `git log -p` count as a search through the whole folder.

**Another step's folder.** For `claude` and the `qc`: opening, listing or searching the `librarian\` folder of another step than the one under way, or a file in it. A search through the whole folder of another step, or through the whole of `pdlf-outputs\`, goes through its `librarian\` folder too. The step under way is the one whose `qc\` folder holds the newest `*-work.txt` of the project, which `pdlf-task.py start` writes. Each ticket of Step 35 has its own folder inside the `librarian\` folder of `e35`. While no step is under way, every step's folder is open.

## What stays allowed

The Librarian's searches with `search`, and its look through the `librarian\` folders of all steps. Listing the names of a project's files, with `find` or `Glob`. Searching inside the application code of the project, and inside a folder of the step under way, outside the documents closed to searching.

For Claude: opening one named document by its address, because it corrects documents at their source. Opening an output of an earlier step.

For the `qc` and a subagent: the Librarian's files in the `librarian\` folder of the step under way, the outputs of the step, and the step's own documents in `C:\pdlf\app-factory\`. Also a document that the step under way makes or changes, as its `*-work.txt` names it, the test suite, `spec-execution-discipline`, and, for the `qc`, `security-global`.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Paid search:** "The GBrain tool query pays an outside AI and is not used. Use search, then get_page."
- **Searching:** "Do not search for rules yourself. Look in the step's librarian folder; ask the Librarian for what is not there, and say what the work is and what it must produce."
- **Closed documents:** "The documents are closed to you. Everything that governs this task is in the Librarian's files in the step's librarian folder; work only from them. Is something missing in them, say what: a subagent ends with QUESTION, the QC asks the Librarian once. The Librarian adds the passage to those files."
- **Another step:** "This is the librarian folder of another step. Look in the folder of the step under way, and ask the Librarian for what is not there. The Librarian looks through the earlier steps."

## Proof

- **Must be refused:** `qc` or `librarian` calls `mcp__gbrain__query`.
- **Must be refused:** `qc` or a subagent opens a `screens.md` of `shared-features`.
- **Must be refused:** `claude` searches the folder `specifications-global` with `grep -rn`.
- **Must be refused:** `claude` or `qc` opens a file in the `librarian\` folder of `c22` while `c23` is under way.
- **Must be allowed:** `claude` searches inside one named file of `specifications-global`.
- **Must be allowed:** `claude` or `qc` opens a file in the `librarian\` folder of `c23` while `c23` is under way.
- **Must be allowed:** `librarian` calls `mcp__gbrain__search`.
- **Must be allowed:** `librarian` opens the same `screens.md`, and a file in the `librarian\` folder of `c22`.

## Reason

Searching by each agent fills its memory and gives each a different answer. The Librarian, with a complete catalogue, retrieves what governs once and supplies everything the others need. An agent that opens the documents again repeats that work and loses its memory to it. A file saved for another step may no longer say what its source says; the Librarian checks that before it copies the file into the step under way.

## Links

- **Uses:** [[[default:rules-cupcake-global/cup-agent-duties]]](C:/dev/project-library-global/rules-cupcake-global/cup-agent-duties.md) (the duty of the Librarian).
- **Topics:** PDLF; Cupcake.
