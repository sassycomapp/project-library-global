# METADATA
# scope: package
# title: "Limits of the Librarian"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-LIBRARIAN-LIMITS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.librarian_limits

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-LIBRARIAN-LIMITS"

message := "The Librarian keeps and supplies knowledge. It does not build, record, inspect or direct. Answer from the documents, or answer that no source exists."

documentation(place) if {
	endswith(place, ".md")
	not s.output(place)
	some folder in {
		"/mnt/c/pdlf", "/mnt/c/dev/project-library-global", "/mnt/c/data-mybizz-mgt",
		"/mnt/c/mybizz/mybizz-os-docs", "/mnt/c/mybizz/mybizz-config-docs",
	}
	s.under(place, folder)
}

documentation(place) if {
	endswith(place, ".md")
	not s.output(place)
	regex.match(`^/mnt/c/(dev/dev-[^/]+/[^/]+-project-library|mybizz/mb-[^/]+)/`, place)
}

documentation(place) if {
	s.step_folder(place, "librarian")
	endswith(place, "-extract.md")
}

documentation(place) if s.step_folder(place, "outside")

# Its lists, in the folder of the project library that Git ignores
documentation(place) if regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/temp/list-[^/]+\.yaml$`, place)

documentation(place) if s.temporary(place)

deny contains s.refuse(id, message) if {
	s.actor == "librarian"
	s.writes_an_app
}

deny contains s.refuse(id, message) if {
	s.actor == "librarian"
	some w in s.facts.writes
	w.sure
	w.known
	w.how != "mkdir"
	not documentation(w.path)
}

deny contains s.refuse(id, message) if {
	s.actor == "librarian"
	s.ledger_write
}

deny contains s.refuse(id, message) if {
	s.actor == "librarian"
	s.runs("pdlf-commit.sh")
}

deny contains s.refuse(id, message) if {
	s.actor == "librarian"
	s.task_command({"show", ""})
}

deny contains s.refuse(id, message) if {
	s.actor == "librarian"
	input.tool_name in {"Agent", "Task"}
}
