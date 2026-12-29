---
title: "shared-f-007-tests"
updated: "2026-12-28"
doc-id: "mb-68ed26f6"
type: test
tags: ["testing", "messages"]
aliases: ["mb-68ed26f6"]
---
# shared-f-007 — Acceptance tests

Shared by every product that uses f-007. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-007-AT-01 | Signed in as Staff | Press Help on any admin page | The Help form opens over the page | 1 | LG |
| f-007-AT-02 | Signed in as Customer | Call `send_help_message` | Refused with `not_allowed` | 1 | SC |
| f-007-AT-03 | The Help form | Send a problem with a 3 MB PNG | Mgmt receives the subject, message, screenshot, client reference, page, user's name, email and role, product and release, and nothing else | 2 | IN |
| f-007-AT-04 | The Help form | Attach an SVG file, then a 6 MB JPEG | Refused with `file_type`, then `file_too_large` | 2 | SC |
| f-007-AT-05 | The Help form | Read it before sending | The notice that no customer data is sent unless typed or shown, and the response targets, are shown | 3, 8 | LG |
| f-007-AT-06 | Mgmt reachable | Send a message | A `T-` reference shows; the ticket is in Mgmt | 4 | IN |
| f-007-AT-07 | Mgmt unreachable | Send a message, then bring Mgmt back | The Help view shows it as waiting; within 15 minutes of Mgmt's return it has a reference and `help_outbox` is empty | 4 | IN |
| f-007-AT-08 | A ticket accepted by Mgmt | Look for it in the instance's tables | No copy exists in the instance | 5 | SC |
| f-007-AT-09 | Tickets from a Manager and from Staff | Each opens the Help view, then the Owner | Each sees only their own; the Owner sees both | 6 | SC |
| f-007-AT-10 | Staff calls `get_ticket` with the Manager's reference | — | Refused with `not_found` | 6 | SC |
| f-007-AT-11 | An open ticket | Mybizz replies in Mgmt | The reply shows in the Help view, an email reaches the user, a notification opens the ticket; the user's answer joins the thread | 7 | IN |
| f-007-AT-12 | A user who sent 20 messages today | Send one more | Refused with `daily_limit` | 9 | SC |
| f-007-AT-13 | A demo app | Send a Help message | Mgmt receives it marked as a demo, with the prospect's email address | 10 | DM |
| f-007-AT-14 | The Help form and view | Open them in each of the five languages | Every label and message is in that language | — | LG |
| f-007-AT-15 | Two instances, each with tickets | Instance A asks Mgmt for a ticket of instance B by its reference | Mgmt answers `not_found`; nothing of B's is returned | 6 | SC |
| f-007-AT-16 | The Help form | Send a problem with "This stops my business" ticked | The ticket in Mgmt is marked business-stopping | 2, 8 | IN |
| f-007-AT-17 | Mgmt unreachable | Reply to a ticket, then bring Mgmt back | The reply shows as waiting, then joins the thread once | 4 | IN |
| f-007-AT-18 | A demo, two prospects with tickets, both as Owner | One opens the Help view | Only their own tickets show | 6, 10 | DM |

## Links

- **Built from:** [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md); [[[default:shared-features/shared-f-007/specification]]](C:/dev/project-library-global/shared-features/shared-f-007/specification.md).
- **Topics:** testing; messages.
