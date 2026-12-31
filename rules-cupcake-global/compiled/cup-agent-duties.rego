# METADATA
# scope: package
# title: "Each agent keeps to its own duty"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-AGENT-DUTIES
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.agent_duties

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-AGENT-DUTIES"

skill_message := "This skill is not yours. Do your own part with your own skills. The Librarian supplies rules and facts and keeps the documents, and the QC inspects and locks."

claude_message := "The librarian folder is filled by the Librarian, the qc folder and the lock belong to the QC. Ask the Librarian for what is missing, or run pdlf-task.py finish and start the QC."

librarian_message := "The Librarian keeps and supplies knowledge. It does not build, record, inspect or direct. Answer from the documents, or answer that no source exists."

qc_message := "The QC never changes the work it inspects. Write the finding, with its place, its rule and the correction, in your verdict in the step's qc folder, and record it with pdlf-task.py verdict."

subagent_message := "A subagent does the one task it was given, with helpers where it needs them. It does not record, release or save, and it does not question the developer. End with the result, or with what is missing."

maps_message := "The maps, the catalogue and the index are kept by the Librarian alone, and doc-id and updated are written only by mb-doc-check. Tell the Librarian what changed."

records_message := "The records of the work and the project's documents are not deleted or moved by an agent. Correct the file in its place, or report what should go, and the developer removes it."

# What would be written for sure, without the making of an empty folder
places contains w.path if {
	some w in s.facts.writes
	w.sure
	w.known
	w.how != "mkdir"
}

# ---- the records and the documents of a project: never deleted or moved away

