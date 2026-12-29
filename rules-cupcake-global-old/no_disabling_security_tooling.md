---
title: "no_disabling_security_tooling"
doc-id: "mb-850198c3"
updated: "2026-12-29"
type: record
aliases: ["mb-850198c3"]
---
# Rule: No Disabling Security Tooling

## Harness
opencode

## What to block
Any file-writing tool call (edit, write, or equivalent) targeting a
known security-tooling configuration file — dependency audit config
(e.g. `.snyk`, `audit-ci.json`), static-analysis config (e.g.
`.semgrepignore`, SAST tool config files), secret-scanning config (e.g.
`.gitleaks.toml`, `.secretsignore`), or a pre-commit hook configuration
file (e.g. `.pre-commit-config.yaml`).

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Security tooling configuration is protected and blocked. Do not weaken or reconfigure security scanning, dependency auditing, static analysis or pre-commit hooks. Address the underlying issue. If a change is needed, stop and tell the developer, who makes it outside this session."

## Reason
Security tooling provides an independent control over the agent's
output. Allowing the agent to weaken that control would permit it to
remove the evidence of a problem rather than correct the problem itself.
This rule covers the specific, known configuration files where that
control is defined — it cannot detect a change made elsewhere for the
purpose of weakening a finding indirectly.
