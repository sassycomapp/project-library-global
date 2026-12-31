---
title: "cup-agent-duties"
doc-id: "mb-0ab8b615"
updated: "2026-12-31"
type: system
tags: ["PDLF"]
aliases: ["mb-0ab8b615"]
---
# Rule: Each Agent Keeps to Its Own Duty

## Harness

claude

## Who it governs

`controller`, `orchestrator`, `librarian`, `qc` and every subagent: a call that carries an `agent_id`, made by an agent under any name other than the four.

## What to block

A write is one by a file tool (`Edit`, `Write`, `MultiEdit`, `NotebookEdit`) or by a `Bash` command that writes: `>`, `>>`, `tee`, `sed -i`, `cp`, `mv`, `rm`, `ln`, `truncate`, `dd`, `touch`, or a Python, Perl or Node one-line script or heredoc that opens a file for writing. An app repository is `{slug}-app1`, `{slug}-app3` or `mb-5-mgmt`.

**Skills.** A call of the `Skill` tool, or a reading of the skill's installed `SKILL.md` (under `~/.claude/skills/` or `~/.config/opencode/skills/`), for a skill that belongs to another:

| Skills | Only for |
|---|---|
| `mb-step-breakdown`, `mb-agent-direction`, `mb-run-monitor`, `mb-fault-correction`, `mb-developer-report` | `controller` |
| `mb-catalogue`, `mb-extract`, `mb-map-keeper`, `mb-project-docs`, `mb-sysdoc-creator`, `mb-submit-memory` | `librarian` |
| `pdlf-init`, `mb-task-assignment`, `mb-correction-round`, `mb-ledger-record`, `mb-planned-stop` | `orchestrator` |
| `mb-output-inspection`, `mb-findings-report`, `mb-task-release`, `mb-fault-tracing`, `mb-sentinel-review` | `qc` |
| `mb-compile-rules` | the developer |

The four agents use no skill outside their own row. A subagent uses none of the skills in this table.

**Controller.**

