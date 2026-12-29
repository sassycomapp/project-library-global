# METADATA
# scope: package
# title: "Knowledge Enters Memory Only Through the Governor"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-GOVERNED-MEMORY-ONLY
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.governed_memory_only

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-GOVERNED-MEMORY-ONLY"

message := "Knowledge reaches memory only through mb-submit-memory and the memory governor, after the developer's approval. Pass it to the Librarian."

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

deny contains s.refuse(id, message) if gbrain_tool in changing

deny contains s.refuse(id, message) if {
	s.agent
	gbrain_tool in advisory
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "gbrain"
	c.sub in {"put", "delete", "import", "link", "unlink", "tag", "untag"}
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "gbrain"
	regex.match(`^gbrain (files upload|config set)\b`, c.line)
}

deny contains s.refuse(id, message) if {
	s.agent
	some c in s.facts.commands
	c.prog == "gbrain"
	c.sub in advisory
}

deny contains s.refuse(id, message) if {
	not s.actor in {"developer", "librarian"}
	some c in s.facts.commands
	c.prog in {"curl", "wget"}
	regex.match(`(127\.0\.0\.1|localhost):8321`, c.line)
	regex.match(`\s(-d|--data\S*|--json|-F|-T|-X\s*(POST|PUT|PATCH|DELETE)|--request[= ](POST|PUT|PATCH|DELETE)|--post-\S+)`, c.line)
}
