# METADATA
# scope: package
# title: "Acts that belong to the developer"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-DEVELOPER-ONLY-ACTS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.developer_only_acts

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-DEVELOPER-ONLY-ACTS"

approvals := "Only the developer approves a gate or releases a task by hand. Present the summary, give the developer the command, wait, and then read the ledger to see the approval."

publishing := "Commits, pushes, merges, tags, releases and deployments are the developer's. In a PDLF run, the project's own repositories are saved with pdlf-commit.sh and in no other way."

installing := "Installing, connecting or upgrading anything is the developer's decision, whatever newer version exists. Name what is needed and why, and stop."

# ---- approvals

deny contains s.refuse(id, approvals) if {
	some c in s.facts.commands
	c.prog == "pdlf-gate.sh"
	not "--check" in c.args
}

deny contains s.refuse(id, approvals) if {
	some name in {"pdlf-release.sh", "install-pdlf-lock.sh", "install-pdlf-lock.py"}
	s.runs(name)
}

deny contains s.refuse(id, approvals) if {
	some text in s.facts.sql
	regex.match(`(?i)\b(insert\s+into|update|delete\s+from|merge\s+into|copy)\s+(only\s+)?"?(public"?\s*\.\s*)?"?(gates|tasks)\b`, text)
}

deny contains s.refuse(id, approvals) if {
	input.tool_name == "Bash"
	regex.match(`(-U\s*|--username[= ]|\buser=|\bPGUSER=|//)["']?pdlf_(developer|checker|owner)\b`, input.tool_input.command)
}

deny contains s.refuse(id, approvals) if {
	s.runs("pdlf-task.py")
	some c in s.facts.commands
	"MB_LEDGER_TEST" in c.env
}

# ---- commits, releases and deployments

deny contains s.refuse(id, publishing) if {
	some sub in {"commit", "push", "merge", "pull"}
	count(s.git(sub)) > 0
}

deny contains s.refuse(id, publishing) if {
	some c in s.git("tag")
	some a in c.args
	not startswith(a, "-")
	count({x | some x in c.args; regex.match(`^(-l|--list|--contains|--no-contains|--points-at|--merged|--no-merged|--sort.*|-n\d*)$`, x)}) == 0
}

deny contains s.refuse(id, publishing) if {
	some c in s.facts.commands
	c.prog == "git"
	"--no-verify" in c.args
}

deny contains s.refuse(id, publishing) if s.runs("deploy.sh")

deny contains s.refuse(id, publishing) if {
	some c in s.facts.commands
	c.prog == "commit-all.sh"
	c.args != ["--status"]
}

deny contains s.refuse(id, publishing) if {
	some c in s.facts.commands
	c.prog == "gh"
	regex.match(`^gh (pr merge|release|workflow run|repo (create|delete|rename|edit))\b`, c.line)
}

deny contains s.refuse(id, publishing) if {
	some c in s.facts.commands
	c.prog in {"npm", "yarn", "pnpm", "bun"}
	c.sub == "publish"
}

deny contains s.refuse(id, publishing) if {
	some c in s.facts.commands
	c.prog == "docker"
	c.sub == "push"
}

# ---- installs, connections and upgrades

deny contains s.refuse(id, installing) if {
	some c in s.facts.commands
	c.prog in {"sudo", "apt", "apt-get", "snap", "pipx"}
	not looks(c)
}

looks(c) if {
	c.prog != "sudo"
	c.sub in {"list", "show", "search", "info", "policy"}
}

changes := {
	"pip": {"install", "uninstall"},
	"npm": {"install", "i", "ci", "add", "update", "remove", "uninstall"},
	"yarn": {"install", "add", "upgrade", "update", "remove"},
	"pnpm": {"install", "i", "add", "update", "remove"},
	"bun": {"install", "i", "add", "update", "remove"},
	"cargo": {"add", "install"},
	"go": {"get", "install"},
	"uv": {"add", "remove"},
	"claude": {"update", "upgrade", "install"},
	"gbrain": {"upgrade", "migrate", "init"},
}

deny contains s.refuse(id, installing) if {
	some c in s.facts.commands
	c.sub in changes[c.prog]
}

deny contains s.refuse(id, installing) if {
	some c in s.facts.commands
	regex.match(`^(uv pip (install|uninstall)|claude mcp (add\S*|remove)|claude plugin (install|update|uninstall))\b`, c.line)
}

deny contains s.refuse(id, installing) if {
	input.tool_name == "Skill"
	some value in input.tool_input
	value == "gstack-upgrade"
}

deny contains s.refuse(id, installing) if {
	some place in s.written
	s.base(place) in {
		".mcp.json", "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock", "poetry.lock", "uv.lock",
		"pipfile.lock", "cargo.lock", "go.sum",
	}
}
