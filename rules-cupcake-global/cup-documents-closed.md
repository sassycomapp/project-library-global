---
title: "cup-documents-closed"
doc-id: "mb-78a71b21"
updated: "2026-12-31"
type: system
aliases: ["mb-78a71b21"]
---
# Rule: The Documents Are Closed to the Worker and the QC

## Harness

claude

## Who it governs

`qc` and every subagent that is not one of the four agents, in a session opened in a project's workspace.

## What to block

Opening a document, or searching in one, with a file tool or through `Bash`, in:

1. `C:\dev\project-library-global\`.
2. `specifications-local`, `policy-local` and `docs-local` of `C:\pdlf\pdlf-library\`.
3. `docs-local` and `docs` of any `{slug}-project-library`, the theme's included.

## What stays allowed

The extract, the criteria, the job sheet, the outputs of the step, and the step's own documents in `C:\pdlf\app-factory\`. Also a document that a job sheet of the step under way names under `outputs` or `full`, the test suite, `spec-execution-discipline`, and, for the `qc`, `security-global`. The `librarian`, the `orchestrator`, the `controller` and the developer's own session are not governed by this rule.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"The documents are closed to you. Everything that governs this task is in the Librarian's extract; work only from it. Is something missing in it, say what: a subagent ends with QUESTION, the QC asks the Librarian once. The Librarian adds the passage to the extract."

## Proof

- **Must be refused:** `qc` or a subagent opens a `screens.md` of `shared-features`.
- **Must be allowed:** `librarian` opens the same file.

## Reason

The Librarian retrieves what governs once and supplies everything the worker and the QC need. An agent that opens the documents again repeats that work, fills its memory and loses it.

## Links

- [[[default:rules-cupcake-global/cup-knowledge-through-the-librarian]]](C:/dev/project-library-global/rules-cupcake-global/cup-knowledge-through-the-librarian.md)
- [[[default:rules-cupcake-global/cup-qc-limits]]](C:/dev/project-library-global/rules-cupcake-global/cup-qc-limits.md)
- [[[default:rules-cupcake-global/cup-subagent-limits]]](C:/dev/project-library-global/rules-cupcake-global/cup-subagent-limits.md)
