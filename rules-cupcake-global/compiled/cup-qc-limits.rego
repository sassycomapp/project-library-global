# METADATA
# scope: package
# title: "Limits of the QC"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-QC-LIMITS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.qc_limits

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-QC-LIMITS"

message := "The QC never changes the work it inspects. Write the finding, with its place, its rule and the correction, and return it to the Orchestrator."

# Its own files in the tasks folder, and the temporary folder
allowed(place) if s.temporary(place)

allowed(place) if {
	s.step_folder(place, "tasks")
	not s.task_map(place)
	not s.job_sheet(place)
}

# The tables that a command of the ledger writes to
tables contains table if {
	some text in s.facts.sql
	some found in regex.find_all_string_submatch_n(`(?i)\b(?:insert\s+into|delete\s+from|merge\s+into|update)\s+(?:only\s+)?"?(?:public"?\s*\.\s*)?"?([a-z_]+)`, text, -1)
	table := lower(found[1])
}

deny contains s.refuse(id, message) if {
	s.actor == "qc"
	s.writes_an_app
}

deny contains s.refuse(id, message) if {
	s.actor == "qc"
	some w in s.facts.writes
	w.sure
	w.known
	w.how != "mkdir"
	not allowed(w.path)
}

deny contains s.refuse(id, message) if {
	s.actor == "qc"
	s.runs("pdlf-sql.sh")
	some table in tables
	not table in {"triage_findings", "set"}
}

deny contains s.refuse(id, message) if {
	s.actor == "qc"
	s.runs("pdlf-sql.sh")
	some text in s.facts.sql
	regex.match(`(?i)(\b(truncate|alter|create|drop|grant|revoke|copy|call)\b|\\i)`, text)
}

deny contains s.refuse(id, message) if {
	s.actor == "qc"
	s.runs("pdlf-commit.sh")
}

deny contains s.refuse(id, message) if {
	s.actor == "qc"
	s.task_command({"check", "pass", "close", "show", "progress", ""})
}
