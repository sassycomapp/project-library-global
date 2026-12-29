---
title: "anvil.google.mail"
doc-id: "mb-251edef5"
updated: "2026-12-28"
type: manual-page
tags: ["messages", "outside services"]
aliases: ["mb-251edef5"]
---
## `anvil.google.mail` Module

#### Functions

[`send`](#send)

## Functions

#### `send([to=], [subject=None], [text=None], [html=None], [cc=], [bcc=], [from_address=None], [draft=False])`

Send an email via GMail. 'to', 'cc' and 'bcc' may be strings (email addresses) or lists of strings (multiple addresses). At least one of 'text' and 'html' need to be provided (both strings). Passing draft=True will create a draft message rather than sending it.

## Links

- **Governs:** [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (Amazon SES is the only email service).
- **Uses:** [[[default:anvil-docs/api/_index]]](C:/dev/project-library-global/anvil-docs/api/_index.md) (all modules); [[[default:anvil-docs/api/anvil.google.auth]]](C:/dev/project-library-global/anvil-docs/api/anvil.google.auth.md) (Google sign-in it needs).
- **Topics:** messages; outside services.
