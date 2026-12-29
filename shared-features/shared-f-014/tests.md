---
title: "shared-f-014-tests"
updated: "2026-12-28"
doc-id: "mb-a6ac9e1c"
type: test
tags: ["testing", "marketing"]
aliases: ["mb-a6ac9e1c"]
---
# shared-f-014 — Acceptance tests

Shared by every product that uses f-014. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-014-AT-01 | Mybizz's registration | Look for a trial or money-back offer | None exists | 1 | BR |
| f-014-AT-02 | Each platform application | Open `demo-{product}.mybizz.live` | The product's current release shows its sample business | 2, 3, 9 | LG |
| f-014-AT-03 | A demo app | Request a code for an address, sign in with a wrong code, then the right one | The wrong code is refused; the right one signs in as Owner | 4 | SC |
| f-014-AT-04 | One address | Request 4 codes in an hour | The 4th is refused | 4 | SC |
| f-014-AT-05 | Signed in to a demo | Switch to Staff, then Customer | The menus change to the role's; Customer opens the portal | 4 | LG |
| f-014-AT-06 | A client instance | Call `switch_demo_role` and `demo_sign_in` | Both refused with `not_demo` | 4 | SC |
| f-014-AT-07 | Any demo page | Look at the top | The shared-demo banner shows | 5 | LG |
| f-014-AT-08 | A demo, prospect A signed in | A books for a sample customer; a sample reminder falls due | A receives the confirmation, marked Demo; the reminder is recorded and not sent | 6 | BR |
| f-014-AT-09 | A demo | Pay with the shown test card | The payment completes in the provider's test mode | 6 | BR |
| f-014-AT-10 | A demo user | Make 21 AI requests in a day | The 21st is refused with the allowance message | 6 | BR |
| f-014-AT-11 | A demo, as Owner | Save in the Vault, the business profile and the users tab; open the setup wizard | Each save is refused with `demo_read_only`; the wizard shows every step filled in, read-only | 7 | DM |
| f-014-AT-12 | A demo after a day of use | Run the reset | Every table but `config` and the Vault holds only the sample business, dated to today; no demo user remains; the Vault's test keys are still there | 8 | DM |
| f-014-AT-13 | A reset that fails | Watch Mgmt | A `task_failed` event arrives | 8 | IN |
| f-014-AT-14 | A demo | Press Register | The product's registration opens | 10 | LG |
| f-014-AT-15 | `mybizz.live` | Send an enquiry through the web form and the webchat | Mybizz's front desk replies under Mybizz-FDA's rules | 11 | IN |
| f-014-AT-16 | Prospects A and B signed in to one demo, both as Owner | B opens the users list, the activity log and every screen that lists users | A's address appears nowhere | 5 | SC |
| f-014-AT-17 | A demo app at its daily AI cap | A new demo user makes an AI request | Refused with the demo AI-limit message | 6 | BR |
| f-014-AT-18 | The sign-in page | Read it | The notice says the address is used only for the demo, deleted from the demo nightly, kept with a Help message for 30 days after its last reply and never used for marketing, and links to `mybizz.live`'s privacy policy | 4 | LG |
| f-014-AT-19 | The sign-in page, banner and role switcher | Open each in the five languages | Every text is in that language | — | LG |
| f-014-AT-20 | `mybizz.live`, its Privacy Policy published | Send an enquiry through the web form and the webchat; open the privacy link beside each | Both enquiries are stored in `mybizz.fda.mybizz.live` and in no other instance; each link opens the Privacy Policy of `mybizz.live`, which names Mybizz as controller | 12 | IN |
| f-014-AT-21 | A demo app set up as specification 1.5 says | Sign in, send a Help message, ask the AI helper, pay with the test card; search its secrets, Vault and `config` for any client instance's value and for `mgmt_bearer_token` | All four work; no client's value and no management token is found | 13 | SC |
| f-014-AT-22 | A demo user signed in | Send a team email to two other addresses with a copy and a blind copy; try to change the sign-in address | One email, to the user's proved address alone, from `{product}@demo.mybizz.live`, "Demo" in the subject; the change refused `demo_read_only` | 14 | SC |
| f-014-AT-23 | A demo app | Ask for codes and cause emails until one address has had 20 and the app 500 in a day | No further email leaves for that address, then for any; each stopped email is recorded | 14 | SC |
| f-014-AT-24 | A demo app's AWS key | Send from another address of `demo.mybizz.live`, from another identity, and call any other AWS action | All refused | 14 | SC |
| f-014-AT-25 | A demo app | Call Anvil's password reset for a sample user from the browser | No email leaves | 14 | SC |
| f-014-AT-26 | A demo app with an uploaded file | Read the bucket, then run `demo_reset` | The file is in `mybizz-demo-{product}` in Mybizz's account; after the reset only the sample business's files are there, and no nightly copy exists | 15 | IN |

## Links

- **Built from:** [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-014/specification]]](C:/dev/project-library-global/shared-features/shared-f-014/specification.md).
- **Topics:** testing; marketing.
