---
title: "outbound_network_access_is_allowlist_only"
doc-id: "mb-96fd1f52"
updated: "2026-12-29"
type: record
aliases: ["mb-96fd1f52"]
---
# Rule: Outbound Network Access Is Allowlist-Only

## Harness
opencode

## What to block
Any outbound network request — a `webfetch` tool call, or a `curl` or
`wget` command in Bash — to a host that is neither on the allowlist below
nor covered by a live network grant.

**The allowlist** (exact host names, no wildcards), held in
`cup-outbound_network_access_is_allowlist_only.rego`:
`github.com`, `api.github.com`, `codeload.github.com`,
`raw.githubusercontent.com`, `pypi.org`, `files.pythonhosted.org`,
`npmjs.com`, `registry.npmjs.org`, `registry.yarnpkg.com`,
`cupcake.eqtylab.io`, `anvil.works`.

**Network grant:** for any other host, including a hosted Anvil app on
`anvil.app`, the developer runs
`~/.config/cupcake/bin/net-grant --domain <hostname> --count N`
(valid 30 minutes).

**Exemption — loopback:** requests to the machine's own addresses
(`127.0.0.1`, `localhost`, `::1`) are never blocked by this rule. This rule
governs EXTERNAL destinations — traffic between this environment's own tools
on the same machine (e.g. the memory-governor API at `127.0.0.1:8321`) is
internal service communication, not outbound access.

## Decision
Block (deny) the outbound request, except to loopback, an allowlisted
host, or a host with a live network grant.

## Message shown to the agent on block
"Outbound network access requires authorisation. Allowed: baseline allowlist, loopback, or a developer-issued net-grant for this host. Ask the developer to run: ~/.config/cupcake/bin/net-grant --domain <hostname> --count N (valid 30 minutes), then retry the request."

## Reason
Outbound network access can create channels for unintended data
disclosure, prompt injection through external services, unauthorised
downloads, and other uncontrolled interactions. Explicit allowlisting
preserves control over where the environment may communicate — including
against an already-trusted domain being used as a covert channel, a real
documented case.
