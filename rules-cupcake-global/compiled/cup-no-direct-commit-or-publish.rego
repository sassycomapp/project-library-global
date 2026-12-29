# METADATA
# scope: package
# title: "No Direct Commit or Publish"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-DIRECT-COMMIT-OR-PUBLISH
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_direct_commit_or_publish

import rego.v1

import data.cupcake.global.policies.mybizz_shared as s

id := "MYBIZZ-NO-DIRECT-COMMIT-OR-PUBLISH"

message := "Commits, pushes, merges, tags, releases and deployments are the developer's. In a PDLF run, the project's own repositories are saved with pdlf-commit.sh and in no other way."

deny contains s.refuse(id, message) if {
	some sub in {"commit", "push", "merge", "pull"}
	count(s.git(sub)) > 0
}

deny contains s.refuse(id, message) if {
	some c in s.git("tag")
	some a in c.args
	not startswith(a, "-")
	count({x | some x in c.args; regex.match(`^(-l|--list|--contains|--no-contains|--points-at|--merged|--no-merged|--sort.*|-n\d*)$`, x)}) == 0
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "git"
	"--no-verify" in c.args
}

deny contains s.refuse(id, message) if s.runs("deploy.sh")

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "commit-all.sh"
	c.args != ["--status"]
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "gh"
	regex.match(`^gh (pr merge|release|workflow run|repo (create|delete|rename|edit))\b`, c.line)
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog in {"npm", "yarn", "pnpm", "bun"}
	c.sub == "publish"
}

deny contains s.refuse(id, message) if {
	some c in s.facts.commands
	c.prog == "docker"
	c.sub == "push"
}
