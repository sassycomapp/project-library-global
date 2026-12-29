---
title: "segment.client"
doc-id: "mb-13ea02b4"
updated: "2026-12-28"
type: manual-page
tags: ["outside services", "reports"]
aliases: ["mb-13ea02b4"]
---
## `segment.client` Module

#### Functions

[`alias`](#alias) [`group`](#group) [`identify`](#identify) [`page`](#page) [`track`](#track)

## Functions

#### `alias(new_user_id, [previous_id], [options])`

Combines two previously unassociated user identities. (previous_id defaults to the current user)

#### `group(group_id, [traits], [options])`

Identify this user as a member of a group

#### `identify(user_id, [traits], [options])`

Identify a user to associate subsequent actions to a recognisable user ID and traits

#### `page([category], [name], [options])`

Register a virtual page change

#### `track(event, [properties], [options])`

Track an action performed by the current user

## Links

- **Governs:** [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (tracking and personal data).
- **Uses:** [[[default:anvil-docs/api/_index]]](C:/dev/project-library-global/anvil-docs/api/_index.md) (all modules).
- **Topics:** outside services; reports.
