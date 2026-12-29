# METADATA
# scope: package
# title: "Protect the Release Path"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-PROTECT-RELEASE-PATH
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.protect_release_path

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-PROTECT-RELEASE-PATH"

message := "Build and release files exist only in the project's deploy repository and are written only by the PDLF steps that own them. Stop and tell the developer."

release(path) if s.base(path) in {"dockerfile", "docker-compose.yml", "compose.yaml", "start.sh", "package.json"}

release(path) if contains(path, "/.github/workflows/")

deny contains s.refuse(id, message) if {
	some w in s.facts.writes
	some place in {w.path, w.named}
	release(place)
	not regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-deploy/`, w.path)
	not s.temporary(w.path)
}
