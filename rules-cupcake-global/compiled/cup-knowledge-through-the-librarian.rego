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

searching := "Do not search for rules yourself. Ask the Librarian, a subagent through the Orchestrator, and say what the work is and what it must produce. The answer comes with the exact text and its address."

closed := "The documents are closed to you. Everything that governs this task is in the Librarian's files in the step's librarian folder; work only from them. Is something missing in them, say what: a subagent ends with QUESTION, the QC asks the Librarian once. The Librarian adds the passage to those files."

# ---- searching

others := {"controller", "orchestrator", "qc", "subagent"}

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

deny contains s.refuse(id, searching) if {
	s.actor in {"controller", "orchestrator", "qc"}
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

# ---- opening a document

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

deny contains s.refuse(id, closed) if {
	s.actor in {"subagent", "qc"}
	s.facts.project != ""
	some r in s.facts.reads
	home(r.path)
	not open_to_all(r.path)
}
