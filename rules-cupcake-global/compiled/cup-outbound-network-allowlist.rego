# METADATA
# scope: package
# title: "Outbound Network Access Is by Allowlist"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-OUTBOUND-NETWORK-ALLOWLIST
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.outbound_network_allowlist

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-OUTBOUND-NETWORK-ALLOWLIST"

message := "This address is not on the allowlist, or the command sends a file out. Name the address and the reason to the developer, and stop."

allowed_hosts := {
	"github.com", "api.github.com", "raw.githubusercontent.com", "api.openai.com", "api.voyageai.com",
	"mybizz.live", "pypi.org",
}

known(host) if host in allowed_hosts

known(host) if endswith(host, ".mybizz.live")

known(host) if s.own_address(host)

deny contains s.refuse(id, message) if {
	some host in s.facts.hosts
	not known(host)
}

deny contains s.refuse(id, message) if {
	some host in s.facts.hosts
	not s.own_address(host)
	some c in s.facts.commands
	c.prog == "curl"
	regex.match(`\s(-T|--upload-file|-F|--form)\b|\s(-d|--data|--data-binary|--data-urlencode)[= ]?@`, c.line)
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	regex.match(`^gh gist create\b`, c.line)
}

deny contains s.refuse(id, message) if {
	s.subagent
	input.tool_name in {"WebFetch", "WebSearch"}
	s.facts.agent_type != "web-fetch"
}
