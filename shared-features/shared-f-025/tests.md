---
title: "shared-f-025-tests"
updated: "2026-12-28"
doc-id: "mb-e978e93f"
type: test
tags: ["testing", "screens"]
aliases: ["mb-e978e93f"]
---
# shared-f-025 — Acceptance tests

Shared by every product that uses f-025. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-025-AT-01 | A Customer signed in | Open each section | Only the Customer's own records show | 1 | SC |
| f-025-AT-02 | A Customer | Sign in with the password only | A second factor is asked for | 1 | SC |
| f-025-AT-03 | A guest's first booking | Read the confirmation email; follow "Create your account" | The set-password link arrives; the account is created after password and second factor | 2 | LG |
| f-025-AT-04 | — | Ask for access with an unknown address and with a known one | The page answers the same; only the known address receives an email | 2 | SC |
| f-025-AT-05 | — | Ask for access 6 times in an hour from one address | The 6th is refused as rate-limited | 2 | SC |
| f-025-AT-06 | A contact with a booking | An Admin invites the contact | The set-password link is sent; a Staff user cannot invite | 2 | SC |
| f-025-AT-07 | Mybizz-CS and Mybizz-Subs | Sign in as a Customer in each | CS shows My Bookings and My Packages; Subs shows My Membership and Membership Card; both show My Invoices, My Quotes, My Reviews and Account | 3, 4 | LG |
| f-025-AT-08 | A Customer with a booking tomorrow and an invoice due | Open My Dashboard | Both show | 3 | LG |
| f-025-AT-09 | A Customer | Change phone, language and marketing choice | The contact and user are updated; the portal shows in the new language | 5, 10 | LG |
| f-025-AT-10 | A Customer | Change the sign-in email in Account and confirm from the new address | Sign-in and the contact both use the new address; the old address receives a notice | 5 | LG |
| f-025-AT-11 | A Customer | Ask for erasure | An erasure request is created and the Owners are notified (f-009) | 5 | LG |
| f-025-AT-12 | A Customer | Open "Contact us" and send | The form is filled with the Customer's name and email; the message reaches the team | 6 | LG |
| f-025-AT-13 | Two Customers | One calls a portal function with the other's invoice id | Refused as `not_found` | 7 | SC |
| f-025-AT-14 | A team member | Call a portal function | Refused | 7 | SC |
| f-025-AT-15 | `account_state.public` `closed` | Open the portal | "Temporarily unavailable" | 8 | BR |
| f-025-AT-16 | Suspended with `public` `open` | Open the portal | The portal works | 8 | BR |
| f-025-AT-17 | Sample data present, outside demo mode | A real Customer opens the portal | No sample record shows | 9 | BR |
| f-025-AT-18 | Demo mode | Switch to the Customer role | The portal opens on the sample business | 9 | LG |
| f-025-AT-19 | Palette Warm Coral, Customer language `it` | Open the portal | Warm Coral and Italian | 10 | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md); [[[default:shared-features/shared-f-025/specification]]](C:/dev/project-library-global/shared-features/shared-f-025/specification.md).
- **Topics:** testing; screens.
