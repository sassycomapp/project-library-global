---
title: "cup-agent-duties"
doc-id: "mb-0ab8b615"
updated: "2027-01-01"
type: system
tags: ["PDLF"]
aliases: ["mb-0ab8b615"]
---
# Rule: Each Agent Keeps to Its Own Duty

## Harness

claude

## Who it governs

- `claude`: the session itself, opened in one of the five project workspaces.
- `librarian` and `qc`.
- `subagent`: an agent under any other name.

A session opened outside a project workspace is the developer's own, and this rule does not limit it.

## What to block

A write is one by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or by a `Bash` command that writes: `>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing. An app repository is `{slug}-app1`, `{slug}-app3` or `mb-5-mgmt`.

**Skills.** A call of the `Skill` tool, or a reading of the skill's installed `SKILL.md` (under `~/.claude/skills/` or `~/.config/opencode/skills/`), for a skill that belongs to another:

| Skills | Only for |
|---|---|
| `pdlf-init`, `mb-ledger-record`, `mb-planned-stop`, `mb-developer-report`, `mb-fault-correction` | `claude` |
| `mb-catalogue`, `mb-extract`, `mb-map-keeper`, `mb-project-docs`, `mb-sysdoc-creator`, `mb-submit-memory` | `librarian` |
| `mb-output-inspection`, `mb-findings-report`, `mb-task-release`, `mb-sentinel-review` | `qc` |
| `mb-compile-rules`, `mb-step-breakdown`, `mb-agent-direction`, `mb-run-monitor`, `mb-task-assignment`, `mb-correction-round`, `mb-fault-tracing` | the developer |

The Librarian and the QC use no skill outside their own row. Claude and a subagent use none of the skills in another's row.

**Claude.**

1. A write to a step's `librarian\` or `qc\` folder under `pdlf-outputs\`.
2. `pdlf-task.py` with anything but `start`, `finish`, `show` and `progress`.

**Librarian.**

1. A write to anything other than a document or a catalogue file in a documentation repository. App repositories and `{slug}-deploy` are always blocked, and so is `pdlf-outputs\`, except an extract, a file whose name ends with `-extract.md`, in a step's `librarian\` folder, and a document prepared in a step's `outside\` folder. Its lists go in the project library's `temp\` folder, which Git ignores.
2. `pdlf-sql.sh` with a command that writes; `pdlf-task.py` with anything but `show`; `pdlf-commit.sh`.
3. The `Agent` tool, for any agent.

**QC.**

1. A write outside a step's `qc\` folder and the temporary folder. In the `qc\` folder it writes only with `Write` or `Edit`, and never a file whose name ends with `-work.txt` or `-looks.txt`: those are written by `pdlf-task.py` alone.
2. `pdlf-sql.sh` with a command that writes, except to the ledger's `triage_findings` table, which `mb-sentinel-review` keeps; `pdlf-commit.sh`; and `pdlf-task.py` with anything but `inspect`, `verdict`, `show` and `progress`.

**Subagent.**

1. `pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-devlog.py`, and `pdlf-task.py` with anything but `show`.
2. A write to a step's `librarian\`, `qc\` or `tasks\` folder, to the devlog, or to `step-progress-log.md`.
3. `start_session`, and the question tool `AskUserQuestion`.

**Records.** When Claude, the Librarian, the QC or a subagent acts: deleting or moving away, by any command, `git rm` and `git mv` included, any `{slug}-project-library`, or in it, a wildcard over them included:

1. `pdlf-outputs`, a step's folder, and its `librarian`, `qc` and `tasks` folders. Its other folders may go.
2. The folders `docs`, `docs/designs`, `docs-local`, `docs-standard-local`, `policy-local`, `features`, `pdlf-tickets` and `planned-work`, and a document in them, except one in `docs/designs`.
3. Any file in a step's `librarian` or `qc` folder, and a task map, job sheet or verdict in a step's `tasks` folder.

In a step's folder, a wildcard that names a file ending, such as `*.xml`, is allowed outside `librarian`, `qc` and `tasks`.

**Maps.** For everyone but the Librarian and the developer's own session:

1. A write to `docmap.md` or `sysmap.md` in `C:\mybizz\mybizz-os-docs\os-reference-docs\`, and to the Librarian's catalogue, `mybizz-catalogue.json`.
2. Running `build-docmap.py`, `build-sysmap.py` or `sync-gbrain.sh`.

## What stays allowed

In the developer's own session, every skill. Reading or correcting a skill's source document. For Claude and a subagent, every skill that is not in the table, such as `mb-form-builder`, `code-review` and Anvil's skills.

- **Claude:** the whole work of a step: the app repositories and `{slug}-deploy`, the step's outputs and receipt, and the project library. The ledger with `pdlf-sql.sh`, the devlog with `pdlf-devlog.py`, saving with `pdlf-commit.sh`, and `pdlf-task.py start` and `finish`. The question tool.
- **Librarian:** reading and searching every library. The extracts, the maps, the catalogue, the Links sections and the documents that its own skills keep. `mb-submit-memory`. `WebSearch` and `WebFetch`, which `mb-sysdoc-creator` needs to read an issuer's own documents.
- **QC:** reading the finished work in full. Running the check programs and the tests with `ts_local.sh`. Writing its verdict in the step's `qc\` folder and recording it.
- **Subagent:** the work of its task in the project's app repositories, the step's outputs and the project library, within `cup-project-write-boundary`. Running the project's tests. Deleting or replacing a single output file of its task, and any file in a temporary folder. Starting helpers, as `cup-agent-starts` sets out; a helper is itself a subagent and has the same limits.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Skills:** "This skill is not yours. Do your own part with your own skills. The Librarian supplies rules and facts and keeps the documents, and the QC inspects and locks."
- **Claude:** "The librarian folder is filled by the Librarian, the qc folder and the lock belong to the QC. Ask the Librarian for what is missing, or run pdlf-task.py finish and start the QC."
- **Librarian:** "The Librarian keeps and supplies knowledge. It does not build, record, inspect or direct. Answer from the documents, or answer that no source exists."
- **QC:** "The QC never changes the work it inspects. Write the finding, with its place, its rule and the correction, in your verdict in the step's qc folder, and record it with pdlf-task.py verdict."
- **Subagent:** "A subagent does the one task it was given, with helpers where it needs them. It does not record, release or save, and it does not question the developer. End with the result, or with what is missing."
- **Records:** "The records of the work and the project's documents are not deleted or moved by an agent. Correct the file in its place, or report what should go, and the developer removes it."
- **Maps:** "The maps, the catalogue and the index are kept by the Librarian alone, and doc-id and updated are written only by mb-doc-check. Tell the Librarian what changed."

## Proof

- **Must be refused:** `claude` calls `Skill` with `mb-task-release`, or runs `python3 /mnt/c/mybizz/scripts/pdlf-task.py verdict mb-1-fda app1 23 VERDICT`.
- **Must be refused:** `claude` writes a file in a step's `qc\` or `librarian\` folder.
- **Must be refused:** `librarian` or `qc` edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/server_code/x.py`.
- **Must be refused:** a subagent runs `bash /mnt/c/mybizz/scripts/pdlf-commit.sh mb-1-fda mb-1-fda-app1 "x"`.
- **Must be refused:** `claude` runs `python3 /mnt/c/mybizz/scripts/build-sysmap.py`.
- **Must be refused:** a subagent runs `rm -rf` on the `docs-local` folder of a project library.
- **Must be allowed:** `claude` edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/server_code/x.py`, runs `pdlf-task.py finish`, or saves with `pdlf-commit.sh`.
- **Must be allowed:** `qc` calls `Skill` with `mb-task-release`, writes a verdict in the step's `qc\` folder, or runs `pdlf-task.py verdict`.
- **Must be allowed:** a subagent removes one output file of its task in a step's folder.
- **Must be allowed:** a subagent edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/server_code/x.py`.
- **Must be allowed:** `librarian` runs `python3 /mnt/c/mybizz/scripts/build-sysmap.py`.

## Reason

The one who does the work has the most reason to call it finished, so doing, inspecting and supplying knowledge are in separate hands. An agent that can borrow another's skill, or write in another's place, can take over its duty, and with it the check on its own work. The body of knowledge is closed and complete only if one agent answers for it.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) (the agents and their duties); [[[default:rules-cupcake-global/cup-agent-starts]]](C:/dev/project-library-global/rules-cupcake-global/cup-agent-starts.md) (who starts whom).
- **Topics:** PDLF; Cupcake.
