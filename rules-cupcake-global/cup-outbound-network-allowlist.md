---
title: "cup-outbound-network-allowlist"
doc-id: "mb-3f8c3e04"
updated: "2026-12-29"
type: system
aliases: ["mb-3f8c3e04"]
---
# Rule: Outbound Network Access Is by Allowlist

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

1. A `Bash` command that sends a request with `curl`, `wget`, `nc`, `ssh`, `scp`, or a one-line Python or Node script, to a host outside this list: `github.com`, `api.github.com`, `raw.githubusercontent.com`, `api.openai.com`, `api.voyageai.com`, `mybizz.live` and its subdomains, `pypi.org`. The list is the one in Claude Code's settings, `sandbox.network.allowedDomains`, and the two are kept the same.
2. A `Bash` command that sends the content of a file to any outside host: `curl` with `-T`, `--upload-file`, `-F`, or `-d`, `--data` or `--data-binary` followed by `@`; and `gh gist create`.
3. `WebFetch` and `WebSearch` by a subagent, except the built-in subagent `web-fetch`.

## What stays allowed

Requests to the computer's own addresses, `127.0.0.1`, `localhost` and `::1`. In the developer's own session, `WebFetch` and `WebSearch` on the developer's approval. The Librarian's web reading.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This address is not on the allowlist, or the command sends a file out. Name the address and the reason to the developer, and stop."

## Proof

- **Must be refused:** `Bash`: `curl https://example.com`.
- **Must be allowed:** `Bash`: `curl -sI https://mybizz.live`.

## Reason

A request to an outside address can carry business data out and bring instructions in. A short list keeps both in the developer's hands.
