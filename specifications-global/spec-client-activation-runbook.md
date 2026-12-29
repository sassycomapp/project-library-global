---
title: "spec-client-activation-runbook"
doc-id: "mb-b575e9fd"
updated: "2026-12-28"
type: specification
tags: ["hosting", "business"]
aliases: ["mb-b575e9fd"]
---
# Client Instance Activation Runbook

**Applies to:** Every new client onboarding. No exceptions. mb-5-mgmt's **New client** action runs the automatic work of Phases 1 to 3 and Step 10 as one job, in the order of [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md) section 1.2; the steps below group that work by subject. Complete the other steps in order.

---

## Platform Set-Up (Once per Project)

Done once, before the project's first client, as [[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 7 sets out:

- [ ] Mybizz's Ubicloud managed PostgreSQL service runs in Germany, `standard-2` with one standby, at its stage of [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md)
- [ ] The service's firewall admits only Mybizz's Hetzner application servers; a connection from anywhere else is refused
- [ ] The service's maintenance window is Sunday 06:00 UK time
- [ ] The provisioning database role exists and can create a database and a database user with its three limits, and nothing else
- [ ] The business's Hetzner project exists, with its firewall, and its first `CPX42` application server runs Docker, Caddy and the provisioning runner, joined to Mgmt
- [ ] The business's release image is in GitHub's container registry
- [ ] The test client instance runs the current release image and passes its smoke test, its domain is proxied through Cloudflare (Step 10) and its R2 bucket's backup lock rules are set (Step 4), exactly as every client is set up
- [ ] The Hetzner API key of the project's own Hetzner project and the Ubicloud API key are in Mgmt's Vault ([[[default:security-global/cloud/sec-client-provisioning-security|Client Provisioning Security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md))
- [ ] The six conditions of section 10 of Client Instance Hosting are met

---

## Prerequisites

Before beginning activation. A `test` or `own` client (`mb-5-mgmt` f-070) is made by the Mgmt Owner with `create_test_client`: it does not register or pay, so the first line does not apply to it, and its Cloudflare account and domain may be ones Mybizz keeps for such clients (`mb-5-mgmt` f-071 rule 17).

- [ ] The client has registered, accepted the subscription terms (before tax, or the fixed price in the client's currency: Mybizz-CS, Mybizz-Subs or Mybizz-Ecom £119 a month or £1,190 a year; Mybizz Front Desk Assistant £45 a month, with no annual plan; the Enterprise hosting plan £299 a month or £2,990 a year) and paid the first month, or the first year where the plan has one, in Paddle's checkout ([[[default:adr-global/adr-tiers-model|Tiers Model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md); [[[default:shared-features/shared-f-013/specification|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) section 3)
- [ ] mb-5-mgmt has created the client record and the client reference number
- [ ] The client's primary contact email is recorded in mb-5-mgmt
- [ ] The client owns its domain (not Mybizz-FDA)
- [ ] The client has opened a free Cloudflare account in its own name, on its own email address, added a payment method, switched R2 on, added its domain to Cloudflare DNS (not Mybizz-FDA), and invited Mybizz's Cloudflare user as a member with the roles R2 Admin and DNS
- [ ] The business's servers have a free place for one more client (Mgmt's capacity view)

The test client is created by Mgmt's `create_test_client`, without a payment: the registration, subscription terms and payment above and the Paddle IDs of Step 17 do not apply to it. Its domain and Cloudflare account are Mybizz's own, and everything else is as for every client.

---

## Phase 1 — Provision the Client Instance

### Step 1 — Create the Instance

mb-5-mgmt's **New client** action:

1. Creates the client's database and database user in Mybizz's Ubicloud service, through the provisioning runner, with a connection limit of 3, a statement timeout of 60 seconds and an idle-in-transaction timeout of 120 seconds ([[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md))
2. Generates the client's `encryption_key` (a new 128-bit AES key, base64; never reused from any other instance) and the two container keys (`secret.key`, `anvil-live-object-key.txt`)
3. Creates the client's container on a server with a free place, named in the client identifier format `[client-name]-{vertical}` (e.g. `acme-cs`), from the current release image, with every App Server setting of Client Instance Hosting section 3
4. Starts the container

Verify:

- [ ] The container runs the current release image, by its digest
- [ ] The client's database user carries its three limits
- [ ] The container's `database` setting uses full certificate verification and `prepareThreshold=0`
- [ ] Every table of the released schema exists in the client's database, empty
- [ ] The instance opens its first form from master_template

> ⚠️ `encryption_key` is the only App Secret. See [[[default:adr-global/adr-payment-security-boundary-vault|`payment-security-boundary-vault`]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) ADR and [[[default:shared-features/shared-f-002/specification|The Vault System]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md).

### Step 2 — Set the Email Service

- [ ] The container's SMTP settings hold `email-smtp.eu-west-1.amazonaws.com`, port `587` (STARTTLS), and the client's SES SMTP credentials, which mb-5-mgmt sets in Step 5

### Step 3 — Confirm the Instance's Settings

- [ ] Every App Server setting of Client Instance Hosting section 3 is present in the client's settings file on the server, readable only by the system administrator account
- [ ] No value is shared with any other client instance

---

## Phase 2 — Client Services (mb-5-mgmt)

### Step 4 — Client Storage

mb-5-mgmt:

1. Accepts the client's Cloudflare invitation
2. Creates the client's R2 bucket
3. Creates a token limited to that bucket and writes it into the client's settings file (`r2_access_key_id`, `r2_secret_access_key`, [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1)
4. Sets the bucket's lock rules: `backups/daily/` locked for 7 days and `backups/weekly/` for 28 days, so no key, Mybizz's included, can delete or overwrite a backup copy during its retention period

- [ ] A test object written under `backups/` cannot be deleted

See [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover|Client R2 Storage and Exit]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md).

### Step 5 — Client Email

mb-5-mgmt creates in Mybizz's AWS account, for this client only:

1. The client's SES tenant, with its own suppression list, and domain identity
2. The receipt rule that stores the client's received email in the client's S3 prefix
3. The SNS topics that call the instance's `/_/api/email/inbound` and `/_/api/email/events`, and their dead-letter queue
4. AWS keys scoped to this client, written into the client's settings file (`aws_access_key_id`, `aws_secret_access_key`); the SES SMTP credentials are set as the container's SMTP settings

See [[[default:adr-global/adr-amazon-ses-email-and-crm|Amazon SES for Email; CRM Built In]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md).

### Step 6 — Generate Management Token

1. New client generates a unique Bearer token and an event push token for this client instance (cryptographically secure)
2. Store the token in Mgmt's Vault (`mb-5-mgmt-f-002-a`)
3. Store the token in the client's settings file (`mgmt_bearer_token`, [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1)
4. Store the event push token in the client's settings file (`event_push_token`); Mgmt keeps its SHA-256 hash

### Step 7 — Register in Client Registry

New client (`mb-5-mgmt` f-071) completes the client's registry record ([[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-070/mb-5-mgmt-f-070-schema]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-070/mb-5-mgmt-f-070-schema.md)): the instance address, the SHA-256 hash of the event push token, the container size, the activation date and the state `active`, at the job's `finish` step, after the Owner account (Step 9). Before that, New client writes `mgmt_endpoint`, `r2_bucket` and `ses` with `set_platform_config`, creates the wizard steps (`create_wizard_steps`) and sends the platform settings.

### Step 8 — Verify Management Endpoints

Call the client instance's health endpoint to confirm it responds correctly:

```
POST [base_url]/_/api/management/health
Authorization: Bearer [the management bearer token, from Mgmt's Vault]
```

Expected: HTTP 200 with health payload.

- [ ] Health endpoint verified

---

## Phase 3 — Create Owner Account

### Step 9 — Create Owner User

New client calls `create_owner_account` (f-001) in the client instance, which emails the set-password link:

1. Create the Owner user account with the client's confirmed email address
2. Assign the `Owner` role
3. Confirm only one Owner account exists in the instance
4. The Owner sets their own password from the emailed link; no password is ever sent by email
5. At first sign-in the Owner enrols a FIDO2 second factor: a security key or the device's passkey

> The Owner role is the only role with access to the Vault. On the first open of the Vault, the Owner enrols an authenticator app. See [[[default:shared-features/shared-f-002/specification|The Vault System]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md).

---

## Phase 4 — Owner Setup

The Owner completes the onboarding wizard in the instance, helped by its help videos. A client that bought assisted setup (one month's subscription) does the wizard with Mybizz on a call.

### Step 10 — Domain (not Mybizz-FDA, which New client gives `{instance_name}.fda.mybizz.live`)

- [ ] At New client, mb-5-mgmt wrote the website record and the sending email records through the Cloudflare API, approved the client's domain on the server's runner, so Caddy obtains its certificate, and set the App Server's `origin` to it
- [ ] The wizard's domain step has mb-5-mgmt write the email records of the client's email mode through the Cloudflare API ([[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) section 1.5): the three DKIM CNAME records, MAIL FROM `mail.{domain}` with MX `feedback-smtp.eu-west-1.amazonses.com`, SPF `v=spf1 include:amazonses.com ~all` on `mail.{domain}` only, never on the root domain, and DMARC `v=DMARC1; p=quarantine; adkim=r; aspf=r` only where the domain has no DMARC record, and for domain mailboxes MX `inbound-smtp.eu-west-1.amazonaws.com`
- [ ] The website record is proxied through Cloudflare, with Cloudflare's free web application firewall managed rules, DDoS protection and bot blocking switched on in the client's Cloudflare account; the email records stay unproxied
- [ ] SES shows the domain identity as verified

### Step 11 — Payment Gateway (not Mybizz-FDA)

The Owner connects the client's own Stripe account; Mybizz never handles the keys ([[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md), section 3.1):

- [ ] The Owner has entered a restricted test key (`rk_test_`) in Settings → Payment Gateway, with the permissions of [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), section 3.3
- [ ] Settings shows the webhook endpoint created by the instance and Stripe Tax status Active
- [ ] Settings shows connection status Ready
- [ ] Before going live, the Owner has entered the restricted live key (`rk_live_`) and switched to Live, and Settings shows Ready in live mode

### Step 12 — Business Profile and Branding

- [ ] Business name
- [ ] Business address and contact details
- [ ] Logo uploaded
- [ ] Brand colours configured (if applicable)
- [ ] Time zone set (stored as IANA identifier; UTC used for all Data Table storage)
- [ ] Currency and locale settings confirmed

### Step 13 — What the Client Sells, and Team Setup

The first set-up depends on the project:

- [ ] **Mybizz-CS:** at least one service category and one service created; products, if the client sells any, created in the catalogue as physical products for collection or payment at the counter, or as digital downloads. Mybizz-CS has no shipping.
- [ ] **Mybizz Front Desk Assistant:** the knowledge base holds the client's services, frequently asked questions and saved replies (f-043).
- [ ] **Mybizz-Subs:** at least one membership plan created (f-050); subscription boxes, if the client sells them, created with their shipping (f-042).
- [ ] **Mybizz-Ecom:** the product catalogue created (f-038) and delivery zones and shipping set (f-065, f-042).
- [ ] Every project: team members invited (if applicable)

### Step 14 — Legal Documents

The Owner is responsible for the content of every legal document ([[[default:shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture|Legal Policy Responsibility]]](C:/dev/project-library-global/shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md)).

- [ ] The Owner's acknowledgement of responsibility is recorded
- [ ] Mybizz-CS, Mybizz-Subs and Mybizz-Ecom: the cookie banner shows on a first visit to the public site, and Refuse all loads no embedded content ([[[default:shared-features/shared-f-026/specification]]](C:/dev/project-library-global/shared-features/shared-f-026/specification.md) 1.5)

### Step 15 — Email Test

- [ ] A test email sent from the instance arrives
- [ ] Domain mailboxes: an email sent to an address on the client's domain arrives in the instance's inbox. Forwarding: an email forwarded to the instance's inbound address arrives

---

## Phase 5 — Completion

### Step 16 — Send Welcome Communication

Send the client, through the instance's email:

- [ ] Welcome email
- [ ] Platform URL
- [ ] Link to the help videos
- [ ] The subscription terms: the plan's price, monthly or annual, in the client's currency, before tax, billed by Paddle, cancel at any time, effective at the end of the paid month or year

### Step 17 — Internal Records

- [ ] Client activation date recorded in the client registry
- [ ] The client's `state` is `active` in the client registry, with its Paddle customer and subscription IDs; a `test` or `own` client has no Paddle IDs
- [ ] The New client job is `done` in mb-5-mgmt, with its steps (f-071 `get_jobs`)

---

## Post-Activation Notes

- The client instance receives every release — server logic, UI, forms and new tables and columns — when Mgmt's Release action moves it to the release image. No client action is required.
- Release notification emails are sent by mb-5-mgmt.
- The client has no access to the container, the database or the repositories. All management of the instance is through the application UI (Owner role) or through mb-5-mgmt.

---

## Rollback

An activation that cannot be completed (the client withdraws, the payment fails or a technical blocker remains) is withdrawn in mb-5-mgmt while the client is `provisioning`, as [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md) section 1.5 sets out.

## Links

- **Governs:** [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (the email service); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (database limits at creation); [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (gateway keys); [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (plans).
- **Uses:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (platform set-up); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (tokens and keys); [[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md) (provisioning security); [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (connecting Stripe); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (Stripe values); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (where keys are held); [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) (onboarding); [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) (client storage); [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) (capacity stages); [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) (billing); [[[default:shared-features/shared-f-026/specification]]](C:/dev/project-library-global/shared-features/shared-f-026/specification.md) (legal documents); [[[default:shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture]]](C:/dev/project-library-global/shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md) (the client's responsibility for policies); [[[default:anvil-docs/users/the-users-table]]](C:/dev/project-library-global/anvil-docs/users/the-users-table.md) (creating the Owner user).
- **Topics:** hosting; business.
