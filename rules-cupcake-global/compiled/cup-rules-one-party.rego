# METADATA
# scope: package
# title: "One Party Drafts the Rules"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-RULES-ONE-PARTY
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.rules_one_party

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-RULES-ONE-PARTY"

message := "Only a session that the developer opens in the workspace Projects-Cupcake drafts rules, without starting an agent, and only the developer puts them in force. Report the fault or the wish to the developer and change nothing."

in_force := {"/mnt/c/dev/project-library-global/rules-cupcake-global", "/mnt/c/mybizz/mb-compile-rules"}

keeper if {
	s.facts.rulekeeper == true
	not s.agent
}

deny contains s.refuse(id, message) if {
	some place in in_force
	s.touches(place)
}

deny contains s.refuse(id, message) if {
	s.touches("/home/dev-p/claude-workspace/projects-cupcake")
	not keeper
}

deny contains s.refuse(id, message) if s.runs("put-rules-in-place.sh")

deny contains s.refuse(id, message) if {
	s.facts.rulekeeper == true
	input.tool_name in {"Agent", "Task"}
}
