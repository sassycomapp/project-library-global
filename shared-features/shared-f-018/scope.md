---
title: "shared-f-018-scope"
updated: "2026-12-28"
doc-id: "mb-62fbcb00"
type: feature
tags: ["messages", "outside services", "personal data and law"]
aliases: ["mb-62fbcb00"]
---
# shared-f-018 — Scope

## Purpose

Every email of a client instance, received and sent, travels through one email service, Amazon SES, under the client's own domain, with no mailbox to buy and no email bill for the client. A client either keeps its existing mailbox and forwards enquiries to Mybizz, or moves its domain's email into a team inbox inside the application.

## Parts

| Part | Name | Rules |
|---|---|---|
| f-018.1 | Email forwarding mode | 5 to 7 |
| f-018.2 | Email sent through Amazon SES | 8 to 13 |
| f-018.3 | Domain mailboxes with a team inbox | 14 to 18 |

Rules 1 to 4 and 19 apply to every part. The purge of Spam and Trash (rule 16), the timeline entry (rule 17) and the archiving of bodies (rule 18) apply to forwarding mode too.

## Rules

1. Every email an instance receives or sends goes through Amazon SES in Mybizz's AWS account, in the region `eu-west-1`, with one SES tenant per client, so one client's sending reputation never touches another's. Anvil's own email service sends nothing: the sign-in and password emails of Anvil's Users service go through Anvil's Email service set to a custom mail server, the SES SMTP endpoint. Mybizz pays for SES.
2. Mgmt creates each client's SES tenant, domain identity, receipt rule, notification topics and AWS keys at New client (`mb-5-mgmt` f-071), and writes the domain's records at the wizard's domain step (f-003). The keys are platform credentials (f-002); they allow sending only from the client's own domain and reading only the client's own received-mail prefix.
3. The client chooses the email mode in the wizard (f-003) and may change it in Settings → Email: forwarding (f-018.1) or domain mailboxes (f-018.3). Mybizz-FDA uses forwarding only.
4. Every endpoint that receives a notification from Amazon checks its signature and that it comes from the client's own topic before acting.

### f-018.1 Forwarding

5. Each instance has one inbound address, `{instance-name}@in.{product}.mybizz.live`, where `{product}` is `fda`, `subs`, `cs` or `ecom`; a client in a later AWS account has `in{n}.` in place of `in.` (specification 1.1 step 1). The client keeps its own mailbox and forwards enquiries to that address.
6. SES scans each received email for viruses and spam and checks SPF, DKIM and DMARC. An email that fails the virus check is deleted unread. An email that fails the spam check, or fails DMARC where the sender's domain asks receivers to quarantine or reject, is kept as spam: it does not reach the front desk until a team member releases it, and nothing is lost silently.
7. Every other forwarded email becomes an enquiry at the front desk (f-048) and is stored as an email.

### f-018.2 Sending

8. Every email leaves through one function, `send_email`, signed with DKIM and aligned for DMARC. It is sent from the client's verified domain; a Mybizz-FDA client without a verified domain sends from `{instance-name}@reply.fda.mybizz.live`, with the business name as the sender name and the client's own address as the reply address.
9. Before sending, `send_email` stops any email that the address's suppression, `do_not_contact` (f-016), a sample record (f-015), a closed suspension (f-013), a test copy (f-011), demo mode (f-014), missing marketing consent (f-016) or a fair-use pause forbids. Each stopped email is recorded with its reason and not sent.
10. A hard bounce or a complaint puts the address on the suppression list, and no email of any kind is sent to it again. An unsubscribe ends marketing email only, through the contact's opt-out (f-016).
11. Every marketing email carries an unsubscribe link and the one-click unsubscribe headers. Opening the link only shows a page with a Confirm button; the confirmation, or a mail app's one-click request, unsubscribes.
12. When Mgmt reports a fair-use pause (`adr-fair-use-limits`), marketing email, or all email but sign-in, waits until the pause ends.
13. Every email that is not in the team inbox is logged for 90 days; the daily email volume is reported to Mgmt (f-012).

### f-018.3 Domain mailboxes and the team inbox

14. The domain's mail record points to SES only after the Owner confirms that every email to the domain will then arrive in the team inbox.
15. The Owner and Managers create any number of personal and desk addresses on the domain. Each team member sees only the addresses the member belongs to; the Owner sees every address. Email to an address that does not exist lands in Unassigned, seen by the Owner and Managers. An address may be set to feed the front desk (f-048).
16. The team inbox holds the folders Inbox, Drafts, Sent, Archive, Spam and Trash; groups conversations by their headers; shares read and unread per address; and offers reply, reply all, forward, search, bulk actions, Add as lead (f-016) and an AI-drafted reply (f-022). Trash and Spam are emptied after 30 days.
17. Email from or to a contact appears on the contact's timeline (f-016).
18. Email bodies stay in the instance for 90 days and then move to the client's bucket, staying searchable; attachments are always in the bucket (f-008). All email is part of the exit export.

### Every part

19. Email is personal data: its rows, bodies and attachments are registered for access and erasure (f-009). A suppressed address stays suppressed after erasure as a minimal record: only a keyed hash of the address, the reason and the date, so the person is never emailed again.
20. In a client instance the Owner or a Manager changes the wording of the automatic emails in Settings → Email, per email type and language: the subject and the message. The links, amounts, attachments and legal lines are added by the sending feature and cannot be changed or removed. An email not edited uses the default from the phrase files, and an edit can be reset to it. Sign-in emails, campaigns, sequences and saved replies are not edited here.

## Limits

- Marketing campaigns, sequences and their metrics are f-019's. The front desk's handling of an enquiry is f-048's.
- Mybizz's own email to clients is sent by Mgmt from Mybizz's own domain.

## Depends on

- f-002 platform credentials; f-003 the domain step; f-008 the bucket; f-009 personal data; f-011 test copy; f-012 usage and management actions; f-013 suspension and the referral banner; f-014 demo mode; f-015 sample rows; f-016 contacts, consent and the timeline; f-022 the AI reply; f-048 the front desk.

## Links

- **Governs:** [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (Amazon SES for every email); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the email volume limit).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (platform credentials); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the domain step); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (attachments and old bodies in the bucket); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md) (email held in a test copy); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (usage figures and management actions); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (suspension and the referral banner); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (demo mode); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts, consent and timeline); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the AI reply); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (the front desk); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (marketing campaigns).
- **Tested by:** [[[default:shared-features/shared-f-018/tests]]](C:/dev/project-library-global/shared-features/shared-f-018/tests.md).
- **Topics:** messages; outside services; personal data and law.
