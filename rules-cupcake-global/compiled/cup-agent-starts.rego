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

lines := "In a project workspace Claude does the whole step itself. It starts only the Librarian, for rules and facts, and the QC, with the message that pdlf-task.py finish gives and nothing else. Both are started fresh and never messaged."

limit := "This start is outside the limit on agents. Either this session has already had its 8 agents, or the agent would run on Opus, or the call names no model. Name the lightest model that does the work. When the number or Opus is the reason, stop, tell the developer what is done, what is left and how many agents it needs, and do not get the work done another way."

starts if input.tool_name in {"Agent", "Task"}

name := lower(trim_space(object.get(input.tool_input, "subagent_type", "general-purpose")))

# ---- the lines

may_start("claude", "librarian")

# The QC is told the name of the step and nothing else
may_start("claude", "qc") if {
	regex.match(
		`^(INSPECTION|SENTINEL) [a-z0-9-]+ [A-Za-z0-9-]+ [0-9]{1,2}[A-Z]?( [0-9][A-Za-z0-9-]*)?$`,
		trim_space(input.tool_input.prompt),
	)
}

may_start("qc", "librarian")

may_start("subagent", who) if not who in {"librarian", "qc"}

deny contains s.refuse(id, lines) if {
	s.agent
	starts
	not may_start(s.actor, name)
}

# Only a subagent sends messages, to its helpers and to the subagent that started it
may_write if {
	s.subagent
	s.facts.to == "subagent"
}

deny contains s.refuse(id, lines) if {
	s.agent
	input.tool_name == "SendMessage"
	not may_write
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

own_model := {"librarian", "qc", "web-fetch"}

never if contains(model, "fable")

never if contains(model, "opus")

never if name in {"fork", "controller", "orchestrator"}

# The gate counts only outside a project workspace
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
	model == ""
	not name in own_model
}

deny contains s.refuse(id, limit) if {
	some c in s.facts.commands
	c.prog == "claude"
	some a in c.args
	regex.match(`^(-p|--print)(=|$)`, a)
}
