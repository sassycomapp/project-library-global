---
title: "shared-f-022-tests"
updated: "2026-12-22"
doc-id: "mb-95fddbc7"
---
# shared-f-022 — Acceptance tests

Shared by every product that uses f-022. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-022-AT-01 | Any product | Run an assist, then read `ai_usage`, the logs and `error_log` | One row with purpose, model and outcome; no prompt or answer is stored anywhere | 1, 18 | SC |
| f-022-AT-02 | A restricted contact | Ask for the contact summary | Returned `restricted`; nothing about the person reached the AI | 2 | SC |
| f-022-AT-03 | Booking insights on real data | Inspect the request sent | Figures and labels only, no names | 2 | SC |
| f-022-AT-04 | The bio assist on the profile page | Insert the result, then leave without saving | The profile is unchanged | 3 | LG |
| f-022-AT-05 | A platform instance | Search its code, settings and secrets for a Mybizz AI or voice key | None found; calls go to the gateway | 4 | SC |
| f-022-AT-06 | The gateway reports the client's hard limit | Open an assist, then complete a booking and an invoice | The helper says AI is paused until the first of next month; the booking and invoice work | 5 | BR |
| f-022-AT-07 | 25 assists started in one minute | Run them | The gateway holds the rate at 20 a minute; the rest wait and then answer | 5 | IN |
| f-022-AT-08 | The blog editor | Open the helper | It opens over the page with `blog_draft` chosen and lists the page's other assists | 7, 8 | LG |
| f-022-AT-09 | Two months of real bookings, sample data cleared | Ask for booking insights | It names what is missing and makes no AI call | 9 | BR |
| f-022-AT-10 | Business language German, user language French | Write a service description, then explain the terms | The description is in German; the explanation in French | 10 | LG |
| f-022-AT-11 | A demo user with 20 requests today | Run one more assist | The helper says today's demo AI limit is reached | 11 | BR |
| f-022-AT-12 | A Mybizz-FDA wizard | Enter a wrong key, then a good one | The first test fails with `key_invalid`; the second passes; the key is in the Vault | 12 | IN |
| f-022-AT-13 | Ceiling £10 equivalent; the month's spend just below it | Draft replies until it is passed | No further AI call is made; each new enquiry waits in the action queue for a team member's reply; one high-priority `ai_ceiling_reached` item; no call went through Mgmt | 13, 14 | BR |
| f-022-AT-14 | A Mybizz-FDA client | Revoke the key at OpenRouter, send an enquiry; then fix the key and run the key test | The 401 starts the fallback with one `ai_error` item; the enquiry waits for a team member; after the successful test the next enquiry is drafted by the AI | 14 | BR |
| f-022-AT-15 | A Mybizz-FDA client | Inspect an OpenRouter request | It carries `data_collection` `deny` and zero data retention | 12 | SC |
| f-022-AT-16 | A month with calls | Open the usage page | Calls by purpose, model and outcome, the spend and the ceiling | 15 | LG |
| f-022-AT-17 | Sample data present | Ask the webchat about services, and run the team's FAQ assist | The webchat answer holds no sample row; the FAQ assist may use them | 16 | DM |
| f-022-AT-18 | The provider returns an error | Run an assist | A plain message; the form's text is untouched; `error_log` and the day's `ai_outcomes` record it | 17 | IN |
| f-022-AT-19 | `ai_usage` rows 91 days old | Run the nightly run | They are gone | 18 | DM |
| f-022-AT-20 | An AI request with a marked phrase | Search the instance's and Mgmt's tables and logs | The phrase is nowhere | 6 | SC |
