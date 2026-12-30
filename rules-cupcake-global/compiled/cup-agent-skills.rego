# METADATA
# scope: package
# title: "Each Agent Its Own Skills"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-AGENT-SKILLS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.agent_skills

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-AGENT-SKILLS"

message := "This skill belongs to another agent. Do your own part with your own skills, and pass the rest along your line of command."

skills := {
	"controller": {"mb-step-breakdown", "mb-agent-direction", "mb-run-monitor", "mb-fault-correction", "mb-developer-report"},
	"librarian": {"mb-catalogue", "mb-extract", "mb-map-keeper", "mb-project-docs", "mb-sysdoc-creator", "mb-submit-memory"},
	"orchestrator": {"pdlf-init", "mb-task-assignment", "mb-correction-round", "mb-ledger-record", "mb-planned-stop"},
	"qc": {"mb-acceptance-criteria", "mb-output-inspection", "mb-findings-report", "mb-task-release", "mb-fault-tracing", "mb-sentinel-review"},
	"developer": {"mb-compile-rules"},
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

deny contains s.refuse(id, message) if {
	s.agent
	s.actor != "subagent"
	not own(called)
	called
}

deny contains s.refuse(id, message) if {
	s.actor == "subagent"
	reserved(called)
}

deny contains s.refuse(id, message) if {
	s.agent
	some place in s.opened
	found := regex.find_all_string_submatch_n(`/(?:\.claude|\.config/opencode)/skills/([^/]+)/skill\.md$`, place, 1)
	name := found[0][1]
	reserved(name)
	not own(name)
}
