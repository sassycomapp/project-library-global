# METADATA
# scope: package
# title: "Protect the Governance Controls"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-PROTECT-GOVERNANCE-CONTROLS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.protect_governance_controls

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-PROTECT-GOVERNANCE-CONTROLS"

message := "This file is part of the controls that govern you. No agent changes it, by any tool. Write the proposed change as a draft in the session's temporary folder and give the developer one command that puts it in place."

places := {
	"/home/dev-p/.claude/settings.json", "/home/dev-p/.claude/agents", "/mnt/c/mybizz/scripts/agents",
	"/home/dev-p/.config/cupcake", "/home/dev-p/.cupcake",
}

programs := {
	"pdlf-gate.sh", "pdlf-sql.sh", "pdlf-commit.sh", "pdlf-release.sh", "pdlf-task.py", "check-task.py",
	"pdlf-lock.sql", "pdlf-ledger-roles.sql", "install-pdlf-lock.sh", "install-pdlf-lock.py",
	"install-agency.sh", "protected-files-hook.sh", "commit-all.sh", "mb-doc-check.py", "mb-doc-check.sources", "cupcake-gate.py",
	"cupcake-switch.sh", "cupcake-test.py", "agent-limits.sh", "agent-limits.json",
}

deny contains s.refuse(id, message) if {
	some place in places
	s.touches(place)
}

deny contains s.refuse(id, message) if {
	some name in programs
	s.touches(concat("", ["/mnt/c/mybizz/scripts/", name]))
}

deny contains s.refuse(id, message) if {
	some place in s.written
	regex.match(`/\.claude/settings(\.local)?\.json$|/\.cupcake(/|$)|/\.git/hooks(/|$)`, place)
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "git"
	regex.match(`(?i)core\.hookspath`, c.line)
	not regex.match(`--get`, c.line)
}

deny contains s.refuse(id, message) if {
	some name in {"cupcake", "cupcake-switch.sh", "install-agency.sh"}
	s.runs(name)
}

deny contains s.refuse(id, message) if {
	s.agent
	s.touches("/mnt/c/dev/project-library-global/rules-cupcake-global")
}
