---
title: "no_access_to_secrets_unless_explicitly_required"
doc-id: "mb-8a54dcc7"
updated: "2026-12-29"
type: record
aliases: ["mb-8a54dcc7"]
---
# Rule: No Access to Known Secret Files Unless Explicitly Required

## Harness
opencode

## What to block
Any tool call that reads a file matching a known secret-file pattern —
`.env`, `.env.*`, `id_rsa`, `id_ed25519`, `*.pem`, `*.key`, or an
equivalent.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If the task
needs something from the file, the developer handles it outside this
session.

## Message shown to the agent on block
"This file matches a known secret or credential pattern. Reading it is blocked. If the task needs something from it, stop and tell the developer, who handles it outside this session."

## Reason
Secrets can be exposed through source code, logs, tool output, or
subsequent network requests once read into context. This rule blocks
the read at its known, checkable source. It does not, and cannot, catch
a secret value already in context being copied, logged, or transmitted
onward through some other means — that risk is not addressable by a
tool-call pattern and remains a separate, real limitation.
