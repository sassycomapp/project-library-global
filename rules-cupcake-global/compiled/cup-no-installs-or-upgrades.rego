# METADATA
# scope: package
# title: "No Installs or Upgrades"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-INSTALLS-OR-UPGRADES
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_installs_or_upgrades

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-NO-INSTALLS-OR-UPGRADES"

message := "Installing, connecting or upgrading anything is the developer's decision, whatever newer version exists. Name what is needed and why, and stop."

deny contains s.refuse(id, message) if {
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

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.sub in changes[c.prog]
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	regex.match(`^(uv pip (install|uninstall)|claude mcp (add\S*|remove)|claude plugin (install|update|uninstall))\b`, c.line)
}

deny contains s.refuse(id, message) if {
	input.tool_name == "Skill"
	some value in input.tool_input
	value == "gstack-upgrade"
}

deny contains s.refuse(id, message) if {
	some place in s.written
	s.base(place) in {
		".mcp.json", "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock", "poetry.lock", "uv.lock",
		"pipfile.lock", "cargo.lock", "go.sum",
	}
}
