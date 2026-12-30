# METADATA
# scope: package
# title: "Knowledge Through the Librarian"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-KNOWLEDGE-THROUGH-THE-LIBRARIAN
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.knowledge_through_the_librarian

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-KNOWLEDGE-THROUGH-THE-LIBRARIAN"

message := "Do not search for rules yourself. Ask the Librarian, a subagent through the Orchestrator, and say what the work is and what it must produce. The answer comes with the exact text and its address."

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

deny contains s.refuse(id, message) if {
	s.actor in others
	some name in asked
	name in looking
}

deny contains s.refuse(id, message) if {
	s.agent
	"query" in asked
}

deny contains s.refuse(id, message) if {
	s.actor in {"controller", "orchestrator", "qc"}
	input.tool_name in {"WebSearch", "WebFetch"}
}

deny contains s.refuse(id, message) if {
	s.actor in others
	some folder in array.concat(s.facts.searches, s.facts.listings)
	folder in tops
}

# In a project, the names of the files may be listed; the documents are not searched
deny contains s.refuse(id, message) if {
	s.actor in others
	some folder in s.facts.searches
	project(folder)
}