# The library, its outputs, a step, the step's librarian, qc and tasks folders
kept(place) if regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library(/pdlf-outputs(/[^/]+(/(librarian|qc|tasks))?)?)?$`, place)

# The document folders and what they hold, but for one named document in docs/designs
kept(place) if {
	regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/(docs|docs-local|docs-standard-local|policy-local|features|pdlf-tickets|planned-work)(/.*)?$`, place)
	not regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/docs/designs/[^/*?\[{]+\.[^/*?\[{]+$`, place)
}

# A wildcard: in the library, in place of a step, in tasks
kept(place) if regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/(pdlf-outputs/([^/]+/tasks/)?)?[^/]*[*?\[{]`, place)

# Further down in a step, one that could stand for a folder: all but a last name with a file ending
kept(place) if {
	regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/pdlf-outputs/[^/]+/.*[*?\[{]`, place)
	not regex.match(`/pdlf-outputs/[^/]+/([^/*?\[{]+/)*[^/]*\.[a-z0-9]+$`, place)
}

kept(place) if s.task_map(place)

kept(place) if s.job_sheet(place)

kept(place) if s.verdict(place)

kept(place) if s.step_folder(place, "librarian")

kept(place) if s.step_folder(place, "qc")

deny contains s.refuse(id, records_message) if {
	s.agent
	some place in s.removed
	kept(place)
}

# ---- the skills

skills := {
	"claude": {"pdlf-init", "mb-ledger-record", "mb-planned-stop", "mb-developer-report", "mb-fault-correction"},
	"librarian": {"mb-catalogue", "mb-extract", "mb-map-keeper", "mb-project-docs", "mb-sysdoc-creator", "mb-submit-memory"},
	"qc": {"mb-output-inspection", "mb-findings-report", "mb-task-release", "mb-sentinel-review"},
	"developer": {
		"mb-compile-rules", "mb-step-breakdown", "mb-agent-direction", "mb-run-monitor", "mb-task-assignment",
		"mb-correction-round", "mb-fault-tracing",
	},
}

own(name) if name in skills[s.actor]

reserved(name) if {
	some who
	name in skills[who]
}

called := name if {
	input.tool_name == "Skill"
	parts := split(trim_left(lower(trim_space(input.tool_input.skill)), "/"), ":")
	name := parts[count(parts) - 1]
}

deny contains s.refuse(id, skill_message) if {
	s.actor in {"librarian", "qc"}
	not own(called)
	called
}

deny contains s.refuse(id, skill_message) if {
	s.agent
	reserved(called)
	not own(called)
}

deny contains s.refuse(id, skill_message) if {
	s.agent
	some place in s.opened
	found := regex.find_all_string_submatch_n(`/(?:\.claude|\.config/opencode)/skills/([^/]+)/skill\.md$`, place, 1)
	name := found[0][1]
	reserved(name)
	not own(name)
}

# ---- Claude

deny contains s.refuse(id, claude_message) if {
	s.actor == "claude"
	some place in s.filled
	some folder in {"librarian", "qc"}
	s.step_folder(place, folder)
}

deny contains s.refuse(id, claude_message) if {
	s.actor == "claude"
	s.task_command({"start", "finish", "show", "progress", ""})
}

# ---- the Librarian

documentation(place) if {
	endswith(place, ".md")
	not s.output(place)
	some folder in {
		"/mnt/c/pdlf", "/mnt/c/dev/project-library-global", "/mnt/c/data-mybizz-mgt",
		"/mnt/c/mybizz/mybizz-os-docs", "/mnt/c/mybizz/mybizz-config-docs",
	}
	s.under(place, folder)
}

documentation(place) if {
	endswith(place, ".md")
	not s.output(place)
	regex.match(`^/mnt/c/(dev/dev-[^/]+/[^/]+-project-library|mybizz/mb-[^/]+)/`, place)
}

documentation(place) if {
	s.step_folder(place, "librarian")
	endswith(place, "-extract.md")
}

documentation(place) if s.step_folder(place, "outside")

documentation(place) if regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/temp/list-[^/]+\.yaml$`, place)

documentation(place) if s.temporary(place)

deny contains s.refuse(id, librarian_message) if {
	s.actor == "librarian"
	s.writes_an_app
}

deny contains s.refuse(id, librarian_message) if {
	s.actor == "librarian"
	some place in places
	not documentation(place)
}

deny contains s.refuse(id, librarian_message) if {
	s.actor == "librarian"
	s.ledger_write
}

deny contains s.refuse(id, librarian_message) if {
	s.actor == "librarian"
	s.runs("pdlf-commit.sh")
}

deny contains s.refuse(id, librarian_message) if {
	s.actor == "librarian"
	s.task_command({"show", ""})
}

deny contains s.refuse(id, librarian_message) if {
	s.actor == "librarian"
	input.tool_name in {"Agent", "Task"}
}

# ---- the QC

inspects(place) if s.temporary(place)

# The verdict. What pdlf-task.py keeps beside it is the program's alone
inspects(place) if {
	input.tool_name in {"Write", "Edit"}
	s.step_folder(place, "qc")
	not kept_by_the_program(place)
}

kept_by_the_program(place) if {
	s.step_folder(place, "qc")
	regex.match(`-(work|looks)\.txt$`, place)
}

tables contains table if {
	some text in s.facts.sql
	some found in regex.find_all_string_submatch_n(`(?i)\b(?:insert\s+into|delete\s+from|merge\s+into|update)\s+(?:only\s+)?"?(?:public"?\s*\.\s*)?"?([a-z_]+)`, text, -1)
	table := lower(found[1])
}

deny contains s.refuse(id, qc_message) if {
	s.actor == "qc"
	s.writes_an_app
}

deny contains s.refuse(id, qc_message) if {
	s.actor == "qc"
	some place in places
	not inspects(place)
}

deny contains s.refuse(id, qc_message) if {
	s.actor == "qc"
	s.runs("pdlf-sql.sh")
	some table in tables
	not table in {"triage_findings", "set"}
}

deny contains s.refuse(id, qc_message) if {
	s.actor == "qc"
	s.runs("pdlf-sql.sh")
	some text in s.facts.sql
	regex.match(`(?i)(\b(truncate|alter|create|drop|grant|revoke|copy|call)\b|\\i)`, text)
}

deny contains s.refuse(id, qc_message) if {
	s.actor == "qc"
	s.runs("pdlf-commit.sh")
}

deny contains s.refuse(id, qc_message) if {
	s.actor == "qc"
	s.task_command({"inspect", "verdict", "show", "progress", ""})
}

deny contains s.refuse(id, qc_message) if {
	s.actor == "qc"
	some place in s.filled
	kept_by_the_program(place)
}

# ---- a subagent

deny contains s.refuse(id, subagent_message) if {
	s.subagent
	some name in {"pdlf-sql.sh", "pdlf-commit.sh", "pdlf-devlog.py"}
	s.runs(name)
}

deny contains s.refuse(id, subagent_message) if {
	s.subagent
	s.task_command({"show", ""})
}

deny contains s.refuse(id, subagent_message) if {
	s.subagent
	some place in s.filled
	some folder in {"librarian", "qc", "tasks"}
	s.step_folder(place, folder)
}

deny contains s.refuse(id, subagent_message) if {
	s.subagent
	some place in s.filled
	regex.match(`-project-library/(planned-work/devlog|step-progress-log)\.md$`, place)
}

deny contains s.refuse(id, subagent_message) if {
	s.subagent
	endswith(input.tool_name, "start_session")
}

deny contains s.refuse(id, subagent_message) if {
	s.subagent
	input.tool_name == "AskUserQuestion"
}

# ---- the maps, the catalogue and the index: the Librarian's

others := {"claude", "qc", "subagent"}

deny contains s.refuse(id, maps_message) if {
	s.actor in others
	some name in {"docmap.md", "sysmap.md"}
	s.touches(concat("", ["/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/", name]))
}

deny contains s.refuse(id, maps_message) if {
	s.actor in others
	some place in s.written
	s.base(place) == "mybizz-catalogue.json"
}

deny contains s.refuse(id, maps_message) if {
	s.actor in others
	some name in {"build-docmap.py", "build-sysmap.py", "sync-gbrain.sh"}
	s.runs(name)
}
