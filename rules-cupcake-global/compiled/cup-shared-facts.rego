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

# Claude in a project workspace, the Librarian, the QC or a subagent: everyone but the developer's own session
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

# ---- the places of a project

app_repository(place) if regex.match(`^/mnt/c/dev/dev-[^/]+/([^/]+-app\d+|mb-5-mgmt|[^/]+-deploy)(/|$)`, place)

output(place) if regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+-project-library/pdlf-outputs(/|$)`, place)

step_folder(place, name) if {
	output(place)
	parts := split(place, "/")
	count(parts) > 8
	parts[8] == name
}

task_map(place) if {
	step_folder(place, "tasks")
	endswith(place, "map.yaml")
}

job_sheet(place) if {
	step_folder(place, "tasks")
	regex.match(`task-\d+\.yaml$`, place)
}

verdict(place) if {
	step_folder(place, "tasks")
	regex.match(`-verdict\.yaml$`, place)
}

# What would be written, without the making of an empty folder
filled contains place if {
	some w in facts.writes
	w.how != "mkdir"
	some place in {w.path, w.named}
}

# The removal of a folder that holds the applications or the outputs of a project
removes_a_project if {
	some place in removed
	regex.match(`^/mnt(/c(/dev(/dev-[^/]+(/[^/]+-project-library)?)?)?)?$`, place)
}

writes_an_app if {
	some place in written
	app_repository(place)
}

writes_an_app if removes_a_project

# A command of the ledger that writes
ledger_write if {
	runs("pdlf-sql.sh")
	some text in facts.sql
	regex.match(`(?i)(\b(insert\s+into|update\s+"?[a-z_]+|delete\s+from|merge\s+into|truncate|alter|create|drop|grant|revoke|copy|call)\b|\\i)`, text)
}

task_command(allowed) if {
	some c in facts.commands
	c.prog == "pdlf-task.py"
	not c.sub in allowed
}
