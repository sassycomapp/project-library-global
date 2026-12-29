# METADATA
# scope: package
# title: "No Tampering With Tests"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-TEST-TAMPERING
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_test_tampering

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-NO-TEST-TAMPERING"

message := "A test is never skipped, weakened or deleted to make a failure go away. Correct the fault. If the test itself is wrong, stop and report it with the document that proves it."

test_file(path) if {
	regex.match(`(^|/)(test_[^/]*\.py|[^/]*_test\.py|[^/]*\.test\.(js|ts)|[^/]*\.spec\.ts)$`, path)
	not s.temporary(path)
}

test_file(path) if {
	regex.match(`/tests/.*\.py$`, path)
	s.base(path) != "conftest.py"
	not s.temporary(path)
}

deny contains s.refuse(id, message) if {
	some place in s.written
	test_file(place)
	some e in s.facts.edits
	some word in {
		"@pytest.mark.skip", "@pytest.mark.xfail", "pytest.skip(", "@unittest.skip", "it.skip", "test.skip",
		"describe.skip", "xit(", "xdescribe(",
	}
	s.times(e.new, word) > s.times(e.old, word)
}

checks(text) := (s.times(text, "assert ") + s.times(text, "assert(")) + s.times(text, "expect(")

deny contains s.refuse(id, message) if {
	input.tool_name in {"Edit", "MultiEdit"}
	some place in s.written
	test_file(place)
	some e in s.facts.edits
	checks(e.old) > checks(e.new)
}

deny contains s.refuse(id, message) if {
	input.tool_name == "Bash"
	some w in s.facts.writes
	w.how in {"delete", "empty"}
	test_file(w.path)
}
