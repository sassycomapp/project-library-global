# METADATA
# scope: package
# title: "No Tampering With the Checks"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-CHECK-TAMPERING
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_check_tampering

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-NO-CHECK-TAMPERING"

message := "The checks that judge the work are not changed by those who do the work, and a warning is corrected, not silenced. If a check is wrong, stop and report it."

settings := {
	"pytest.ini", "conftest.py", "ts-config.yaml", ".coveragerc", ".semgrepignore", ".gitleaks.toml",
	".gitleaksignore", ".secretsignore", ".snyk", ".pre-commit-config.yaml",
}

setting(name) if name in settings

setting(name) if regex.match(`^(jest|vitest)\.config\.`, name)

# PDLF Step 11: the copy from the templates into an app's tests folder
from_template(w) if {
	w.how == "cp"
	startswith(w.source, "/mnt/c/dev/project-library-global/test-suite/templates/")
	regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+/tests/[^/]+$`, w.path)
}

# PDLF Step 11: the line role: of ts-config.yaml
others(text) := [line | some line in split(text, "\n"); not regex.match(`^\s*role\s*:`, line)]

role_only if {
	input.tool_name in {"Edit", "MultiEdit"}
	endswith(s.facts.writes[0].path, "/ts-config.yaml")
	every e in s.facts.edits { others(e.old) == others(e.new) }
}

deny contains s.refuse(id, message) if {
	some w in s.facts.writes
	some place in {w.path, w.named}
	setting(s.base(place))
	not s.temporary(w.path)
	not from_template(w)
	not role_only
}

deny contains s.refuse(id, message) if {
	some name in {"check-screens.py", "reading-list.py", "map-links.py", "catalogue.py", "extract.py", "agency-watch.py"}
	s.touches(concat("", ["/mnt/c/mybizz/scripts/", name]))
}

deny contains s.refuse(id, message) if {
	some place in s.written
	regex.match(`\.(py|js|jsx|ts|tsx|mjs|css|html)$`, place)
	some e in s.facts.edits
	some word in {"# noqa", "# type: ignore", "# nosec", "# pylint: disable", "eslint-disable", "@ts-ignore", "@ts-expect-error"}
	s.times(e.new, word) > s.times(e.old, word)
}
