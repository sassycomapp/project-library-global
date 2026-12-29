---
title: "shared-f-018-tests"
updated: "2026-12-28"
doc-id: "mb-70f3fe4a"
type: test
tags: ["testing", "messages"]
aliases: ["mb-70f3fe4a"]
---
# shared-f-018 — Acceptance tests

Shared by every product that uses f-018. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-018-AT-01 | A new instance | Inspect its AWS keys' policy | They send only from the client's identities and read only the client's prefix; they are in the App Server's secret options, not the Vault | 2 | SC |
| f-018-AT-02 | Both SES endpoints | Post a notification with a bad signature, and one from another client's topic | Both refused; nothing is stored | 4 | SC |
| f-018-AT-03 | Forwarding mode | Forward a customer's enquiry to the inbound address | One `email_messages` row and one front-desk enquiry belonging to the customer, not the forwarding mailbox; the raw email is gone from S3 | 5, 7 | IN |
| f-018-AT-04 | Forwarding mode | Receive an email with an EICAR test virus, and one failing DMARC | The first is not stored; the second, failing DMARC under `p=quarantine`, is in Spam and reaches no front desk | 6 | SC |
| f-018-AT-05 | A verified domain | Send a booking confirmation | It leaves from `email_config.default_from`, DKIM-signed, DMARC-aligned; `email_log` is `sent` then `delivered` | 8 | IN |
| f-018-AT-06 | A Mybizz-FDA client without a domain | Reply to an enquiry | It leaves from `{instance-name}@reply.fda.mybizz.live` with the business name and the client's reply address | 8 | IN |
| f-018-AT-07 | One recipient for each stop reason of specification 1.3 step 2 | Send to each | Each is stopped with its reason in `email_log`; the test copy also writes `email_held` | 9 | BR |
| f-018-AT-08 | An address that hard-bounced | Send a confirmation and a marketing email to it | Both stopped `suppressed`; the contact's timeline shows the bounce | 10 | BR |
| f-018-AT-09 | A marketing email received | Use the link, then the one-click POST, then a forged token | The contact's `email_opt_out` is set once; the forged token changes nothing; transactional email still goes | 10, 11 | BR |
| f-018-AT-10 | Mgmt calls `email_pause` with `marketing`, then `all` | Send marketing, a confirmation and a password reset | Marketing stops; then everything stops except the password reset | 12 | BR |
| f-018-AT-11 | `email_log` rows 91 days old; a day of sending | Run the nightly run and the heartbeat | The old rows are gone; the usage carries the month and its `email_volume` so far, `marketing` and `all`, team inbox email included in `all` | 13 | DM |
| f-018-AT-12 | The domain step, domain mailboxes | Try to finish without confirming the mail record | The MX record is not written until the Owner confirms | 14 | LG |
| f-018-AT-13 | Staff member of `help@` only | List messages of `john@`, and of Unassigned | Both refused | 15 | SC |
| f-018-AT-14 | A desk address with `feeds_front_desk` | Receive an email to it | It is in the team inbox and is a front-desk enquiry | 15 | IN |
| f-018-AT-15 | A conversation of three emails | Open it; mark it unread as one member, view as another | One conversation; the other member sees it unread | 16 | LG |
| f-018-AT-16 | Messages in Trash 31 days | Run the nightly task | They and their attachments are deleted | 16 | DM |
| f-018-AT-17 | An email from a contact | Open the contact | The email is on the timeline once, even when the front desk also holds it | 17 | DM |
| f-018-AT-18 | An email 91 days old | Run the nightly run, then search and open it | The body is in the bucket, the row stays, search finds it and it opens | 18 | DM |
| f-018-AT-19 | A person with emails and a bounce | Run erasure (f-009), then send to the address | Rows, bodies and attachments are gone; the suppression row holds only the hash, reason and date; the send is stopped `suppressed` | 19 | SC |
| f-018-AT-20 | A marketing email received | Open the unsubscribe link with a GET only | The page shows a Confirm button; `email_opt_out` is unchanged | 11 | BR |
| f-018-AT-21 | Forwarding mode | Receive a forwarded email failing DMARC under `p=none`, and one under `p=reject` | The first reaches the front desk; the second is in f-048's Spam list and is released to the front desk by a team member | 6 | IN |
| f-018-AT-22 | The settings and unsubscribe page | Open them in the five languages | Every text is in that language | — | LG |
| f-018-AT-23 | Two client instances with verified domains | Each sends a booking confirmation, a marketing email and a password reset | Every email leaves through Amazon SES in `eu-west-1`, the password reset by the SES SMTP endpoint; each client's confirmation and marketing email are sent in its own SES tenant; Anvil's own email service sends none | 1 | IN |
| f-018-AT-24 | A platform application in the setup wizard; a Mybizz-FDA instance | Choose forwarding in the wizard; in Settings → Email change to domain mailboxes, then back; look for the choice in Mybizz-FDA | Each choice is saved and its domain records are requested; the change back first asks the Owner to point the mail record to the client's own mail provider; Mybizz-FDA offers forwarding only | 3 | LG |
| f-018-AT-25 | An Owner, a Manager and a Staff member of a client instance | Each edits the booking confirmation in Settings → Email; a booking is made; then reset it and book again | The Owner's and Manager's wording is sent with the booking details and manage link kept; the Staff member is refused; after reset the default is sent | 20 | BR |
| f-018-AT-26 | The template editor | Save a message holding `{password}` and one holding an HTML script tag | The first is refused; the second arrives as plain text and nothing runs | 20 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-018/specification]]](C:/dev/project-library-global/shared-features/shared-f-018/specification.md).
- **Topics:** testing; messages.
