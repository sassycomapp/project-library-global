---
title: "shared-f-026-tests"
updated: "2026-12-28"
doc-id: "mb-a0108ea2"
type: test
tags: ["testing", "personal data and law"]
aliases: ["mb-a0108ea2"]
---
# shared-f-026 — Acceptance tests

Shared by every product that uses f-026. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-026-AT-01 | A new instance with no policy | Finish onboarding and go live | Go-live is allowed; the footer shows no policy link | 1, 7 | BR |
| f-026-AT-02 | — | Create a Privacy Policy, add three suggestions and one own clause | The suggestions are copied with the business name filled in; the own clause is kept | 2, 3 | LG |
| f-026-AT-03 | A policy with a clause copied from a suggestion | A release changes that suggestion | The client's clause is unchanged | 4 | BR |
| f-026-AT-04 | Business language German | Open the suggestions | They show in German | 4, 17 | LG |
| f-026-AT-05 | Maps switched on; a Cookie Policy without a maps clause | Open the editor | The maps suggestion is offered at the top; the client may leave it | 5 | LG |
| f-026-AT-06 | A published policy | Edit a clause, then publish | The page changes only after publishing; the version rises by one; `legal/{slug}/v{n}.html` holds the new text; the old copy is unchanged | 6 | LG |
| f-026-AT-07 | R2 unreachable | Publish | Refused with `storage_failed`; the version and page are unchanged | 6 | IN |
| f-026-AT-08 | A published and an unpublished policy | Open the public site | Only the published one is linked and has a page | 7 | LG |
| f-026-AT-09 | Onboarding | The Owner switches on the acknowledgement; then calls it again | Both acknowledgements recorded once with the time, audited and pushed to Mgmt; the second call is refused | 8 | SC |
| f-026-AT-10 | A Manager in onboarding | Try to acknowledge | Refused | 8 | SC |
| f-026-AT-11 | Terms and Privacy Policy published | Book without ticking; then tick and book | The first is refused; the second writes two `accepted` rows with the published versions and the contact | 9 | LG |
| f-026-AT-12 | Neither published | Book | No box shows; no row is written | 9 | BR |
| f-026-AT-13 | A Customer who accepted version 2 of the Terms; version 3 published | Sign in to the portal | The box asks for acceptance before anything else | 10 | LG |
| f-026-AT-14 | Privacy Policy published | Send the enquiry form | The link shows beside the button; one `shown` row is written | 11 | LG |
| f-026-AT-15 | A contact with acceptance records | Erase the contact (f-009) | The acceptance records stay for their 7 years | 12 | SC |
| f-026-AT-16 | A first visit | Open a public page | The banner shows; no embedded-content cookie is set; the maps placeholder shows | 13, 14 | SC |
| f-026-AT-17 | — | Refuse all; click Load on one video | No embedded cookie until Load; the video loads for that page view; `refused` and `item:youtube` rows have no contact and no IP | 12, 14 | SC |
| f-026-AT-18 | — | Close the banner without choosing | Nothing optional is set; the banner shows again on the next page | 13 | SC |
| f-026-AT-19 | A visitor who accepted | Publish a new Cookie Policy version | The banner shows again on the next visit | 15 | LG |
| f-026-AT-20 | Cookie settings | Open it | The banner and the consent number show | 15 | LG |
| f-026-AT-21 | Consent rows aged 31 days | The nightly task runs | The rows are in `consents/{policy_key}/{year}/{month}/`; cookie files older than 2 years and others older than 7 years are deleted | 12 | IN |
| f-026-AT-22 | A help video | Play it and inspect the cookies | `media.mybizz.live` sets no cookie | 16 | SC |
| f-026-AT-23 | A clause holding `<script>` | Publish and open the page | It shows as text | 6 | SC |
| f-026-AT-24 | A product feature registered a standard policy | Open Settings → Legal pages | The policy is listed by its name in the user's language among those not made yet | 2 | LG |
| f-026-AT-25 | A published policy filled from a registered value | Change the value; the alert run follows | One `policy_values_changed` alert; publishing again clears it | 4 | DM |

## Links

- **Built from:** [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-026/specification]]](C:/dev/project-library-global/shared-features/shared-f-026/specification.md).
- **Topics:** testing; personal data and law.
