---
title: "adr-payment-security-boundary-vault"
doc-id: "mb-dbb54a8c"
updated: "2026-12-28"
type: decision
tags: ["payments", "security"]
aliases: ["mb-dbb54a8c"]
---
# Payment Security Boundary: Secret Keys Deferred to the Vault
Status: Accepted

---

## Context

The SettingsForm (Settings and Configuration) collects payment gateway
configuration. The question arose of where to store gateway secret keys (Stripe secret
key). Storing them in the `payment_config` Data
Table alongside public keys would expose secrets in a standard table with no encryption.

---

## Decision

**The SettingsForm does not persist secret keys to the `payment_config` table.**
Secret keys are kept only in the Vault. The Stripe restricted key is typed on Settings → Payment Gateway with a fresh second factor and saved straight to the Vault (`stripe-reference` 3.1).

For each gateway, the SettingsForm shows a note that its secret key is kept in the Vault.
This is a documented architectural boundary — not an oversight or incomplete work.

The Vault holds the client's keys, encrypted, and is opened only by an Owner with an
authenticator code every time ([[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md)).

### Enforcement pattern

The following guard must be present in any server function that saves payment config,
before any broader exception handler:

```python
_PAYMENT_SECRET_COLUMNS = frozenset({
    'stripe_secret_key'
})
assert not (_PAYMENT_SECRET_COLUMNS & set(data.keys())), (
    f"Secret key columns must not be saved here: "
    f"{_PAYMENT_SECRET_COLUMNS & set(data.keys())}"
)
```

`AssertionError` must always be re-raised before any broader handler — it must never
be swallowed:

```python
except AssertionError:
    raise  # Hard fail — architectural violation, must not be swallowed
except Exception as e:
    ...
```

### Secret masking rule

`get_payment_config()` must return `'***'` for any secret key that is set — never
plaintext. `email_config` holds no credential; the SMTP password is a platform credential ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1).
The client must not transmit secret fields in outbound dicts even when masked —
defence in depth. `_save_payments()` on the client must exclude secret key fields
from the outbound dict entirely.

## Links

- **Governs:** [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (how secrets are protected).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the Vault); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (where each secret is held); [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (saving the restricted key); [[[default:anvil-docs/workflows/security/encrypting-secret-data]]](C:/dev/project-library-global/anvil-docs/workflows/security/encrypting-secret-data.md) (encrypting secrets in Anvil).
- **Topics:** payments; security.
