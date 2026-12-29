---
title: "shared-f-022-tests"
updated: "2026-12-28"
doc-id: "mb-95fddbc7"
type: test
tags: ["testing", "AI and voice"]
aliases: ["mb-95fddbc7"]
---
# shared-f-022 — Acceptance tests

Shared by every product that uses f-022. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-022-AT-01 | Any product | Run an assist, then read `ai_usage`, the logs and `error_log` | One row with purpose, model and outcome; no prompt or answer is stored anywhere | 1, 18 | SC |
| f-022-AT-02 | A restricted contact | Ask for the customer sentiment summary | Returned `restricted`; nothing about the person reached the AI | 2 | SC |
| f-022-AT-03 | Booking insights on real data | Inspect the request sent | Figures and labels only, no names | 2 | SC |
| f-022-AT-04 | The bio assist on the profile page | Insert the result, then leave without saving | The profile is unchanged | 3 | LG |
| f-022-AT-05 | A platform instance | Search its code, settings and secrets for a Mybizz AI or voice key | None found; calls go to the gateway | 4 | SC |
| f-022-AT-06 | The gateway reports the client's hard limit | Open an assist, then complete a booking and an invoice | The helper says AI is paused until the first of next month; the booking and invoice work | 5 | BR |
| f-022-AT-07 | 25 assists started in one minute | Run them | The gateway holds the rate at 20 a minute; the rest wait and then answer | 5 | IN |
| f-022-AT-08 | The blog editor | Open the helper | It opens over the page with `blog_draft` chosen and lists the other assists | 7, 8 | LG |
| f-022-AT-09 | Two months of real bookings, sample data cleared | Ask for booking insights | It names what is missing and makes no AI call | 9 | BR |
| f-022-AT-10 | Business language German, user language French | Write a service description, then explain the terms | The description is in German; the explanation in French | 10 | LG |
| f-022-AT-11 | A demo user with 20 requests today | Run one more assist | The helper says today's demo AI limit is reached | 11 | BR |
| f-022-AT-12 | A Mybizz-FDA wizard | Enter a wrong key, then a good one | The first test fails with `key_invalid`; the second passes; the key is in the Vault | 12 | IN |
| f-022-AT-13 | Ceiling $10; the month's spend just below it | Draft replies until it is passed | No further AI call is made; each new enquiry waits in the action queue for a team member's reply; one high-priority `ai_ceiling_reached` item; no call went through Mgmt | 13, 14 | BR |
| f-022-AT-14 | A Mybizz-FDA client | Revoke the key at OpenRouter, send an enquiry; then fix the key and run the key test | The 401 starts the fallback with one `ai_error` item; the enquiry waits for a team member; after the successful test the next enquiry is drafted by the AI | 14 | BR |
| f-022-AT-15 | A Mybizz-FDA client | Inspect an OpenRouter request | It carries `data_collection` `deny` and zero data retention | 12 | SC |
| f-022-AT-16 | A month with calls | Open the usage page | Calls by purpose, model and outcome, the spend and the ceiling | 15 | LG |
| f-022-AT-17 | Sample data present | Ask the webchat about services, and run the team's FAQ assist | The webchat answer holds no sample row; the FAQ assist may use them | 16 | DM |
| f-022-AT-18 | The provider returns an error | Run an assist | A plain message; the form's text is untouched; `error_log` and the day's `ai_outcomes` record it | 17 | IN |
| f-022-AT-19 | `ai_usage` rows 91 days old | Run the nightly run | They are gone | 18 | DM |
| f-022-AT-20 | Mybizz-FDA | Open the helper on the business profile | It opens over the page with `bio` chosen; the menu holds four assists; the call goes to OpenRouter, none to Mgmt | 19, 20, 21 | LG |
| f-022-AT-21 | An invoice page | Open the menu, choose Blog post drafts | It runs and offers copy only | 20 | LG |
| f-022-AT-22 | A new invoice | Open the helper | The invoice message generator is chosen | 21 | LG |
| f-022-AT-23 | Any result | Tap copy | The text is on the clipboard | 22 | LG |
| f-022-AT-24 | A field that holds text | Edit a result; append it; replace with it; cancel another | The field holds both texts; then only the result; then is unchanged | 23 | LG |
| f-022-AT-25 | The business profile | Run the bio/profile writer | A text from the profile, in the business language | 24 | LG |
| f-022-AT-26 | A service; in Mybizz-Subs also a plan | Run the service description generator on each | A description of each | 25 | LG |
| f-022-AT-27 | A profile and services | Run the FAQ generator | FAQs saved as drafts, none public | 26 | BR |
| f-022-AT-28 | A quote of three lines | Run the quote generator; then feed an answer with a changed price | Text only, prices unchanged; the changed price returns `invalid_output` | 27 | BR |
| f-022-AT-29 | The blog editor | Give a subject and three points | A draft covering the three points | 28 | LG |
| f-022-AT-30 | An open conversation; then Mybizz-FDA | Ask for a reply; look for the assist in Mybizz-FDA | A reply to that conversation; the assist is absent | 29 | LG |
| f-022-AT-31 | An unpaid invoice | Ask for a warm reminder | A message with the right amount and date; the invoice is unchanged | 30 | BR |
| f-022-AT-32 | A clause | Ask for an explanation | Plain words and the no-legal-advice line; the clause is unchanged | 31 | LG |
| f-022-AT-33 | A customer with four months of messages, some complaints | Ask for the sentiment summary; inspect the request and the database | A standing, reasons, recent change and what needs care; no name, email address or telephone number in the request; nothing stored | 32 | SC |
| f-022-AT-34 | A customer with no stored message | Ask for the sentiment summary | It names what is missing and makes no AI call | 9, 32 | BR |
| f-022-AT-35 | Four months of bookings | Ask for booking insights | Peak times and most and least booked services, matching the figures | 33 | BR |
| f-022-AT-36 | Four months of bookings with empty Tuesday mornings | Ask for availability insights | Tuesday mornings are named; working hours are unchanged | 34 | BR |
| f-022-AT-37 | Edit mode, a Manager; then an Admin | Run write, shorter, warmer, more professional and translate; leave without saving; try as Admin | Five results, the facts kept in the rewrites; nothing published; Admin is refused with `not_allowed` | 35, 36, 37, 38 | SC |
| f-022-AT-38 | Onboarding with a complete profile and one text already written by the client | Run first website text | Unpublished texts on the four pages; the client's own text is unchanged | 39 | BR |
| f-022-AT-39 | A post published for the first time | Open Share, edit one caption, regenerate another | One caption per platform; both changes are kept | 40 | LG |
| f-022-AT-40 | An AI call and a voice call | Read `ai_usage` and the gateway's figures | One row each in the instance without cost; the cost at the gateway | 41 | IN |
| f-022-AT-41 | Spend just below the warning figure | Pass it | One email to each Owner with the figure and the limit; AI keeps working | 42 | IN |
| f-022-AT-42 | The hard limit reached | Tap the microphone; read a result aloud | Typing is offered; the device's own voice reads it | 43 | BR |
| f-022-AT-43 | 21 requests in one minute | Watch the last | It shows that it is waiting, then answers | 44 | IN |
| f-022-AT-44 | A platform instance | Run an assist, then search the gateway's tables and logs for its words | Counts and cost only; no word of the request or the answer | 6 | SC |
| f-022-AT-45 | A product with a title, two sizes and a note | Run the product description generator | A description that names only what the record and the note hold; the price is unchanged | 45 | LG |
| f-022-AT-46 | A contact "Zoe Quillfeather" of the company "Quillfeather Ltd", with an email address and a telephone number | Run the email reply, invoice message and quote text assists and record what the AI layer sends | No request holds the name, email address, telephone number or company; each text shown holds the name | 2 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md).
- **Topics:** testing; AI and voice.
