---
title: "anvil.secrets"
doc-id: "mb-ee3edad8"
updated: "2026-12-28"
type: manual-page
tags: ["security"]
aliases: ["mb-ee3edad8"]
---
## `anvil.secrets` Module

#### Classes

[`SecretError`](#SecretError)

#### Functions

[`decrypt_with_key`](#decrypt_with_key) [`encrypt_with_key`](#encrypt_with_key) [`get_secret`](#get_secret)

## Classes

### `SecretError`

---

Create a new 'SecretError' object

#### Constructor

`SecretError()`

---

## Functions

#### `decrypt_with_key(key_name, value)`

Decrypt a string with a cryptographic key derived from the named secret

---

#### `encrypt_with_key(key_name, value)`

Encrypt a string with a cryptographic key derived from the named secret

---

#### `get_secret(secret_name)`

Retrieve the named secret

## Links

- **Governs:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (only the Vault service reads secrets).
- **Uses:** [[[default:anvil-docs/api/_index]]](C:/dev/project-library-global/anvil-docs/api/_index.md) (all modules); [[[default:anvil-docs/workflows/security/encrypting-secret-data]]](C:/dev/project-library-global/anvil-docs/workflows/security/encrypting-secret-data.md) (encrypting secrets).
- **Topics:** security.
