# METADATA
# scope: package
# title: "Lines of Command of the Agency"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-AGENCY-LINES-OF-COMMAND
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.agency_lines_of_command

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-AGENCY-LINES-OF-COMMAND"

message := "This is outside your line of command. The Librarian and the QC are started fresh, never messaged. A subagent may start helpers for its own task, but not one of the four agents. Subagents ask the Orchestrator, and the Orchestrator reports to the Controller."

the_four := {"controller", "orchestrator", "librarian", "qc"}

may_start("controller", name) if name in {"orchestrator", "librarian", "qc"}

may_start("orchestrator", name) if not name in {"controller", "orchestrator"}

may_start("qc", "librarian")

may_start("subagent", name) if not name in the_four

may_write := {
	"controller": {"orchestrator"},
	"orchestrator": {"controller", "subagent"},
	"qc": set(),
	"librarian": set(),
	"subagent": {"orchestrator", "subagent"},
}

deny contains s.refuse(id, message) if {
	s.agent
	input.tool_name in {"Agent", "Task"}
	name := lower(trim_space(object.get(input.tool_input, "subagent_type", "general-purpose")))
	not may_start(s.actor, name)
}

deny contains s.refuse(id, message) if {
	s.agent
	input.tool_name == "SendMessage"
	not s.facts.to in may_write[s.actor]
}

deny contains s.refuse(id, message) if {
	s.agent
	endswith(input.tool_name, "start_session")
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "claude"
	some a in c.args
	regex.match(`^--agents?(=|$)`, a)
}
