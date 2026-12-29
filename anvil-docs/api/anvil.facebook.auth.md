---
title: "anvil.facebook.auth"
doc-id: "mb-2c538c5e"
updated: "2026-12-28"
type: manual-page
tags: ["access and roles", "outside services"]
aliases: ["mb-2c538c5e"]
---
## `anvil.facebook.auth` Module

#### Functions

[`get_user_access_token`](#get_user_access_token) [`get_user_email`](#get_user_email) [`get_user_id`](#get_user_id) [`login`](#login)

## Functions

#### `get_user_access_token()` [(more info)](/docs/integrations/facebook)

Get the Facebook access token of the currently-logged-in Facebook user.

To log in with Facebook, call facebook.auth.login() from form code.

---

#### `get_user_email()`

Get the email address of the currently-logged-in Facebook user.

To log in with Facebook, call facebook.auth.login() from form code.

---

#### `get_user_id()`

Get the Facebook user ID of the currently-logged-in Facebook user.

To log in with Facebook, call facebook.auth.login() from form code.

---

#### `login()`

Prompt the user to log in with their Facebook account

## Links

- **Governs:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the permitted sign-in methods).
- **Uses:** [[[default:anvil-docs/api/_index]]](C:/dev/project-library-global/anvil-docs/api/_index.md) (all modules); [[[default:anvil-docs/users/authentication-choices]]](C:/dev/project-library-global/anvil-docs/users/authentication-choices.md) (sign-in methods).
- **Topics:** access and roles; outside services.
