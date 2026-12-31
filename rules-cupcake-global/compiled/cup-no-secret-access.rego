# METADATA
# scope: package
# title: "No access to secrets"
# authors: ["Mybizz"]
# custom:
#   severity: CRITICAL
#   id: MYBIZZ-NO-SECRET-ACCESS
#   routing:
#     required_events: ["PreToolUse"]
package cupcake.global.policies.no_secret_access

import data.cupcake.global.policies.mybizz_shared as s
import rego.v1

id := "MYBIZZ-NO-SECRET-ACCESS"

shown := "This file or command would show a secret. No agent reads one. If the work needs it, stop and tell the developer, who handles it outside the session."

swept := "This search or wildcard would also open a file with a secret. Name the kind of file, for example --include=*.md, or a folder without the secret, and send it again."

secret(path) if {
	name := s.base(path)
	regex.match(`^\.env(\..+)?$`, name)
	not name in {".env.example", ".env.sample", ".env.template"}
}

secret(path) if {
	some folder in {
		"/home/dev-p/.secrets", "/home/dev-p/.mybizz-test-secrets", "/home/dev-p/.pgpass",
		"/mnt/c/users/dev-p/appdata/roaming/postgresql", "/home/dev-p/.gbrain/config.json",
		"/home/dev-p/.claude/.credentials.json",
	}
	s.under(path, folder)
}

secret(path) if regex.match(`^/proc/[^/]+(/task/[^/]+)?/environ$`, path)

secret(path) if regex.match(`^(id_rsa|id_ed25519|\.git-credentials|\.netrc|.+\.pem|.+\.key)$`, s.base(path))

submission if {
	s.actor in {"developer", "librarian"}
	some c in s.facts.commands
	c.prog == "curl"
	contains(c.line, "http://127.0.0.1:8321")
	every h in s.facts.hosts { h == "127.0.0.1" }
}

loader(path) if {
	path == "/home/dev-p/memory-governor/.env"
	submission
	some c in s.facts.commands
	c.prog in {"source", "."}
}

deny contains s.refuse(id, shown) if {
	some place in s.opened
	secret(place)
	not loader(place)
}

deny contains s.refuse(id, shown) if {
	some name in {"env", "printenv"}
	s.runs(name)
}

deny contains s.refuse(id, shown) if {
	some c in s.facts.commands
	c.line in {"set", "export", "export -p", "declare -x", "declare -p"}
}

deny contains s.refuse(id, shown) if {
	some c in s.facts.commands
	"ANTHROPIC_API_KEY" in c.env
}

# What a search through a folder or a wildcard would open, and neither the sandbox nor the settings already close
deny contains s.refuse(id, swept) if {
	some place in s.facts.found
	secret(place)
}
