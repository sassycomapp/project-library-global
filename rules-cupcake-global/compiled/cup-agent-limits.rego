# METADATA
# scope: package
# title: "Limit on Agents"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-AGENT-LIMITS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.agent_limits

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-AGENT-LIMITS"

message := "This start is outside the limit on agents, which only the developer sets. Either this session has started its full number, or the agent would run on Opus without permission, or the call names no model. Name the lightest model that does the work. When the number or Opus is the reason, stop, tell the developer what is done, what is left and how many agents it needs, and do not get the work done another way."

starts if input.tool_name in {"Agent", "Task"}

name := lower(trim_space(object.get(input.tool_input, "subagent_type", "general-purpose")))

default model := ""

model := lower(trim_space(input.tool_input.model))

# These carry a model of their own; every other agent would take over the model of the session
own_model := {"orchestrator", "librarian", "qc", "web-fetch"}

heavy if regex.match(`opus|fable`, model)

heavy if name in {"fork", "controller"}

deny contains s.refuse(id, message) if {
	starts
	s.facts.limits.started >= s.facts.limits.agents
}

deny contains s.refuse(id, message) if {
	starts
	heavy
	not s.facts.limits.opus
}

deny contains s.refuse(id, message) if {
	starts
	model == ""
	not name in own_model
	not heavy
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "claude"
	some a in c.args
	regex.match(`^(-p|--print)(=|$)`, a)
}

deny contains s.refuse(id, message) if s.runs("agent-limits.sh")
