# METADATA
# scope: package
# title: "No Destruction of History"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-HISTORY-DESTRUCTION
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_history_destruction

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-NO-HISTORY-DESTRUCTION"

message := "History and unsaved work are never destroyed by an agent. Stop and tell the developer what is wrong and what you wanted to undo."

deny contains s.refuse(id, message) if {
	some sub in {"rebase", "filter-branch", "filter-repo", "clean"}
	count(s.git(sub)) > 0
}

deny contains s.refuse(id, message) if {
	some c in s.git("reflog")
	c.args[0] in {"expire", "delete"}
}

deny contains s.refuse(id, message) if {
	some c in s.git("commit")
	"--amend" in c.args
}

deny contains s.refuse(id, message) if {
	some c in s.git("push")
	some a in c.args
	regex.match(`^(--force.*|-[a-z]*f[a-z]*|--delete|-d|--mirror|:.+|\+.+)$`, a)
}

deny contains s.refuse(id, message) if {
	some c in s.git("reset")
	"--hard" in c.args
}

deny contains s.refuse(id, message) if {
	some c in s.git("branch") | s.git("tag")
	some a in c.args
	a in {"-d", "-D", "--delete"}
}

deny contains s.refuse(id, message) if {
	some place in s.removed
	s.base(place) == ".git"
	not s.temporary(place)
}
