# METADATA
# scope: package
# title: "Protected Places"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-PROTECTED-PLACES
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.protected_places

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-PROTECTED-PLACES"

message := "This place is protected. App 2 changes only by a release, third-party copies are read-only, and the other places are the developer's. Stop and tell the developer."

copies := {
	"/mnt/c/mybizz/anvil-agent-references", "/mnt/c/mybizz/gstack", "/mnt/c/mybizz/archify", "/mnt/c/mybizz/minimax-skills",
	"/mnt/c/mybizz/matt-pocock-skills-source", "/home/dev-p/gbrain", "/mnt/c/data-mybizz-mgt/tools and apps",
	"/mnt/c/data-mybizz-mgt/creative",
}

deny contains s.refuse(id, message) if {
	some place in s.written
	regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-app2(/|$)`, place)
}

deny contains s.refuse(id, message) if {
	some w in s.facts.writes
	w.sure
	regex.match(`^/mnt/c/[^/]+$`, w.path)
}

deny contains s.refuse(id, message) if {
	some folder in copies
	s.touches(folder)
}

deny contains s.refuse(id, message) if {
	some w in s.facts.writes
	w.how == "delete"
	w.repo
	not s.temporary(w.path)
}
