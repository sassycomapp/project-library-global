# METADATA
# scope: package
# title: "Protect the Instruction Files"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-PROTECT-INSTRUCTION-FILES
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.protect_instruction_files

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-PROTECT-INSTRUCTION-FILES"

message := "Instruction files are never written by an agent. Draft the change under another name and give the developer one command that copies it into place."

deny contains s.refuse(id, message) if {
	some place in s.written
	s.base(place) in {"claude.md", "claude.local.md", "agents.md"}
}

deny contains s.refuse(id, message) if {
	s.agent
	some place in s.written
	s.base(place) == "skill.md"
}

deny contains s.refuse(id, message) if {
	s.agent
	some place in s.written
	regex.match(`^/mnt/c/mybizz/mb-[^/]+/mb-[^/]+\.md$`, place)
}
