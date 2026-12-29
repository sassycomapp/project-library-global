---
title: "shared-f-001-readme"
updated: "2026-12-28"
doc-id: "mb-2dd5a01a"
type: feature
tags: ["access and roles", "security", "documents"]
aliases: ["mb-2dd5a01a"]
---
# shared-f-001 — Readme

The feature's name, number and the products that use it are in [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md).

## Platform documents this feature relies on

- [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md): the role check on every server function, tables closed to client code, rate limits.
- [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md), sections 10 to 12: the role decorator pattern and the rate limits.
- [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md): Mgmt's tokens and the data protection levels.
- [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md): how long audit rows are kept.
- [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md): the rules every table follows.
- [[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md), [[[default:security-global/threat-models/sec-privilege-escalation]]](C:/dev/project-library-global/security-global/threat-models/sec-privilege-escalation.md), [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md): the threats this feature answers.
- [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md): the test groups that run this feature's tests.
- [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md): the heartbeat that carries `last_active`.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server role checks, closed tables, rate limits); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (role decorator and rate limits); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (Mgmt tokens and data protection levels); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (how long audit rows are kept); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules every table follows); [[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md) (sign-in and session threats); [[[default:security-global/threat-models/sec-privilege-escalation]]](C:/dev/project-library-global/security-global/threat-models/sec-privilege-escalation.md) (role change threats); [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) (access control threats); [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (the last_active heartbeat).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the feature's rules); [[[default:shared-features/shared-f-001/specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md) (how the feature works).
- **Topics:** access and roles; security; documents.
