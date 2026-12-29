---
title: "shared-f-018-specification"
updated: "2026-12-28"
doc-id: "mb-c6927ad6"
type: feature
tags: ["messages", "outside services", "security", "database"]
aliases: ["mb-c6927ad6"]
---
# shared-f-018 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Set-up

1. Mgmt holds the AWS account with SES production access, on à la carte pricing, one receipt rule set and one S3 bucket for received email in `eu-west-1`, and Mybizz's Cloudflare user (`mb-5-mgmt` f-071). The bucket has a lifecycle rule that deletes any received email after 7 days. An account holds at most 200 clients, one receipt rule each. When an account reaches 180 clients the developer opens another, set up the same way with its own inbound domain `in{n}.{product}.mybizz.live` (`n` = 2, 3 and on), and New client places each later client there (`mb-5-mgmt` f-071).
2. At New client, Mgmt creates the client's SES tenant, with its own suppression list for bounces and complaints, and configuration set (click tracking on, open tracking off, decision 31), the receipt rule for the client's inbound address and, for domain mailboxes, the client's domain; the S3 prefix `{instance-name}/`; two SNS topics (received email, sending events) subscribed to the instance's endpoints, each subscription retrying for the longest time SNS allows (one hour) and passing what it cannot deliver to the client's dead-letter queue (Amazon SQS, messages kept 7 days); and the AWS keys, whose policy allows `ses:SendEmail` and `ses:SendRawEmail` only for the client's identities `s3:GetObject` and `s3:DeleteObject` only under the client's prefix, and `sqs:ReceiveMessage` and `sqs:DeleteMessage` only on the client's queue. The keys and the SES SMTP password derived from them are platform credentials (`aws_access_key_id`, `aws_secret_access_key`, `ses_smtp_password`, f-002); the region, tenant, configuration set, prefix and queue address are the `config` key `ses` (f-004).
3. The records of each mode, and when DMARC is written, are set by the domain step: [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md), 1.5 step 2. The MX record of domain mailboxes (`inbound-smtp.eu-west-1.amazonaws.com`, priority 10) is written only after the Owner's confirmation (rule 14). `email_config` records each check.
4. `set_email_mode(mode)` in Settings → Email repeats the domain step's records for the new mode; switching from domain mailboxes to forwarding asks the Owner to point the mail record back to the client's own mail provider first.

f-018 registers with f-003 `register_step` the check of the setup step `channels` (at least one channel is connected).

### 1.2 Receiving

1. SES receives the email, scans it, checks SPF, DKIM and DMARC, stores the raw email under the client's prefix and publishes to the client's received-email topic, which calls `/_/api/email/inbound`.
2. The endpoint checks the SNS signature against Amazon's signing certificate and that the topic is the client's own (rule 4), writes `webhook_log` (`gateway` `ses`), starts the background task `process_inbound` and returns 200. A subscription confirmation is accepted only for the client's own topic.
3. `process_inbound` reads the raw email, parses it with Python's `email` library, and:
   - deletes it unread when the virus verdict fails;
   - otherwise writes one `email_messages` row with the address it was sent to, the sender, the recipients, the subject, the bodies, the `Message-ID`, `In-Reply-To` and `References` headers and the verdicts, puts attachments in the bucket under `email/attachments/`, and links `contact_id` when the sender's address matches a contact (f-016);
   - sets the folder `spam` when the spam verdict fails, or when `dmarcVerdict` is `FAIL` and `dmarcPolicy` is `quarantine` or `reject`; a DMARC fail under a `none` policy, common for forwarded email, is not spam;
   - in forwarding mode, or when the address feeds the front desk, passes every email not in `spam` to f-048, and lists spam in f-048's Spam list, from which a team member releases it to the front desk; which writes its `messages` row with `email_message_id`;
   - deletes the raw email from S3.
