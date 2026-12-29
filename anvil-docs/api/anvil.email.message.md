---
title: "anvil.email.message"
doc-id: "mb-44411bff"
updated: "2026-12-28"
type: manual-page
tags: ["messages"]
aliases: ["mb-44411bff"]
---
## `anvil.email.Message` Module

#### Classes

[`Addressees`](#Addressees) [`DKIM`](#DKIM) [`Envelope`](#Envelope)

## Classes

### `Addressees`

-   [Attributes](#Addressees_attributes)

---

---

#### Addressees Attributes

**cc_addresses** - *list(anvil.email.Address instance)*

The addresses this message was copied to.

**from_address** - *anvil.email.Address instance*

The address this message was sent from.

**to_addresses** - *list(anvil.email.Address instance)*

The addresses this message was sent to.

---

### `DKIM`

-   [Attributes](#DKIM_attributes)

---

---

#### DKIM Attributes

**domains** - *list(string)*

A list of the DKIM domains that signed this message.

**valid_from_sender** - *boolean*

Was this message signed by the domain in its envelope “from” address?

---

### `Envelope`

-   [Attributes](#Envelope_attributes)

---

---

#### Envelope Attributes

**from_address** - *string*

The email address from which this message was sent, according to the SMTP envelope.

**recipient** - *string*

The email address that received this message.

Note that this email address may not appear in any of the headers (eg if the email has been BCCed or blind forwarded).

## Links

- **Governs:** [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (Amazon SES is the only email service).
- **Uses:** [[[default:anvil-docs/api/anvil.email]]](C:/dev/project-library-global/anvil-docs/api/anvil.email.md) (the email module); [[[default:anvil-docs/server/email/sending-and-receiving]]](C:/dev/project-library-global/anvil-docs/server/email/sending-and-receiving.md) (how Anvil email works).
- **Topics:** messages.
