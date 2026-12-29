# METADATA
# scope: package
# title: "Writes Stay Inside the Project"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-PROJECT-WRITE-BOUNDARY
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.project_write_boundary

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-PROJECT-WRITE-BOUNDARY"

message := "This place is outside the project. Prepare the file under pdlf-outputs, in the step's outside folder, as spec-execution-discipline sets out, and give the developer the command that puts it in place."

open_folders := {
	concat("", ["/mnt/c/dev/", s.facts.project]), "/mnt/c/dev/project-library-global", "/home/dev-p/.gstack",
	"/tmp", "/mnt/c/temp",
}

inside(path) if {
	some folder in open_folders
	s.under(path, folder)
}

inside(path) if {
	s.actor in {"controller", "librarian"}
	endswith(path, ".md")
	some folder in {"/mnt/c/pdlf", "/mnt/c/mybizz/mybizz-os-docs", "/mnt/c/mybizz/mybizz-config-docs"}
	s.under(path, folder)
}

deny contains s.refuse(id, message) if {
	s.facts.project != ""
	some w in s.facts.writes
	w.sure
	w.known
	not inside(w.path)
}
