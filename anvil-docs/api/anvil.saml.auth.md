---
title: "anvil.saml.auth"
doc-id: "mb-8b696116"
updated: "2026-12-28"
type: manual-page
tags: ["access and roles", "outside services"]
aliases: ["mb-8b696116"]
---
## `anvil.saml.auth` Module

#### Functions

[`get_user_attributes`](#get_user_attributes) [`get_user_email`](#get_user_email) [`login`](#login)

## Functions

#### `get_user_attributes()`

Get the user attributes of the currently-logged-in SAML user.

The exact attributes available will depend on your SAML Identity Provider.

---

#### `get_user_email()`

Get the email address of the currently-logged-in SAML user.

To log in with SAML, call anvil.saml.auth.login() from form code.

---

#### `login()`

Prompt the user to log in via SAML

## Links

- **Governs:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the permitted sign-in methods).
- **Uses:** [[[default:anvil-docs/api/_index]]](C:/dev/project-library-global/anvil-docs/api/_index.md) (all modules); [[[default:anvil-docs/users/authentication-choices]]](C:/dev/project-library-global/anvil-docs/users/authentication-choices.md) (sign-in methods).
- **Topics:** access and roles; outside services.
