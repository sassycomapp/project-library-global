---
title: "shared-f-044-tests"
updated: "2026-12-28"
doc-id: "mb-9e2bfdb2"
type: test
tags: ["messages", "testing"]
aliases: ["mb-9e2bfdb2"]
---
# shared-f-044 — Acceptance tests

Shared by every product that uses f-044. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-044-AT-01 | Webchat on; the client's site in `allowed_origins` | Open a page of the site | The bubble shows in the chosen corner in the client's palette | 1 | LG |
| f-044-AT-02 | Another website copies the code line | Open its page | The browser refuses to show the chat frame | 1 | SC |
| f-044-AT-03 | Privacy Policy published | Open the chat | The AI line, the greeting and "See our Privacy Policy" show | 2 | LG |
| f-044-AT-04 | A browser in German; a business in English | Open the chat and ask in German | Window texts and the reply in German | 3 | IN |
| f-044-AT-05 | A browser in Japanese | Open the chat | Window texts in the business language | 3 | IN |
| f-044-AT-06 | A page of the client's site with the bubble; the chat opened, nothing sent | Inspect the browser's cookies and storage for the instance's address | Nothing stored at all; after the first message, only the conversation key | 4 | SC |
| f-044-AT-07 | A conversation 10 days old | Return to the site | The conversation and any approved reply show | 4 | LG |
| f-044-AT-08 | Approval mode `approve_before_send` | Ask a question | "A team member will reply shortly"; the approved reply shows in the chat and goes by email | 5 | LG |
| f-044-AT-09 | Approval mode `autonomous_low_risk`; an approved acknowledgement reply for webchat | Ask a first question | The acknowledgement shows within seconds; the AI's answer waits for approval | 5 | LG |
| f-044-AT-10 | A visitor leaves an email address | Submit the details | One contact and lead, source `webchat`; no marketing consent recorded | 6 | BR |
| f-044-AT-11 | The visitor's email belongs to an existing contact | Submit the details | The session links to that contact; no duplicate | 6 | DM |
| f-044-AT-12 | A team member replied in the session; mode `autonomous_low_risk` | The visitor asks again | The AI draft waits for approval | 7 | BR |
| f-044-AT-13 | One network address | Send 31 messages in an hour | The 31st is not stored; the answer looks the same | 8 | SC |
| f-044-AT-14 | A message holding `<script>` | Send it | Shown as text in the chat and the inbox | 8 | SC |
| f-044-AT-15 | Anonymous sessions 91 and 89 days old; the setting 90 | Run the purge | The 91-day session and its messages deleted; the other kept | 9 | DM |
| f-044-AT-16 | Sample data outside demo mode | Ask about services | No sample service named | 10 | DM |
| f-044-AT-17 | A keyboard-only visitor with a screen reader | Open the chat, send and receive | Every control reachable; the new reply announced | 11 | LG |
| f-044-AT-18 | The contact is `do_not_contact` | A reply is approved | Shown in the chat only; no email or SMS | 5 | BR |
| f-044-AT-19 | Instance `public` `closed` | Open a page of the site | No bubble; a direct call to `send` is refused quietly | 1 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-044/specification]]](C:/dev/project-library-global/shared-features/shared-f-044/specification.md).
- **Topics:** messages; testing.
