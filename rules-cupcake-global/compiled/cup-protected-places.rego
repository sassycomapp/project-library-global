# METADATA
# scope: package
# title: "Protected places"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-PROTECTED-PLACES
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.protected_places

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-PROTECTED-PLACES"

protected := "This place is protected. App 2 changes only by a release, third-party copies are read-only, and the other places are the developer's. Stop and tell the developer."

dependencies := "In anvil.yaml an agent changes only tables and the sign-in settings, one edit at a time, with the anvil-yaml skill. Dependencies are changed by the developer in the Anvil editor."

release := "Build and release files exist only in the project's deploy repository and are written only by the PDLF steps that own them. Stop and tell the developer."

# ---- the places

copies := {
	"/mnt/c/mybizz/anvil-agent-references", "/mnt/c/mybizz/gstack", "/mnt/c/mybizz/archify", "/mnt/c/mybizz/minimax-skills",
	"/mnt/c/mybizz/matt-pocock-skills-source", "/home/dev-p/gbrain", "/mnt/c/data-mybizz-mgt/tools and apps",
	"/mnt/c/data-mybizz-mgt/creative",
}

deny contains s.refuse(id, protected) if {
	some place in s.written
	regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-app2(/|$)`, place)
}

deny contains s.refuse(id, protected) if {
	some w in s.facts.writes
	w.sure
	regex.match(`^/mnt/c/[^/]+$`, w.path)
}

deny contains s.refuse(id, protected) if {
	some folder in copies
	s.touches(folder)
}

# ---- the dependencies in anvil.yaml

keys := `\b(dependencies|dep_id|resolution_hints|app_id|version_tag|package_name)["']?\s*:`

held(text) := [line | some line in split(text, "\n"); regex.match(keys, line)]

manifest if {
	some place in s.written
	s.base(place) == "anvil.yaml"
	not s.temporary(place)
}

deny contains s.refuse(id, dependencies) if {
	manifest
	input.tool_name in {"Write", "Bash"}
}

deny contains s.refuse(id, dependencies) if {
	manifest
	some e in s.facts.edits
	held(e.old) != held(e.new)
}

# ---- the files that decide what is built or run

builds(path) if s.base(path) in {"dockerfile", "docker-compose.yml", "compose.yaml", "start.sh", "package.json"}

builds(path) if contains(path, "/.github/workflows/")

deny contains s.refuse(id, release) if {
	some w in s.facts.writes
	some place in {w.path, w.named}
	builds(place)
	not regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-deploy/`, w.path)
	not s.temporary(w.path)
}
