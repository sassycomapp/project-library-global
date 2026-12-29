---
title: "shared-f-017-tests"
updated: "2026-12-28"
doc-id: "mb-dbba9baf"
type: test
tags: ["testing", "payments"]
aliases: ["mb-dbba9baf"]
---
# shared-f-017 — Acceptance tests

Shared by every product that uses f-017. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-017-AT-01 | Leads with values in three stages | Open the sales board | One column per f-016 stage, each with its count and total value; no deals board exists | 1, 2 | LG |
| f-017-AT-02 | A Staff member assigned two of ten leads | Open the board and the list; move an unassigned lead by direct call | Only the two show; the move is refused with `not_allowed` | 2 | SC |
| f-017-AT-03 | An open lead | Move it to `lost_not_fit` | The reason is required and stored | 3 | LG |
| f-017-AT-04 | A company with two contacts, a lead and a quote | Open it; delete it | Every link shows; delete is refused with `has_links` | 4, 5 | DM |
| f-017-AT-05 | Two quotes sent at the same moment | Send both | Their numbers are consecutive `QT-{year}-` numbers with no gap or repeat | 6 | DM |
| f-017-AT-06 | A draft with two lines for a UK customer | Send it | Line amounts, subtotal, tax and total agree; the PDF is emailed with the link; the lead moves to `proposal_quote`; the timeline shows the quote | 6, 8 | BR |
| f-017-AT-07 | A sent quote | Revise and send the revision; open the old link | The old quote is `superseded` and its link says a newer quote exists; the new quote has a new number | 8 | DM |
| f-017-AT-08 | A sent quote | Accept it twice, once from the link and once from the portal | Exactly one invoice exists with the quote's lines, tax and total; the lead is `won`; the business is notified; the audit trail records the network address | 9 | BR |
| f-017-AT-09 | A quote whose valid-until date was yesterday, before the hourly task ran | Accept it; then run the task | Refused with `expired`; the task sets `expired` | 10 | DM |
| f-017-AT-10 | A sent quote | Decline it with a reason | It is `declined`; the lead's stage is unchanged; the business is notified | 11 | LG |
| f-017-AT-11 | A Staff member | Create a quote for another member's lead | Refused with `not_allowed` | 7 | SC |
| f-017-AT-12 | An unknown token | Open `/quote/{token}` 30 times in a minute | Nothing is shown about any quote; later calls are refused with `rate_limited` | 9 | SC |
| f-017-AT-13 | A person with an accepted and a declined quote | Run erasure (f-009) | The accepted quote is kept with an end date 10 years on; the declined one is deleted | 12 | SC |
| f-017-AT-14 | A draft with validity 91 days | Send it | Refused with `validity_too_long` | 6 | DM |
| f-017-AT-15 | A sole trader company whose only contact is erased, with one invoice | Run an access request for that contact, then erasure (f-009) | The company's email, telephone, address and notes are empty and its name stays; the access export includes the company | 12 | SC |
| f-017-AT-16 | A French-speaking contact | Send a quote | The PDF, email and accept page are in French | — | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-017/specification]]](C:/dev/project-library-global/shared-features/shared-f-017/specification.md).
- **Topics:** testing; payments.
