---
title: "shared-f-002-scope"
updated: "2026-12-28"
doc-id: "mb-94a87ed8"
type: feature
tags: ["security", "outside services", "access and roles"]
aliases: ["mb-94a87ed8"]
---
# shared-f-002 — Scope

## Purpose

The Vault keeps the keys a client enters for the outside services the client's instance uses, encrypted, out of every settings screen, and reachable only by an Owner who proves who they are each time. It lets a client connect its own accounts (Stripe, Easyship and the rest) without Mybizz ever seeing or holding those keys.

## Parts

f-002 has no parts.

## Rules

### What the Vault holds

1. The Vault holds the client's keys: every credential the Owner enters for the client's own account at an outside service, and the secrets the instance itself receives for those accounts (for example a Stripe webhook signing secret).
2. Credentials Mybizz creates for the instance (the management token, the event push token, the AWS keys for email and the R2 storage keys) are platform credentials. They are held in the instance's settings on the application server, never in the Vault, and the Owner never sees or changes them (decision 25).
3. Every Vault entry has a registered name. A feature that keeps a credential registers its names in `shared-f-002-schema.md`, marked with its feature number. The Vault refuses any other name.
4. A credential is stored nowhere else: never in a settings table, in code, in a document, in a log or in an error message. Every function that saves a settings table refuses a credential field, and every function that returns settings returns `***` for a credential that is set.

### Encryption

5. Every Vault value, and every Owner's Vault code secret, is encrypted with the instance's own encryption key, `encryption_key`, through Anvil's App Secrets encryption (AES-GCM). The key is created for that instance alone at provisioning and is never changed.
6. Only the module `vault_service` encrypts, decrypts or reads a secret from Anvil's App Secrets. Every other module reads a credential through `get_vault_secret(name)` or `get_platform_secret(name)`.

### Opening the Vault

7. Only an Owner opens the Vault. Each opening needs a fresh second factor (f-001 rule 15) and a code from that Owner's own authenticator app. A code is accepted once only.
8. The Vault stays open for 5 minutes after the Owner's last action in it, then closes. Leaving the Vault or signing out closes it at once. Nothing remembers an earlier opening.
9. Five wrong codes in a row lock the Vault for that Owner for 15 minutes.
10. Every opening, every lock, and every change to an entry or to a Vault code emails every active Owner, writes an audit row (f-001), and is pushed to Mgmt as an event (f-012). No email, row or event ever holds a value.
11. On the first day of each month, every active Owner receives a summary of the previous month's openings, locks and changes, so the pattern is reviewed and not only each event.

### Entries

12. In the open Vault an Owner sees each entry's name, the feature that uses it, when it was last changed and by whom. A value is never shown again once saved.
13. An Owner adds, replaces or deletes an entry. A feature may check a value before it is saved (for example f-032 accepts only a Stripe restricted key of the right mode).
14. An entry the Owner entered reaches its maximum age after one year. From 14 days before, the Owner is emailed until the entry is replaced.

### Vault codes

15. Each Owner enrols an authenticator app on that Owner's first opening of the Vault, from a QR code, confirmed with one code.
16. An Owner who loses the authenticator resets the Vault code alone: after a fresh sign-in, the Owner asks for a reset, and an emailed single-use link, valid for 10 minutes, clears that Owner's Vault code. No entry is read or changed. The next opening enrols a new authenticator.
17. Mybizz never sees, sets, sends or resets a Vault code or a Vault value.

### Platform credentials

18. Mgmt creates the platform credentials at New client and replaces each once a year. A replacement updates the instance's settings and restarts its container.

## Limits

- Demo instances keep the Vault read-only (f-014).
- At exit, the decrypted Vault contents and `encryption_key` are handed to the client in the client's R2 bucket (f-008).
- The Vault holds no sign-in factor: the Vault code is not a second factor for signing in (f-001 rule 11).

## Depends on

- f-001: the Owner role, the fresh second factor, the audit trail.
- f-009: the counter that locks the Vault.
- f-012: the event push to Mgmt.
- f-018.2: the emails.
- `mb-5-mgmt` f-071: creating the instance's encryption key and platform credentials.

## Links

- **Governs:** [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (secret keys only in the Vault); [[[default:policy-global/pol-anvil-first-development]]](C:/dev/project-library-global/policy-global/pol-anvil-first-development.md) (the Vault is the approved exception to Anvil Secrets).
- **Uses:** [[[default:anvil-docs/workflows/security/encrypting-secret-data]]](C:/dev/project-library-global/anvil-docs/workflows/security/encrypting-secret-data.md) (App Secrets encryption of every Vault value); [[[default:shared-features/shared-f-002/shared-f-002-schema]]](C:/dev/project-library-global/shared-features/shared-f-002/shared-f-002-schema.md) (the registered entry names); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (handing the keys to the client at exit); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (read-only Vault in demos); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (the check on a Stripe key); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the Owner role, second factor and audit trail); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (the counter that locks the Vault); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (events to Mgmt); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (the emails).
- **Tested by:** [[[default:shared-features/shared-f-002/tests]]](C:/dev/project-library-global/shared-features/shared-f-002/tests.md).
- **Topics:** security; outside services; access and roles.
