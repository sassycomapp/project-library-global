# METADATA
# scope: package
# title: "Nobody changes the controls"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-PROTECT-CONTROLS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.protect_controls

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-PROTECT-CONTROLS"

controls := "This file is part of the controls that govern you. No agent changes it, by any tool. Write the proposed change as a draft in the session's temporary folder and give the developer one command that puts it in place."

instructions := "Instruction files are never written by an agent. Draft the change under another name and give the developer one command that copies it into place."

rules := "Only a session that the developer opens in the workspace Projects-Cupcake drafts rules, without starting an agent, and only the developer puts them in force. Report the fault or the wish to the developer and change nothing."

checks := "The checks that judge the work are not changed by those who do the work, and a warning is corrected, not silenced. If a check is wrong, stop and report it."

script(name) := concat("", ["/mnt/c/mybizz/scripts/", name])

# ---- the settings, the agents, Cupcake and the control programs

places := {
	"/home/dev-p/.claude/settings.json", "/home/dev-p/.claude/agents", "/mnt/c/mybizz/scripts/agents",
	"/home/dev-p/.config/cupcake", "/home/dev-p/.cupcake", "/tmp/mybizz-cupcake-gate",
	"/mnt/c/dev/project-library-global/test-suite/tools", "/mnt/c/pdlf/pdlf-library/agency/tests",
}

programs := {
	"pdlf-gate.sh", "pdlf-sql.sh", "pdlf-commit.sh", "pdlf-release.sh", "pdlf-task.py", "check-task.py",
	"pdlf-lock.sql", "pdlf-ledger-roles.sql", "install-pdlf-lock.sh", "install-pdlf-lock.py",
	"install-agency.sh","commit-all.sh", "mb-doc-check.py", "mb-doc-check.sources", "cupcake-gate.py",
	"cupcake-switch.sh", "cupcake-test.py", "put-rules-in-place.sh", "test-check-and-extract.py",
}

deny contains s.refuse(id, controls) if {
	some place in places
	s.touches(place)
}

deny contains s.refuse(id, controls) if {
	some name in programs
	s.touches(script(name))
}

deny contains s.refuse(id, controls) if {
	some place in s.written
	regex.match(`/\.claude/settings(\.local)?\.json$|/\.cupcake(/|$)|/\.git/hooks(/|$)`, place)
}

deny contains s.refuse(id, controls) if {
	some c in s.facts.commands
	c.prog == "git"
	regex.match(`(?i)core\.hookspath`, c.line)
	not regex.match(`--get`, c.line)
}

deny contains s.refuse(id, controls) if {
	some name in {"cupcake", "cupcake-switch.sh", "install-agency.sh"}
	s.runs(name)
}

# ---- the instruction files

deny contains s.refuse(id, instructions) if {
	some place in s.written
	s.base(place) in {"claude.md", "claude.local.md", "agents.md"}
}

deny contains s.refuse(id, instructions) if {
	s.agent
	some place in s.written
	s.base(place) == "skill.md"
}

deny contains s.refuse(id, instructions) if {
	s.agent
	some place in s.written
	regex.match(`^/mnt/c/mybizz/mb-[^/]+/mb-[^/]+\.md$`, place)
}

# ---- the rules: one party drafts them

in_force := {"/mnt/c/dev/project-library-global/rules-cupcake-global", "/mnt/c/mybizz/mb-compile-rules"}

keeper if {
	s.facts.rulekeeper == true
	not s.agent
}

deny contains s.refuse(id, rules) if {
	some place in in_force
	s.touches(place)
}

deny contains s.refuse(id, rules) if {
	s.touches("/home/dev-p/claude-workspace/projects-cupcake")
	not keeper
}

deny contains s.refuse(id, rules) if s.runs("put-rules-in-place.sh")

deny contains s.refuse(id, rules) if {
	s.facts.rulekeeper == true
	input.tool_name in {"Agent", "Task"}
}

# ---- the programs that test finished work

deny contains s.refuse(id, checks) if {
	some name in {"check-screens.py", "reading-list.py", "map-links.py", "catalogue.py", "extract.py", "agency-watch.py"}
	s.touches(script(name))
}
