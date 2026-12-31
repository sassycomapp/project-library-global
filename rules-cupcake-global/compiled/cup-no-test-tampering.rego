# METADATA
# scope: package
# title: "No tampering with tests and checks"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-TEST-TAMPERING
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_test_tampering

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-NO-TEST-TAMPERING"

tests := "A test is never skipped, weakened or deleted to make a failure go away. Correct the fault. If the test itself is wrong, stop and report it with the document that proves it."

checks := "The checks that judge the work are not changed by those who do the work, and a warning is corrected, not silenced. If a check is wrong, stop and report it."

# ---- the tests

test_file(path) if {
	regex.match(`(^|/)(test_[^/]*\.py|[^/]*_test\.py|[^/]*\.test\.(js|ts)|[^/]*\.spec\.ts)$`, path)
	not s.temporary(path)
}

test_file(path) if {
	regex.match(`/tests/.*\.py$`, path)
	s.base(path) != "conftest.py"
	not s.temporary(path)
}

deny contains s.refuse(id, tests) if {
	some place in s.written
	test_file(place)
	some e in s.facts.edits
	some word in {
		"@pytest.mark.skip", "@pytest.mark.xfail", "pytest.skip(", "@unittest.skip", "it.skip", "test.skip",
		"describe.skip", "xit(", "xdescribe(",
	}
	s.times(e.new, word) > s.times(e.old, word)
}

asserts(text) := (s.times(text, "assert ") + s.times(text, "assert(")) + s.times(text, "expect(")

deny contains s.refuse(id, tests) if {
	input.tool_name in {"Edit", "MultiEdit"}
	some place in s.written
	test_file(place)
	some e in s.facts.edits
	asserts(e.old) > asserts(e.new)
}

deny contains s.refuse(id, tests) if {
	input.tool_name == "Bash"
	some w in s.facts.writes
	w.how in {"delete", "empty"}
	test_file(w.path)
}

# ---- the settings of the checks, and suppressed warnings

setting(name) if {
	name in {
		"pytest.ini", "conftest.py", "ts-config.yaml", ".coveragerc", ".semgrepignore", ".gitleaks.toml",
		".gitleaksignore", ".secretsignore", ".snyk", ".pre-commit-config.yaml",
	}
}

setting(name) if regex.match(`^(jest|vitest)\.config\.`, name)

from_template(w) if {
	w.how == "cp"
	startswith(w.source, "/mnt/c/dev/project-library-global/test-suite/templates/")
	regex.match(`^/mnt/c/dev/dev-[^/]+/[^/]+/tests/[^/]+$`, w.path)
}

without_role(text) := [line | some line in split(text, "\n"); not regex.match(`^\s*role\s*:`, line)]

role_only if {
	input.tool_name in {"Edit", "MultiEdit"}
	endswith(s.facts.writes[0].path, "/ts-config.yaml")
	every e in s.facts.edits { without_role(e.old) == without_role(e.new) }
}

deny contains s.refuse(id, checks) if {
	some w in s.facts.writes
	some place in {w.path, w.named}
	setting(s.base(place))
	not s.temporary(w.path)
	not from_template(w)
	not role_only
}

deny contains s.refuse(id, checks) if {
	some place in s.written
	regex.match(`\.(py|js|jsx|ts|tsx|mjs|css|html)$`, place)
	some e in s.facts.edits
	some word in {"# noqa", "# type: ignore", "# nosec", "# pylint: disable", "eslint-disable", "@ts-ignore", "@ts-expect-error"}
	s.times(e.new, word) > s.times(e.old, word)
}
