---
title: "shared-f-009-tests"
updated: "2026-12-28"
doc-id: "mb-ecaef31f"
type: test
tags: ["testing", "security", "personal data and law"]
aliases: ["mb-ecaef31f"]
---
# shared-f-009 — Acceptance tests

Shared by every product that uses f-009. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-009-AT-01 | Every server function | Call each from a session without the role it needs, and read a data table from browser code | Each call is refused; the table read fails | 1 | SC |
| f-009-AT-02 | Not signed in | Call a public function 11 times in a minute from one address | The 11th is refused with the rate-limit message | 2 | SC |
| f-009-AT-03 | Signed in | Call server functions 101 times in a minute | The 101st is refused | 2 | SC |
| f-009-AT-04 | Expired counters | The hourly clean-up | Their rows are gone | 2 | BR |
| f-009-AT-05 | A payment | Inspect every table, log and request | No card number exists; the card was entered on Stripe's page only | 3 | SC |
| f-009-AT-06 | A failed sign-in, a Vault opening and a failed payment | Search every log and event | No password, code, token, card data, Vault value or personal data beyond row ids | 4 | SC |
| f-009-AT-07 | A background task failing past the threshold | Watch Mgmt | An event arrives, with no personal data | 5 | IN |
| f-009-AT-08 | Signed in as Owner | Record an access request received today | It shows open, due one month from today | 7 | BR |
| f-009-AT-09 | Signed in as Manager | Call `list_data_requests` | Refused with `not_allowed` | 6, 7 | SC |
| f-009-AT-10 | A contact with bookings, invoices and emails | Run the access export | The zip holds every registered row of that person as JSON and CSV; the link expires after 24 hours | 8 | BR |
| f-009-AT-11 | The same contact | Run the erasure | Contact and emails are gone or anonymous; invoices are kept, marked with their end date; the audit row holds the request id only | 9 | BR |
| f-009-AT-12 | An erasure after last night's copy | Restore that copy | The erased person's data is erased again | 9 | DM |
| f-009-AT-13 | A restricted contact in a sequence | The sequence's next send falls due | Nothing is sent; no AI draft is made for that contact | 10 | BR |
| f-009-AT-14 | A contact's wrong address corrected | Record a rectification request and close it | The request shows done with its outcome | 11 | BR |
| f-009-AT-15 | Signed in as Customer | Ask for erasure in the portal | A portal erasure request exists; every active Owner is notified | 12 | LG |
| f-009-AT-16 | Signed in as Owner 6 minutes after sign-in | Run an erasure | Refused with `fresh_second_factor_needed` | 13 | SC |
| f-009-AT-17 | An open request received 20 days ago | Extend by two months with a reason; then try 3 | The deadline moves two months; 3 is refused with `too_long` | 7 | BR |
| f-009-AT-18 | A done erasure | Read its request | `subject_email`, `subject_name` and `subject_rows` are empty; only the keyed hash remains | 9 | SC |
| f-009-AT-19 | A contact with an email body already moved to the bucket | Run the erasure, then the access export of another contact | The body is gone from the bucket; the other export includes that contact's bucket history | 8, 9 | BR |
| f-009-AT-20 | The data request screens | Open them in each of the five languages | Every label and message is in that language | — | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-009/specification]]](C:/dev/project-library-global/shared-features/shared-f-009/specification.md).
- **Topics:** testing; security; personal data and law.