1. A write to an app repository, to `{slug}-deploy`, or to a step's output under `pdlf-outputs\`, except a task map in the step's `tasks\` folder and a file prepared in the step's `outside\` folder. A job sheet, a verdict (`task-{nn}-verdict.yaml`) and the `librarian\` folder are therefore closed to it.
2. `pdlf-sql.sh` with a command that writes; `pdlf-commit.sh`; and `pdlf-task.py` with anything but `map`, `show`, `check` and `progress`.

**Orchestrator.**

1. A write to an app repository or to `{slug}-deploy`.
2. A write to a task map or a verdict in a step's `tasks\` folder, or to anything in a step's `librarian\` folder.
3. `pdlf-task.py` with anything but `sheet`, `show`, `check` and `progress`.

**Librarian.**

1. A write to anything other than a document or a catalogue file in a documentation repository. App repositories and `{slug}-deploy` are always blocked, and so is `pdlf-outputs\`, except an extract, a file whose name ends with `-extract.md`, in a step's `librarian\` folder, and a document prepared in a step's `outside\` folder. Its lists go in the project library's `temp\` folder, which Git ignores.
2. `pdlf-sql.sh` with a command that writes; `pdlf-task.py` with anything but `show`; `pdlf-commit.sh`.
3. The `Agent` tool, for any agent.

**QC.**

1. A write outside the step's `tasks\` folder under `pdlf-outputs\` and the session's temporary folder, and a write to a task map or a job sheet in that folder.
2. `pdlf-sql.sh` with a command that writes, except to the ledger's `triage_findings` table, which `mb-sentinel-review` keeps; `pdlf-commit.sh`; and `pdlf-task.py` with anything but `check`, `pass`, `close`, `show` and `progress`.

**Subagent.**

1. `pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-devlog.py`, and `pdlf-task.py` with anything but `start`, `check` and `show`.
2. A write to a step's `tasks\` or `librarian\` folder, to the devlog, or to `step-progress-log.md`.
3. `start_session`, and the question tool `AskUserQuestion`.

**Maps.** For everyone but the Librarian and the developer's own session:

1. A write to `docmap.md` or `sysmap.md` in `C:\mybizz\mybizz-os-docs\os-reference-docs\`, and to the Librarian's catalogue, `mybizz-catalogue.json`.
2. Running `build-docmap.py`, `build-sysmap.py` or `sync-gbrain.sh`.

## What stays allowed

In the developer's own session, every skill. Reading or correcting a skill's source document. For a subagent, the production skills the Orchestrator names in the task, such as `mb-form-builder` and Anvil's skills.

- **Controller:** reading everything that no other rule blocks, the ledger included. Correcting a PDLF or library document at its source.
- **Orchestrator:** the ledger's `steps` rows with `pdlf-sql.sh`, the devlog, the receipts, the handovers and the job sheets. `pdlf-commit.sh`, which only the Orchestrator runs.
- **Librarian:** reading and searching every library. The extracts, the maps, the catalogue, the Links sections and the documents that its own skills keep. `mb-submit-memory`. `WebSearch` and `WebFetch`, which `mb-sysdoc-creator` needs to read an issuer's own documents.
- **QC:** reading the finished work in full. Running the check programs and the tests with `ts_local.sh`. Writing findings and verdicts.
- **Subagent:** the work of its task in the project's app repositories, the step's outputs and the project library, within `cup-project-write-boundary`. Running the project's tests. Starting helpers, as `cup-agent-starts` sets out; a helper is itself a subagent and has the same limits.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Skills:** "This skill belongs to another agent. Do your own part with your own skills, and pass the rest along your line of command."
- **Controller:** "The Controller directs. It does not do, record, inspect or release the work of a task. Give this to the Orchestrator or the QC."
- **Orchestrator:** "The Orchestrator assigns, records and reports. The work is a subagent's, the task map is the Controller's, and the release is the QC's."
- **Librarian:** "The Librarian keeps and supplies knowledge. It does not build, record, inspect or direct. Answer from the documents, or answer that no source exists."
- **QC:** "The QC never changes the work it inspects. Write the finding, with its place, its rule and the correction, and return it to the Orchestrator."
- **Subagent:** "A subagent does the one task it was given, with helpers where it needs them. It does not record, release or save, and it does not question the developer. End with the result, or with what is missing, and the Orchestrator takes it further."
- **Maps:** "The maps, the catalogue and the index are kept by the Librarian alone, and doc-id and updated are written only by mb-doc-check. Tell the Librarian what changed."

## Proof

- **Must be refused:** `orchestrator` calls `Skill` with `mb-task-release`, or runs `python3 /mnt/c/mybizz/scripts/pdlf-task.py close SHEET`.
- **Must be refused:** `controller`, `librarian` or `qc` edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/server_code/x.py`.
- **Must be refused:** a subagent runs `bash /mnt/c/mybizz/scripts/pdlf-commit.sh mb-1-fda mb-1-fda-app1 "x"`.
- **Must be refused:** `orchestrator` runs `python3 /mnt/c/mybizz/scripts/build-sysmap.py`.
- **Must be allowed:** `qc` calls `Skill` with `mb-task-release`, or writes a verdict in the step's `tasks\` folder.
- **Must be allowed:** `controller` writes a task map in the step's `tasks\` folder.
- **Must be allowed:** a subagent edits `/mnt/c/dev/dev-mb-1-fda/mb-1-fda-app1/server_code/x.py`.
- **Must be allowed:** `librarian` runs `python3 /mnt/c/mybizz/scripts/build-sysmap.py`.

## Reason

The one who does the work has the most reason to call it finished, so directing, doing, recording, inspecting and supplying knowledge are in separate hands. An agent that can borrow another's skill, or write in another's place, can take over its duty, and with it the check on its own work. The body of knowledge is closed and complete only if one agent answers for it.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) (the agents and their duties); [[[default:rules-cupcake-global/cup-agent-starts]]](C:/dev/project-library-global/rules-cupcake-global/cup-agent-starts.md) (who starts whom).
- **Topics:** PDLF; Cupcake.
