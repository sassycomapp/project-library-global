# METADATA
# scope: package
# title: "Limits of the Controller"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-CONTROLLER-LIMITS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.controller_limits

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-CONTROLLER-LIMITS"

message := "The Controller directs. It does not do, record, inspect or release the work of a task. Give this to the Orchestrator or the QC."

# What it may write among the outputs of a step
allowed(place) if s.task_map(place)

allowed(place) if s.step_folder(place, "outside")

deny contains s.refuse(id, message) if {
	s.actor == "controller"
	s.writes_an_app
}

deny contains s.refuse(id, message) if {
	s.actor == "controller"
	some w in s.facts.writes
	w.how != "mkdir"
	s.output(w.path)
	not allowed(w.path)
}

deny contains s.refuse(id, message) if {
	s.actor == "controller"
	s.ledger_write
}

deny contains s.refuse(id, message) if {
	s.actor == "controller"
	s.runs("pdlf-commit.sh")
}

deny contains s.refuse(id, message) if {
	s.actor == "controller"
	s.task_command({"map", "show", "check", "progress", ""})
}
