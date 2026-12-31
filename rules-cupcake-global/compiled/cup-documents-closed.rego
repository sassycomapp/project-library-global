# METADATA
# scope: package
# title: "The Documents Are Closed to the Worker and the QC"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-DOCUMENTS-CLOSED
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.documents_closed

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-DOCUMENTS-CLOSED"

message := "The documents are closed to you. Everything that governs this task is in the Librarian's extract; work only from it. Is something missing in it, say what: a subagent ends with QUESTION, the QC asks the Librarian once. The Librarian adds the passage to the extract."

home(path) if regex.match(`^/mnt/c/dev/project-library-global(/|$)`, path)

home(path) if regex.match(`^/mnt/c/pdlf/pdlf-library/(specifications-local|policy-local|docs-local)(/|$)`, path)

home(path) if regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/(docs-local|docs)(/|$)`, path)

open_to_all(path) if startswith(path, "/mnt/c/dev/project-library-global/test-suite")

open_to_all(path) if startswith(path, "/mnt/c/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md")

open_to_all(path) if {
	s.actor == "qc"
	startswith(path, "/mnt/c/dev/project-library-global/security-global/")
}

open_to_all(path) if {
	some file in s.facts.handed
	s.under(path, file)
}

deny contains s.refuse(id, message) if {
	s.actor in {"subagent", "qc"}
	s.facts.project != ""
	some r in s.facts.reads
	home(r.path)
	not open_to_all(r.path)
}