4. A forwarded email's original sender is read from the forwarded message's headers or `Reply-To`, so the enquiry belongs to the customer, not to the client's forwarding mailbox.
5. A notification that SNS could not deliver waits in the client's dead-letter queue. `retry_ses_events` reads the queue once an hour, handles each notification as step 2 (received email) or 1.4 step 1 (sending events), and deletes it from the queue.

### 1.3 Sending

1. `send_email(to, subject, body, kind, from_address_id, contact_id, related_id, attachments, headers)` is the only way an email leaves; `kind` is `team` (team inbox), `transactional`, `marketing` or `system`.
2. It applies these checks in order and, at the first that stops the email, writes `email_log` with `status` `stopped` and the `reason`, and returns `stopped`:

| Order | Check | Reason |
|---|---|---|
| 1 | The address, or its keyed hash, is in `email_suppressions` | `suppressed` |
| 2 | The contact has `do_not_contact` (f-016), for every kind but `system` sent to the user's own sign-in or pending sign-in address (f-001 rule 24) | `do_not_contact` |
| 3 | `is_sample` of the contact or related row (f-015), outside demo mode | `sample` |
| 4 | `account_state.public` is `closed` and the recipient is not a team member (f-013) | `suspended` |
| 5 | `is_test_copy` and the recipient is not an active team member (f-011); also writes `email_held` to the audit trail | `test_copy` |
| 6 | Demo mode and the email has no demo user behind it, except the sign-in code of `request_demo_code` (f-014). An email with a demo user behind it goes to that user's proved address in place of the recipient's | `demo` |
| 7 | `kind` is `marketing` and the contact has no `consent.marketing` or has `email_opt_out` (f-016); `consent_pending` instead while `consent.pending_since` is less than 30 days ago | `no_consent` / `consent_pending` |
| 8 | `config.email_pause` holds `marketing` for a marketing email, or `all` for any kind but `system` | `paused` |

