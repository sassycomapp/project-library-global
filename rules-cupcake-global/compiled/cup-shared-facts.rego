# METADATA
# scope: package
# title: "Shared facts"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-SHARED-FACTS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.mybizz_shared

import rego.v1

# The facts that cupcake-gate.py adds to every call, and the questions the rules ask of them.
# Every path is in lower case, with links followed (path) and as it was written (named).

facts := input.mybizz

actor := facts.actor

# One of the four agents, or a subagent: everyone but the developer's own session
agent if actor != "developer"

subagent if actor == "subagent"

under(path, folder) if path == folder

under(path, folder) if startswith(path, concat("", [folder, "/"]))

base(path) := name if {
	parts := split(path, "/")
	name := parts[count(parts) - 1]
}

# Every place that would be written, by a file tool or a command
written contains place if {
	some w in facts.writes
	some place in {w.path, w.named}
}

removed contains place if {
	some w in facts.writes
	w.how == "delete"
	some place in {w.path, w.named}
}

opened contains place if {
	some r in facts.reads
	some place in {r.path, r.named}
}

# A write in the folder, or the removal of a folder that holds it
touches(folder) if {
	some place in written
	under(place, folder)
}

touches(folder) if {
	some place in removed
	under(folder, place)
}

temporary(path) if {
	some folder in {"/tmp", "/mnt/c/temp"}
	under(path, folder)
}

git(sub) := {c | some c in facts.commands; c.prog == "git"; c.sub == sub}

runs(name) if {
	some c in facts.commands
	c.prog == name
}

own_address(host) if host in {"127.0.0.1", "localhost", "::1", "0.0.0.0"}

times(text, part) := count(split(text, part)) - 1

refuse(id, message) := {"rule_id": id, "reason": message, "severity": "CRITICAL"}
