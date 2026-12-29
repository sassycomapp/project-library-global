# METADATA
# scope: package
# title: "No Destructive Database Commands"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-DESTRUCTIVE-DATABASE-COMMANDS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_destructive_database_commands

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-NO-DESTRUCTIVE-DATABASE-COMMANDS"

message := "This command would destroy data or remove a protection in the database. Stop and tell the developer."

deny contains s.refuse(id, message) if {
	some text in s.facts.sql
	some pattern in {
		`(?i)\bdrop\s+(materialized\s+)?(table|database|schema|index|rule|function|role|view)\b`,
		`(?i)\btruncate\s+(table\s+|only\s+)*["a-z_]`,
		`(?i)\balter\s+table\b[^;]*\b(drop|disable\s+(trigger|rule))\b`,
	}
	regex.match(pattern, text)
}

deny contains s.refuse(id, message) if {
	some text in s.facts.sql
	some statement in split(text, ";")
	regex.match(`(?i)\bdelete\s+from\s+["a-z_]`, statement)
	not regex.match(`(?i)\bwhere\b`, statement)
}