3. Otherwise it builds the message from the sender's address on the client's domain (for `team`, the chosen address; otherwise `email_config.default_from`), adds the address's signature for `team`, adds the referral banner to `marketing` email when `referral_banner_in_emails` is on (f-013), adds for `marketing` the unsubscribe link and the headers `List-Unsubscribe` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`, sends it through the SES API in the client's tenant and configuration set, and writes `email_log` (`sent`, `ses_message_id`) or, for `team`, an `email_messages` row in Sent.
4. Marketing email is sent in batches within the SES sending rate (f-019 calls `send_email` per recipient).
5. A failure of the SES call writes `email_log` `failed` with the error, and the calling feature shows its own fallback (for example f-001's "Email not sent").
6. Anvil's Users service emails (sign-in, confirmation, password reset) go through Anvil's Email service with Use Custom Mail Server: `email-smtp.eu-west-1.amazonaws.com`, port 587, STARTTLS, with the platform credentials of 1.1 step 2.

### 1.4 Sending events and unsubscribe

1. SES publishes delivery, bounce, complaint and click events to the client's events topic, which calls `/_/api/email/events`, checked as in 1.2 step 2.
2. Delivery sets `email_log.status` `delivered`. A hard bounce or a complaint adds the address to `email_suppressions` with its reason, sets `email_log.status` `bounced` or `complained`, adds an `email_bounced` or `email_complained` timeline event to the contact (f-016) and, for a front desk reply, a `send_failed` action-queue item (f-048). Each event of a marketing email, and each click, also goes to f-019's `record_campaign_event`.
3. `/_/api/email/unsubscribe` carries a signed token of the contact and the campaign. A GET only shows a page with a Confirm button, so a mail scanner that opens the link unsubscribes no one; the Confirm button sends a POST. A POST, from that button or a mail app's one-click request (RFC 8058, `List-Unsubscribe=One-Click`), sets the contact's `email_opt_out` (f-016), records the change on the timeline and passes the unsubscribe to f-019's `record_campaign_event`. An invalid token changes nothing.
4. The management action `email_pause` (f-012 `register_management_action`), called by Mgmt under `adr-fair-use-limits`, sets `config.email_pause` to `none`, `marketing` or `all`.

### 1.5 The team inbox

1. `list_messages(address_id, folder, sort, filters, search)` returns the messages of an address the user belongs to, or of every address for the Owner, or of Unassigned for the Owner and Managers. Sort by date, sender, recipient or subject; filter by unread, starred, attachment, date range and sender; search sender, recipient, subject, body and attachment names, including archived bodies.
2. `get_conversation(thread_id)` returns the conversation; `thread_id` is set from `In-Reply-To` and `References`, or a new one.
3. `send_message` sends through `send_email` with `kind` `team`; `save_draft` saves every few seconds while writing.
4. `mark`, `star`, `move` (folder or address), `delete` (to Trash) and `restore` act on one or many messages. A nightly task deletes messages in Trash or Spam for more than 30 days, with their attachments.
5. `add_as_lead(message_id)` calls f-016's `find_or_create_contact` and `create_lead` with the sender.
6. `save_address` creates or edits an address: `kind`, `display_name`, members, signature, auto-reply text and dates, `feeds_front_desk`. An auto-reply is sent once per sender per day while its dates include today.

### 1.6 Storage

`email_messages` bodies are moved to the bucket after 90 days through f-008's `register_archive`; the row stays as the index and opens its body from the bucket. `purge_trash_and_spam` also deletes `email_log` rows after 90 days (Baseline, Email logs). Every email is in the exit export (f-008).

### 1.7 Personal data and usage

f-018 registers with f-009: `email_messages` with its bodies and attachments in the bucket (`delete`, with `bucket_fn`), `email_log` (`delete`), `email_suppressions` (`anonymise`: the address is emptied and only `email_hash`, the HMAC-SHA-256 of the trimmed, lowercase address with `encryption_key`, the reason and the date stay, so the address is never emailed again). It registers `email_volume` with f-012's `register_usage`: the month (`YYYY-MM`, UK time) and the emails sent in it, `marketing` and `all`, counting `email_log` rows that SES accepted and team inbox emails sent from `email_messages`.

### 1.8 Email templates

1. Settings → Email lists the types of `email_templates.template_type`, except `auto_reply`, which is the front desk's acknowledgement and is edited as a saved reply (f-043). For each type and language it shows the subject and message in use.
2. `save_template(template_type, language, subject, message)` stores the row, with `body_text` the message and `body_html` built from it on the server, every character escaped. The message is plain text and may hold the placeholders `{first_name}` and `{business_name}`; any other placeholder is refused.
3. `reset_template(template_type, language)` sets the row's `is_active` false.
4. `get_template(template_type, language)` returns the active row, otherwise the default from the phrase files (f-006). Every feature that sends an email of one of these types takes its subject and message from it and adds its own links, amounts, attachments and legal lines.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_email_settings` | Owner, Manager | — | Settings and record checks | `not_allowed` |
| `set_email_mode` | Owner | Mode | Settings and record checks | `not_allowed`, `confirm_mx_needed`, `demo_read_only` |
| `save_address`, `delete_address` | Owner, Manager | Address fields | The address | `not_allowed`, `address_taken`, `address_invalid` |
| `get_templates` | Owner, Manager | Language | Each type with the subject and message in use, and whether edited | `not_allowed` |
| `save_template`, `reset_template` | Owner, Manager | Type, language, subject, message | The template | `not_allowed`, `unknown_placeholder` |
| `list_messages`, `get_conversation` | Team member of the address; Owner; Owner and Manager for Unassigned | As 1.5 | Messages | `not_allowed` |
| `send_message`, `save_draft` | Member of the sending address | Message | — | `not_allowed`, `stopped` with the reason |
| `mark`, `star`, `move`, `delete`, `restore` | Member of the address | Message ids | — | `not_allowed` |
| `add_as_lead` | Member of the address | `message_id` | The lead | `not_allowed` |

Server-only and endpoints:

| Item | Used by | Does |
|---|---|---|
| `send_email` | Every feature that emails | 1.3 |
| `get_template` | Every feature that sends an email of a template type | 1.8 step 4 |
| `register_assist("email_reply", …)` (f-022) | At start-up | Registers the AI-drafted reply in the team inbox's reply composer only; the front desk registers its own use (f-048) ([[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) 1.2) |
| `/_/api/email/inbound`, `process_inbound` | SNS | 1.2 |
| `/_/api/email/events` | SNS | 1.4 steps 1 and 2 |
| `/_/api/email/unsubscribe` | Recipients | 1.4 step 3 |
| `email_pause` | Mgmt | 1.4 step 4 |
| `purge_trash_and_spam`, nightly | Scheduled task | 1.5 step 4 |
| `retry_ses_events`, every 5 minutes | Scheduled task | Processes unprocessed SES rows of `webhook_log`; once an hour, reads the dead-letter queue (1.2 step 5) |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `email_config` | `send_email`, settings | Domain step, `set_email_mode` |
| `email_addresses` | Every team inbox function | `save_address`, `delete_address` |
| `email_messages` | Team inbox, f-016 timeline | `process_inbound`, `send_email` (`team`), team inbox actions |
| `email_log` | f-012 usage | `send_email`, events |
| `email_suppressions` | `send_email` | Events |
| `email_templates` | `get_template`, `get_templates` | `save_template`, `reset_template` |
| `contacts` (f-016): `email_opt_out`, `do_not_contact`, `consent` | `send_email` | Unsubscribe |
| `config` (f-004): `ses`, `email_pause` | `send_email` | Mgmt |
| `webhook_log` | — | Both SES endpoints |

## 4. Integrations

| Service | Use | On failure |
|---|---|---|
| Amazon SES API and SMTP | Sending | `email_log` `failed`; the caller's fallback |
| Amazon SES receiving, S3, SNS, SQS | Receiving and events | SNS retries for up to one hour, then holds the notification in the client's dead-letter queue; raw email stays in S3 up to 7 days |
| Cloudflare API, through Mgmt | Domain records | The domain step shows the record still missing |

## 5. Security

- The AWS keys send only from the client's identities and read only the client's prefix; they are platform credentials, never in the Vault or the code.
- Both SNS endpoints check Amazon's signature and the client's own topic; the unsubscribe endpoint accepts only a signed token.
- Infected email is never stored; spam and failed DMARC are kept apart from the front desk.
- Each team member reads only the addresses the member belongs to, checked on the server.

## 6. Text and languages

Every screen text, the unsubscribe page and the fixed parts of email (signatures' labels, the unsubscribe line, the referral banner) exist in English, French, German, Spanish and Italian, in the recipient's language (f-006).

## Links

- **Governs:** [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (Amazon SES for every email); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the fair-use email pause); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions, endpoints and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable function and endpoint); [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md) (Amazon SES, S3, SNS and SQS); [[[default:security-global/cloud/sec-email-service-trust-boundary]]](C:/dev/project-library-global/security-global/cloud/sec-email-service-trust-boundary.md) (trust in the email service); [[[default:security-global/threat-models/sec-inbound-messaging-providers]]](C:/dev/project-library-global/security-global/threat-models/sec-inbound-messaging-providers.md) (signed notifications of received email); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (email templates in five languages).
- **Uses:** [[[default:anvil-docs/server/email/sending-and-receiving]]](C:/dev/project-library-global/anvil-docs/server/email/sending-and-receiving.md) (Anvil Email service set to the SES server); [[[default:anvil-docs/users/configuring-emails]]](C:/dev/project-library-global/anvil-docs/users/configuring-emails.md) (Users service emails sent through it); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (inbound and event endpoints); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (processing received email); [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) (the domain records); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (default template texts); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (the auto reply is a saved reply); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (passing email to the front desk); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md).
- **Built from:** [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-018/shared-f-018-schema]]](C:/dev/project-library-global/shared-features/shared-f-018/shared-f-018-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-018/tests]]](C:/dev/project-library-global/shared-features/shared-f-018/tests.md).
- **Topics:** messages; outside services; security; database.
