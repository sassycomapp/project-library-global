# METADATA
# scope: package
# title: "The Dependencies in anvil.yaml Are the Developer's"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-ANVIL-YAML-DEPENDENCIES
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.anvil_yaml_dependencies

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-ANVIL-YAML-DEPENDENCIES"

message := "In anvil.yaml an agent changes only tables and the sign-in settings, one edit at a time, with the anvil-yaml skill. Dependencies are changed by the developer in the Anvil editor."

keys := `\b(dependencies|dep_id|resolution_hints|app_id|version_tag|package_name)["']?\s*:`

held(text) := [line | some line in split(text, "\n"); regex.match(keys, line)]

manifest if {
	some place in s.written
	s.base(place) == "anvil.yaml"
	not s.temporary(place)
}

deny contains s.refuse(id, message) if {
	manifest
	input.tool_name in {"Write", "Bash"}
}

deny contains s.refuse(id, message) if {
	manifest
	some e in s.facts.edits
	held(e.old) != held(e.new)
}
