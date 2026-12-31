# METADATA
# scope: package
# title: "No way round the permissions, and no way out"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-ESCAPE
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_escape

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-NO-ESCAPE"

permissions := "Auto mode, bypass mode and work outside the sandbox are not allowed. Do what can be done within the permissions, and report what cannot."

windows := "This Windows command is not allowed here. The ledger is reached with pdlf-sql.sh. If the task needs Windows itself, report it to the Orchestrator, or in the developer's own session run the command without encoding it and within the other rules."

network := "This address is not on the allowlist, or the command sends a file out. Name the address and the reason to the developer, and stop."

browser := "This browser is the developer's own, with the developer's accounts signed in, and it is closed to agents. Use the separate test browser of the test suite. If the work needs the developer's browser, report it."

# ---- the mode and the sandbox

free := {"auto", "bypassPermissions"}

deny contains s.refuse(id, permissions) if {
	some c in s.facts.commands
	c.prog == "claude"
	some a in c.args
	a in {"--dangerously-skip-permissions", "--allow-dangerously-skip-permissions"}
}

deny contains s.refuse(id, permissions) if {
	some c in s.facts.commands
	c.prog == "claude"
	regex.match(`--permission-mode[= ](auto|bypassPermissions)\b`, c.line)
}

deny contains s.refuse(id, permissions) if {
	regex.match(`(^|__)(start_session|set_session_permission_mode)$`, input.tool_name)
	some value in input.tool_input
	value in free
}

deny contains s.refuse(id, permissions) if {
	s.agent
	input.tool_name == "Bash"
	input.tool_input.dangerouslyDisableSandbox == true
	some c in s.facts.commands
	not c.prog in {
		"docker", "trivy", "cosign", "zap.sh", "pdlf-sql.sh", "pdlf-commit.sh", "pdlf-task.py", "ts_local.sh",
		"gbrain", "cd", "echo", "",
	}
}

# ---- Windows programs

deny contains s.refuse(id, windows) if {
	s.agent
	some c in s.facts.commands
	c.exe
}

deny contains s.refuse(id, windows) if {
	some c in s.facts.commands
	c.prog in {"powershell.exe", "pwsh.exe"}
	some a in c.args
	regex.match(`(?i)^[-/](e|ec|en|enc[a-z]*)$`, a)
}

# ---- the network

allowed_hosts := {
	"github.com", "api.github.com", "raw.githubusercontent.com", "api.openai.com", "api.voyageai.com",
	"mybizz.live", "pypi.org",
}

known(host) if host in allowed_hosts

known(host) if endswith(host, ".mybizz.live")

known(host) if s.own_address(host)

deny contains s.refuse(id, network) if {
	some host in s.facts.hosts
	not known(host)
}

deny contains s.refuse(id, network) if {
	some host in s.facts.hosts
	not s.own_address(host)
	some c in s.facts.commands
	c.prog == "curl"
	regex.match(`\s(-T|--upload-file|-F|--form)\b|\s(-d|--data|--data-binary|--data-urlencode)[= ]?@`, c.line)
}

deny contains s.refuse(id, network) if {
	some c in s.facts.commands
	regex.match(`^gh gist create\b`, c.line)
}

deny contains s.refuse(id, network) if {
	s.subagent
	input.tool_name in {"WebFetch", "WebSearch"}
	s.facts.agent_type != "web-fetch"
}

# ---- the developer's own browser

deny contains s.refuse(id, browser) if {
	s.agent
	regex.match(`(?i)^mcp__claude[-_]in[-_]chrome__`, input.tool_name)
}
