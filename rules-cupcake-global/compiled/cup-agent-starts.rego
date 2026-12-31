# METADATA
# scope: package
# title: "Who starts agents, and how many"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-AGENT-STARTS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.agent_starts

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-AGENT-STARTS"

lines := "This is outside your line of command. The Librarian and the QC are started fresh, never messaged. A subagent may start helpers for its own task, but not one of the four agents. Subagents ask the Orchestrator, and the Orchestrator reports to the Controller."

limit := "This start is outside the limit on agents. Either this task, or outside a PDLF run this session, has already had its 8 agents, or the agent would run on Opus and the task map does not name Opus for this task, or the call names no model. Name the lightest model that does the work. When the number or Opus is the reason, stop, tell the developer what is done, what is left and how many agents it needs, and do not get the work done another way."

starts if input.tool_name in {"Agent", "Task"}

name := lower(trim_space(object.get(input.tool_input, "subagent_type", "general-purpose")))

# ---- the lines of command

the_four := {"controller", "orchestrator", "librarian", "qc"}

may_start("controller", who) if who in {"orchestrator", "librarian", "qc"}

may_start("orchestrator", who) if not who in {"controller", "orchestrator"}

may_start("qc", "librarian")

may_start("subagent", who) if not who in the_four

may_write := {
	"controller": {"orchestrator"},
	"orchestrator": {"controller", "subagent"},
	"qc": set(),
	"librarian": set(),
	"subagent": {"orchestrator", "subagent"},
}

deny contains s.refuse(id, lines) if {
	s.agent
	starts
	not may_start(s.actor, name)
}

deny contains s.refuse(id, lines) if {
	s.agent
	input.tool_name == "SendMessage"
	not s.facts.to in may_write[s.actor]
}

deny contains s.refuse(id, lines) if {
	s.agent
	endswith(input.tool_name, "start_session")
}

deny contains s.refuse(id, lines) if {
	some c in s.facts.commands
	c.prog == "claude"
	some a in c.args
	regex.match(`^--agents?(=|$)`, a)
}

# ---- the limit

default model := ""

model := lower(trim_space(input.tool_input.model))

own_model := {"orchestrator", "librarian", "qc", "web-fetch"}

never if contains(model, "fable")

never if name in {"fork", "controller"}

deny contains s.refuse(id, limit) if {
	starts
	s.facts.limits.started >= s.facts.limits.agents
}

deny contains s.refuse(id, limit) if {
	starts
	never
}

deny contains s.refuse(id, limit) if {
	starts
	contains(model, "opus")
	not s.facts.limits.opus
}

deny contains s.refuse(id, limit) if {
	starts
	model == ""
	not name in own_model
}

deny contains s.refuse(id, limit) if {
	some c in s.facts.commands
	c.prog == "claude"
	some a in c.args
	regex.match(`^(-p|--print)(=|$)`, a)
}
