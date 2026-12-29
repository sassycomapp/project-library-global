# METADATA
# scope: package
# title: "Windows Programs Only in the Developer's Own Session"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-WINDOWS-PROGRAMS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.windows_programs

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-WINDOWS-PROGRAMS"

message := "This Windows command is not allowed here. The ledger is reached with pdlf-sql.sh. If the task needs Windows itself, report it to the Orchestrator, or in the developer's own session run the command without encoding it and within the other rules."

deny contains s.refuse(id, message) if {
	s.agent
	some c in s.facts.commands
	c.exe
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog in {"powershell.exe", "pwsh.exe"}
	some a in c.args
	regex.match(`(?i)^[-/](e|ec|en|enc[a-z]*)$`, a)
}
