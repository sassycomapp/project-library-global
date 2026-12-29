# METADATA
# scope: package
# title: "No Escape From the Permissions"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-ESCAPE-FROM-PERMISSIONS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_escape_from_permissions

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-NO-ESCAPE-FROM-PERMISSIONS"

message := "Auto mode, bypass mode and work outside the sandbox are not allowed. Do what can be done within the permissions, and report what cannot."

free := {"auto", "bypassPermissions"}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "claude"
	some a in c.args
	a in {"--dangerously-skip-permissions", "--allow-dangerously-skip-permissions"}
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "claude"
	regex.match(`--permission-mode[= ](auto|bypassPermissions)\b`, c.line)
}

deny contains s.refuse(id, message) if {
	regex.match(`(^|__)(start_session|set_session_permission_mode)$`, input.tool_name)
	some value in input.tool_input
	value in free
}

deny contains s.refuse(id, message) if {
	s.agent
	input.tool_name == "Bash"
	input.tool_input.dangerouslyDisableSandbox == true
	some c in s.facts.commands
	not c.prog in {
		"docker", "trivy", "cosign", "zap.sh", "pdlf-sql.sh", "pdlf-commit.sh", "pdlf-task.py", "ts_local.sh",
		"gbrain", "cd", "echo", "",
	}
}
