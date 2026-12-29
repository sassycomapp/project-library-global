# METADATA
# scope: package
# title: "Approvals Belong to the Developer"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-DEVELOPER-ONLY-APPROVALS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.developer_only_approvals

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-DEVELOPER-ONLY-APPROVALS"

message := "Only the developer approves a gate or releases a task by hand. Present the summary, give the developer the command, wait, and then read the ledger to see the approval."

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "pdlf-gate.sh"
	not "--check" in c.args
}

deny contains s.refuse(id, message) if {
	some name in {"pdlf-release.sh", "install-pdlf-lock.sh", "install-pdlf-lock.py"}
	s.runs(name)
}

deny contains s.refuse(id, message) if {
	some text in s.facts.sql
	regex.match(`(?i)\b(insert\s+into|update|delete\s+from|merge\s+into|copy)\s+(only\s+)?"?(public"?\s*\.\s*)?"?(gates|tasks)\b`, text)
}

deny contains s.refuse(id, message) if {
	input.tool_name == "Bash"
	regex.match(`(-U\s*|--username[= ]|\buser=|\bPGUSER=|//)["']?pdlf_(developer|checker|owner)\b`, input.tool_input.command)
}

deny contains s.refuse(id, message) if {
	s.runs("pdlf-task.py")
	some c in s.facts.commands
	"MB_LEDGER_TEST" in c.env
}
