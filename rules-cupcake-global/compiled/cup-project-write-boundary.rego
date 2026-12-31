# METADATA
# scope: package
# title: "Writes stay inside the project"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-PROJECT-WRITE-BOUNDARY
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.project_write_boundary

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-PROJECT-WRITE-BOUNDARY"

outside := "This place is outside the project. Prepare the file under pdlf-outputs, in the step's outside folder, as spec-execution-discipline sets out, and give the developer the command that puts it in place."

one_project := "This correction puts the name of a project into a document that serves all five applications. Write what is right for all five, without the name. A fact of one project belongs in that project's own library."

system_document(path) if {
	endswith(path, ".md")
	some folder in {"/mnt/c/pdlf", "/mnt/c/mybizz/mybizz-os-docs", "/mnt/c/mybizz/mybizz-config-docs"}
	s.under(path, folder)
}

# ---- the places

open_folders := {
	concat("", ["/mnt/c/dev/", s.facts.project]), "/mnt/c/dev/project-library-global", "/home/dev-p/.gstack",
	"/tmp", "/mnt/c/temp",
}

inside(path) if {
	some folder in open_folders
	s.under(path, folder)
}

inside(path) if {
	s.actor in {"controller", "librarian"}
	system_document(path)
}

deny contains s.refuse(id, outside) if {
	s.facts.project != ""
	some w in s.facts.writes
	w.sure
	w.known
	not inside(w.path)
}

# ---- the name of one project in a document for all five

names := {
	"cs": `\b(mb-3-cs|mybizz-cs|projects-cs)\b`,
	"ecom": `\b(mb-4-ecom|mybizz-ecom|projects-ecom)\b`,
	"fda": `\b(mb-1-fda|mybizz-fda|projects-fda|front desk assistant)\b`,
	"mgmt": `\b(mb-5-mgmt|mybizz-mgmt|projects-mgmt)\b`,
	"subs": `\b(mb-2-subs|mybizz-subs|projects-subs)\b`,
}

named(text, project) := count(regex.find_all_string_submatch_n(names[project], lower(text), -1))

added contains project if {
	some project, _ in names
	old := concat("\n", [e.old | some e in s.facts.edits])
	new := concat("\n", [e.new | some e in s.facts.edits])
	named(new, project) > named(old, project)
}

deny contains s.refuse(id, one_project) if {
	s.facts.project != ""
	s.agent
	some w in s.facts.writes
	system_document(w.path)
	not s.base(w.path) in {"docmap.md", "sysmap.md"}
	count(added) > 0
	count(added) < count(names)
}
