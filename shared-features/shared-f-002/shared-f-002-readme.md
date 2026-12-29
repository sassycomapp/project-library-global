---
title: "shared-f-002-readme"
updated: "2026-12-28"
doc-id: "mb-4a6d1e2a"
type: feature
tags: ["security", "outside services", "documents"]
aliases: ["mb-4a6d1e2a"]
---
# shared-f-002 — Readme

The feature's name, number and the products that use it are in [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md). Decision 25 of [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) settles which credentials the Vault holds.

## Platform documents this feature relies on

- [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md): secret keys only in the Vault, and the guard on settings saves.
- [[[default:policy-global/pol-anvil-first-development]]](C:/dev/project-library-global/policy-global/pol-anvil-first-development.md): the Vault as the approved exception to Anvil Secrets.
- [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 3: the settings file that holds the encryption key and the platform credentials.
- [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md): the exit handover of the decrypted Vault.

## Threat models

- [[[default:security-global/secrets/sec-master-encryption-key-protection]]](C:/dev/project-library-global/security-global/secrets/sec-master-encryption-key-protection.md)
- [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md)
- [[[default:security-global/secrets/sec-secret-rotation-policy]]](C:/dev/project-library-global/security-global/secrets/sec-secret-rotation-policy.md)
- [[[default:security-global/secrets/sec-secret-access-audit]]](C:/dev/project-library-global/security-global/secrets/sec-secret-access-audit.md)
- [[[default:security-global/secrets/sec-ai-agent-secret-visibility]]](C:/dev/project-library-global/security-global/secrets/sec-ai-agent-secret-visibility.md)

## Links

- **Governs:** [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (secret keys only in the Vault); [[[default:policy-global/pol-anvil-first-development]]](C:/dev/project-library-global/policy-global/pol-anvil-first-development.md) (the Vault is the approved exception to Anvil Secrets); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (settings file holding the encryption key); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (exit handover of the Vault); [[[default:security-global/secrets/sec-master-encryption-key-protection]]](C:/dev/project-library-global/security-global/secrets/sec-master-encryption-key-protection.md) (the encryption key); [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) (an exposed secret); [[[default:security-global/secrets/sec-secret-rotation-policy]]](C:/dev/project-library-global/security-global/secrets/sec-secret-rotation-policy.md) (replacing secrets); [[[default:security-global/secrets/sec-secret-access-audit]]](C:/dev/project-library-global/security-global/secrets/sec-secret-access-audit.md) (auditing secret access); [[[default:security-global/secrets/sec-ai-agent-secret-visibility]]](C:/dev/project-library-global/security-global/secrets/sec-ai-agent-secret-visibility.md) (secrets hidden from AI agents).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the feature's rules); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (how the feature works).
- **Topics:** security; outside services; documents.
