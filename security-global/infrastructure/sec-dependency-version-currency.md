---
title: "sec-dependency-version-currency"
doc-id: "mb-eaac5791"
updated: "2026-12-28"
type: security-rule
tags: ["security"]
aliases: ["mb-eaac5791"]
---
# Dependency and Tool Version Currency

## Applicable Threat

GBrain runs version `0.59.18.0`. Every upgrade is a developer decision; a newer release is never adopted only because it exists. An outdated tool can carry known vulnerabilities that a later release has fixed, so each upgrade decision weighs that risk.

## Security Requirement

A known available upgrade for a security-relevant tool is tracked as a real, standing item until deliberately addressed or deliberately deferred with a stated reason — not silently repeated as a passing flag indefinitely.

## Approved Pattern

Recording the gap explicitly, as was done this session, as its own separate, real task — not folded into unrelated work and left unresolved by default.

## Prohibited Pattern

Noting a version gap in passing multiple times across a session without it ever becoming a real, tracked, actionable item.

## Implementation Guidance

A GBrain upgrade is the developer's decision. It is decided together with GBrain's writer and ownership model (`mybizz-config-docs/gbrain/gbrain-config.md`).

## Verification Requirements

Confirm every core tool in this environment (GBrain, Cupcake, GStack, Matt Pocock skills) has its current version checked against the latest available at reasonable intervals, with any gap tracked as a real item, not just mentioned.

## Authoritative Sources

- This session's own repeated, unresolved flag of the GBrain version gap

## Known Exceptions

None identified.

## Lessons Learned

Confirmed this session: flagging a gap multiple times without converting it into a tracked task means it stays open indefinitely by default.

## Links

- **Governs:** [[[default:security-global/compliance/sec-cyber-essentials-compliance]]](C:/dev/project-library-global/security-global/compliance/sec-cyber-essentials-compliance.md) (security update control).
- **Uses:** [[[default:security-global/infrastructure/sec-dependency-skill-supply-chain]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-skill-supply-chain.md) (checking dependencies).
- **Topics:** security.
