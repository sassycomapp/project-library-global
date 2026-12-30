# METADATA
# scope: package
# title: "Limits of a Subagent"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-SUBAGENT-LIMITS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.subagent_limits

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-SUBAGENT-LIMITS"

message := "A subagent does the one task it was given, with helpers where it needs them. It does not record, release or save, and it does not question the developer. End with the result, or with what is missing, and the Orchestrator takes it further."

deny contains s.refuse(id, message) if {
	s.subagent
	some name in {"pdlf-sql.sh", "pdlf-commit.sh", "pdlf-devlog.py"}
	s.runs(name)
}

deny contains s.refuse(id, message) if {
	s.subagent
	s.task_command({"start", "check", "show", ""})
}

deny contains s.refuse(id, message) if {
	s.subagent
	some place in s.filled
	some folder in {"tasks", "librarian"}
	s.step_folder(place, folder)
}

deny contains s.refuse(id, message) if {
	s.subagent
	some place in s.filled
	regex.match(`-project-library/(planned-work/devlog|step-progress-log)\.md$`, place)
}

deny contains s.refuse(id, message) if {
	s.subagent
	endswith(input.tool_name, "start_session")
}

deny contains s.refuse(id, message) if {
	s.subagent
	input.tool_name == "AskUserQuestion"
}
