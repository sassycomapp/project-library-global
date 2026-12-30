# METADATA
# scope: package
# title: "Upkeep of the Knowledge Graph"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-KNOWLEDGE-GRAPH-UPKEEP
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.knowledge_graph_upkeep

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-KNOWLEDGE-GRAPH-UPKEEP"

message := "The maps, the catalogue and the index are kept by the Librarian alone, and doc-id and updated are written only by mb-doc-check. Tell the Librarian what changed."

others := {"controller", "orchestrator", "qc", "subagent"}

# The lines that only mb-doc-check writes
stamps(text) := {line |
	some raw in split(text, "\n")
	line := trim_space(raw)
	regex.match(`^(doc-id:\s*"?mb-[0-9a-f]{8}|updated:\s*"?\d{4}-\d{2}-\d{2})"?$`, line)
}

document if {
	some w in s.facts.writes
	endswith(w.path, ".md")
	not s.temporary(w.path)
}

deny contains s.refuse(id, message) if {
	s.actor in others
	some name in {"docmap.md", "sysmap.md"}
	s.touches(concat("", ["/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/", name]))
}

deny contains s.refuse(id, message) if {
	s.actor in others
	some name in {"build-docmap.py", "build-sysmap.py", "sync-gbrain.sh"}
	s.runs(name)
}

deny contains s.refuse(id, message) if {
	document
	some e in s.facts.edits
	count(stamps(e.new) - stamps(e.old)) > 0
}

deny contains s.refuse(id, message) if {
	document
	some c in s.facts.commands
	c.prog in {"sed", "perl"}
	regex.match(`doc-id|updated:`, c.line)
}
