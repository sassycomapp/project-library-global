# METADATA
# scope: package
# title: "Knowledge comes through the Librarian"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-KNOWLEDGE-THROUGH-THE-LIBRARIAN
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.knowledge_through_the_librarian

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-KNOWLEDGE-THROUGH-THE-LIBRARIAN"

searching := "Do not search for rules yourself. Look in the step's librarian folder; ask the Librarian for what is not there, and say what the work is and what it must produce."

paid := "The GBrain tool query pays an outside AI and is not used. Use search, then get_page."

closed := "The documents are closed to you. Everything that governs this task is in the Librarian's files in the step's librarian folder; work only from them. Is something missing in them, say what: a subagent ends with QUESTION, the QC asks the Librarian once. The Librarian adds the passage to those files."

another := "This is the librarian folder of another step. Look in the folder of the step under way, and ask the Librarian for what is not there. The Librarian looks through the earlier steps."

# ---- searching

others := {"claude", "qc", "subagent"}

looking := {
	"query", "search", "get_page", "get_chunks", "get_links", "get_backlinks", "traverse_graph", "list_pages", "recall",
	"think", "ask",
}

tops := {"/", "/mnt", "/mnt/c", "/mnt/c/mybizz", "/mnt/c/pdlf", "/mnt/c/dev", "/mnt/c/dev/project-library-global"}

project(folder) if regex.match(`^/mnt/c/dev/dev-[^/]+(/[^/]+-project-library)?$`, folder)

asked contains name if {
	startswith(input.tool_name, "mcp__gbrain__")
	name := substring(input.tool_name, 13, -1)
}

asked contains name if {
	some c in s.facts.commands
	c.prog == "gbrain"
	name := replace(c.sub, "-", "_")
}

deny contains s.refuse(id, searching) if {
	s.actor in others
	some name in asked
	name in looking
}

deny contains s.refuse(id, searching) if {
	s.agent
	"query" in asked
}

deny contains s.refuse(id, paid) if {
	s.actor == "developer"
	"query" in asked
}

deny contains s.refuse(id, searching) if {
	s.actor in {"claude", "qc"}
	input.tool_name in {"WebSearch", "WebFetch"}
}

deny contains s.refuse(id, searching) if {
	s.actor in others
	some folder in array.concat(s.facts.searches, s.facts.listings)
	folder in tops
}

deny contains s.refuse(id, searching) if {
	s.actor in others
	some folder in s.facts.searches
	project(folder)
}

# A search through a folder of documents, below the top of a library too
deny contains s.refuse(id, searching) if {
	s.actor in others
	some folder in s.facts.searches
	home(folder)
	not open_to_all(folder)
}

# ---- opening a document

home(path) if regex.match(`^/mnt/c/dev/project-library-global(/|$)`, path)

home(path) if regex.match(`^/mnt/c/pdlf/pdlf-library/(specifications-local|policy-local|docs-local)(/|$)`, path)

home(path) if regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/(docs-local|docs)(/|$)`, path)

home(path) if regex.match(`^/mnt/c/(mybizz/mybizz-os-docs|mybizz/mybizz-config-docs|data-mybizz-mgt)(/|$)`, path)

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

deny contains s.refuse(id, closed) if {
	s.actor in {"subagent", "qc"}
	s.facts.project != ""
	some r in s.facts.reads
	home(r.path)
	not open_to_all(r.path)
}

# ---- the librarian folder of another step

elsewhere(place) if {
	s.step_folder(place, "librarian")
	not s.under(place, s.facts.step)
}

# The folder of another step, or of all steps: a search through it goes through their librarian folders too
holds_another(folder) if {
	s.output(folder)
	count(split(folder, "/")) < 9
	not s.under(folder, s.facts.step)
}

looked contains place if some place in s.opened

looked contains place if some place in s.facts.searches

looked contains place if some place in s.facts.listings

looked contains place if some place in s.facts.through

looked contains place if some place in s.facts.listed

deny contains s.refuse(id, another) if {
	s.actor in {"claude", "qc"}
	s.facts.step != ""
	some place in looked
	elsewhere(place)
}

deny contains s.refuse(id, another) if {
	s.actor in {"claude", "qc"}
	s.facts.step != ""
	some folder in s.facts.through
	holds_another(folder)
}
