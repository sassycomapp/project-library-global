# METADATA
# scope: package
# title: "Limits of the Orchestrator"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-ORCHESTRATOR-LIMITS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.orchestrator_limits

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-ORCHESTRATOR-LIMITS"

message := "The Orchestrator assigns, records and reports. The work is a subagent's, the task map is the Controller's, and the release is the QC's."

deny contains s.refuse(id, message) if {
	s.actor == "orchestrator"
	s.writes_an_app
}

deny contains s.refuse(id, message) if {
	s.actor == "orchestrator"
	some place in s.filled
	s.task_map(place)
}

deny contains s.refuse(id, message) if {
	s.actor == "orchestrator"
	some place in s.filled
	s.criteria_or_verdict(place)
}

deny contains s.refuse(id, message) if {
	s.actor == "orchestrator"
	some place in s.filled
	s.step_folder(place, "librarian")
}

deny contains s.refuse(id, message) if {
	s.actor == "orchestrator"
	s.task_command({"sheet", "show", "check", "progress", ""})
}
