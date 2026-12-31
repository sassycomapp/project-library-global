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

windows := "This Windows command is not allowed here. The ledger is reached with pdlf-sql.sh. If the task needs Windows itself, tell the developer, or in the developer's own session run the command without encoding it and within the other rules."

network := "This address is not on the allowlist, or the command sends a file out or writes to GitHub. Name the address and the reason to the developer, and stop."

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
	not stays_outside(c)
}

# A program by its bare name, or the real file itself
real := {
	"/mnt/c/mybizz/scripts/pdlf-sql.sh", "/mnt/c/mybizz/scripts/pdlf-commit.sh", "/mnt/c/mybizz/scripts/pdlf-task.py",
	"/mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh", "/home/dev-p/mybizz-test-tools/zap_2.17.0/zap.sh",
	"/home/dev-p/gbrain/src/cli.ts", "/usr/bin/docker", "/home/dev-p/mybizz-test-tools/bin/trivy",
	"/home/dev-p/mybizz-test-tools/bin/cosign",
}

stays_outside(c) if {
	c.prog in {
		"docker", "trivy", "cosign", "zap.sh", "pdlf-sql.sh", "pdlf-commit.sh", "pdlf-task.py", "ts_local.sh",
		"gbrain", "cd", "echo", "",
	}
	object.get(c, "file", "") in (real | {""})
	every name in c.env { not name in {"PATH", "BASH_ENV", "LD_PRELOAD", "PYTHONPATH"} }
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
	sends_a_file(c)
}

sends_a_file(c) if {
	c.prog == "curl"
	regex.match(`\s(-T|--upload-file|-F|--form)\b|\s(-d|--data|--data-binary|--data-urlencode)[= ]?@`, c.line)
}

sends_a_file(c) if {
	c.prog == "wget"
	regex.match(`\s--(post|body)-f`, c.line)
}

# A call of GitHub that merges or writes
writes_github(c) if regex.match(`/merges?(\?|\s|$)`, c.line)

writes_github(c) if {
	some found in regex.find_all_string_submatch_n(`\s(?:-[a-zA-Z]*X|--method)[ =]*(\S+)`, c.line, -1)
	upper(found[1]) != "GET"
}

writes_github(c) if {
	regex.match(`\s(-[fF]|--field|--raw-field|--input)`, c.line)
	not regex.match(`(?i)\s(-X|--method)[ =]*GET\b`, c.line)
}

deny contains s.refuse(id, network) if {
	s.agent
	some c in s.facts.commands
	c.prog == "gh"
	c.sub == "api"
	writes_github(c)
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
