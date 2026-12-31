# METADATA
# scope: package
# title: "Knowledge enters memory only through the governor"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-GOVERNED-MEMORY-ONLY
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.governed_memory_only

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-GOVERNED-MEMORY-ONLY"

memory := "Knowledge reaches memory only through mb-submit-memory and the memory governor, after the developer's approval. Pass it to the Librarian."

stamps := "The maps, the catalogue and the index are kept by the Librarian alone, and doc-id and updated are written only by mb-doc-check. Tell the Librarian what changed."

# ---- GBrain and the governor

changing := {
	"put_page", "delete_page", "restore_page", "revert_version", "purge_deleted_pages", "put_raw_data", "capture",
	"add_link", "remove_link", "add_tag", "remove_tag", "add_timeline_entry", "extract_facts", "extract_entities",
	"file_upload", "sources_add", "sources_remove", "schema_apply_mutations", "migrate_embeddings", "takes_add",
	"takes_update", "takes_supersede",
}

advisory := {"remember", "forget", "forget_fact"}

gbrain_tool := name if {
	parts := split(input.tool_name, "__")
	count(parts) == 3
	contains(parts[1], "gbrain")
	name := parts[2]
}

deny contains s.refuse(id, memory) if gbrain_tool in changing

deny contains s.refuse(id, memory) if {
	s.agent
	gbrain_tool in advisory
}

deny contains s.refuse(id, memory) if {
	some c in s.facts.commands
	c.prog == "gbrain"
	c.sub in {"put", "delete", "import", "link", "unlink", "tag", "untag", "capture"}
}

deny contains s.refuse(id, memory) if {
	some c in s.facts.commands
	c.prog == "gbrain"
	regex.match(`^gbrain (files upload|config set)\b`, c.line)
}

deny contains s.refuse(id, memory) if {
	some c in s.facts.commands
	c.prog == "gbrain"
	c.sub == "sources"
	words := [a | some a in c.args; not startswith(a, "-")]
	count(words) > 1
	not words[1] in {"list", "status", "current", "archived", "audit"}
}

deny contains s.refuse(id, memory) if {
	s.agent
	some c in s.facts.commands
	c.prog == "gbrain"
	c.sub in advisory
}

deny contains s.refuse(id, memory) if {
	not s.actor in {"developer", "librarian"}
	some c in s.facts.commands
	c.prog in {"curl", "wget"}
	regex.match(`(127\.0\.0\.1|localhost):8321`, c.line)
	regex.match(`\s(-d|--data\S*|--json|-F|-T|-X\s*(POST|PUT|PATCH|DELETE)|--request[= ](POST|PUT|PATCH|DELETE)|--post-\S+)`, c.line)
}

# ---- doc-id and updated

stamped(text) := {line |
	some raw in split(text, "\n")
	line := trim_space(raw)
	regex.match(`^(doc-id:\s*"?mb-[0-9a-f]{8}|updated:\s*"?\d{4}-\d{2}-\d{2})"?$`, line)
}

document if {
	some w in s.facts.writes
	endswith(w.path, ".md")
	not s.temporary(w.path)
}

deny contains s.refuse(id, stamps) if {
	document
	some e in s.facts.edits
	count(stamped(e.new) - stamped(e.old)) > 0
}

deny contains s.refuse(id, stamps) if {
	document
	some c in s.facts.commands
	c.prog in {"sed", "perl"}
	regex.match(`doc-id|updated:`, c.line)
}
