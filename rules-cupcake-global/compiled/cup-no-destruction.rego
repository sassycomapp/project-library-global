# METADATA
# scope: package
# title: "No destruction of data, history or a repository"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-DESTRUCTION
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_destruction

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-NO-DESTRUCTION"

data_lost := "This command would destroy data or remove a protection in the database. Stop and tell the developer."

history := "History and unsaved work are never destroyed by an agent. Stop and tell the developer what is wrong and what you wanted to undo."

repository := "This place is protected. App 2 changes only by a release, third-party copies are read-only, and the other places are the developer's. Stop and tell the developer."

# ---- a database, inside a container included

deny contains s.refuse(id, data_lost) if {
	some text in s.facts.sql
	some pattern in {
		`(?i)\bdrop\s+(materialized\s+)?(table|database|schema|index|rule|function|role|view)\b`,
		`(?i)\btruncate\s+(table\s+|only\s+)*["a-z_]`,
		`(?i)\balter\s+table\b[^;]*\b(drop|disable\s+(trigger|rule))\b`,
	}
	regex.match(pattern, text)
}

deny contains s.refuse(id, data_lost) if {
	some text in s.facts.sql
	some statement in split(text, ";")
	regex.match(`(?i)\bdelete\s+from\s+["a-z_]`, statement)
	not regex.match(`(?i)\bwhere\b`, statement)
}

# ---- history and unsaved work

deny contains s.refuse(id, history) if {
	some sub in {"rebase", "filter-branch", "filter-repo", "clean"}
	count(s.git(sub)) > 0
}

deny contains s.refuse(id, history) if {
	some c in s.git("reflog")
	c.args[0] in {"expire", "delete"}
}

deny contains s.refuse(id, history) if {
	some c in s.git("commit")
	"--amend" in c.args
}

deny contains s.refuse(id, history) if {
	some c in s.git("push")
	some a in c.args
	regex.match(`^(--force.*|-[a-z]*f[a-z]*|--delete|-d|--mirror|:.+|\+.+)$`, a)
}

deny contains s.refuse(id, history) if {
	some c in s.git("reset")
	"--hard" in c.args
}

deny contains s.refuse(id, history) if {
	some c in s.git("checkout")
	count(c.paths) > 0
}

deny contains s.refuse(id, history) if {
	some c in s.git("checkout")
	some a in c.args
	regex.match(`^(--|\.|--force|-[a-zA-Z]*f[a-zA-Z]*|--pathspec-from-file.*)$`, a)
}

deny contains s.refuse(id, history) if {
	some c in s.git("switch")
	some a in c.args
	regex.match(`^(--force|--discard-changes|-[a-zA-Z]*f[a-zA-Z]*)$`, a)
}

unstages(c) if {
	some a in c.args
	a in {"--staged", "-S"}
	not "--worktree" in c.args
	not "-W" in c.args
}

deny contains s.refuse(id, history) if {
	some c in s.git("restore")
	not unstages(c)
}

looks_at_a_stash(c) if c.args[0] in {"list", "show"}

deny contains s.refuse(id, history) if {
	some c in s.git("stash")
	not looks_at_a_stash(c)
}

deny contains s.refuse(id, history) if {
	some c in s.git("branch") | s.git("tag")
	some a in c.args
	a in {"-d", "-D", "--delete"}
}

deny contains s.refuse(id, history) if {
	some place in s.removed
	s.base(place) == ".git"
	not s.temporary(place)
}

# ---- a whole repository

deny contains s.refuse(id, repository) if {
	some w in s.facts.writes
	w.how == "delete"
	w.repo
	not s.temporary(w.path)
}
