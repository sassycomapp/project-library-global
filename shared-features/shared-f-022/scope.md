---
title: "shared-f-022-scope"
updated: "2026-12-18"
doc-id: "mb-f083cc65"
---
# shared-f-022 — Scope

## Purpose

One AI layer serves every product. In the platform applications it gives every page a helper that writes and explains for the team, on Mybizz's keys at no extra cost; in Mybizz-FDA it drafts replies on the client's own key, within a budget the client sets. No product's core work depends on the AI: every screen works without it.

## Parts

| Part | Name | Rules |
|---|---|---|
| f-022.1 | AI layer and assists on Mybizz's keys | 4 to 11 |
| f-022.2 | AI on the client's own OpenRouter key, with a monthly spending ceiling | 12 to 15 |

Rules 1 to 3 and 16 to 18 apply to both parts.

## Rules

1. Every AI call in every product goes through one AI layer in the application code, which records each call's purpose, model and outcome.
2. AI processes a person's records only when the person is not restricted (f-009), and receives only the fields the task needs; an assist that analyses figures receives figures and labels, never a person's name.
3. Nothing the AI writes is saved, sent or published without a user's action, except replies the approval mode allows (f-049).

### f-022.1 On Mybizz's keys

4. Every AI call on Mybizz's keys, and every speech-to-text and Polly voice call in every product (f-023, f-045), goes through Mgmt's AI and voice gateway (`mb-5-mgmt` f-079); no Mybizz AI or voice key is held in a client instance.
5. Mgmt counts each client's AI and voice spend at the gateway, holds the request rate to 20 a minute, and stops the calls at the fair-use hard limit (`adr-fair-use-limits`, `mb-5-mgmt` f-075, f-079); the instance then shows that AI is paused until the next month, and every screen keeps working without it.
6. The gateway passes each request to the provider and returns the result without storing or logging its content; Mybizz's providers keep no copy (zero data retention).
7. The AI helper is one button on every page where an assist applies. It opens a floating panel over the page, with the assist that fits the page already chosen; the result can be edited, copied, inserted or discarded.
8. Each feature registers its own assists. The assists are: profile and bio writer, service description, FAQ, quote text, blog draft, email reply suggestion, invoice message, plain-language explanation of terms, contact summary, booking insights, website text and social captions; each product offers those of the features it has.
9. An assist that needs history (contact summary, booking insights) works on the sample data from the first day and on the client's own data once it has three months of it; on thinner data it says what is missing instead of guessing.
10. Text written for the business's customers is in the business language; explanations for the user are in the user's language (f-006).
11. In demo mode each demo user has 20 AI requests a day, within each demo app's daily cap in the gateway (f-014).

### f-022.2 On the client's own key

12. A Mybizz-FDA client brings its own OpenRouter key, held in the Vault (f-002) and tested in the wizard (f-003); these calls never pass through Mgmt, and every call asks OpenRouter for providers that collect no data and keep none (zero data retention).
13. The Owner chooses a preset, Fast, Balanced (default) or Premium, which Mybizz maps to models at each release.
14. The Owner sets a monthly spending ceiling in US dollars, as OpenRouter bills. Each call's cost is read from OpenRouter and added to the month's total. At the ceiling, and when the key fails, the credit runs out or the AI keeps failing, no AI call is made: each enquiry waits in the action queue for a team member to write and send the reply, and a high-priority item says why (f-049).
15. A usage page shows each month's calls by purpose, model, outcome and estimated spend.

### Both parts

16. AI answers to visitors and customers leave out sample rows outside demo mode; the team's own assists may use them (f-015).
17. A failed AI call shows that the AI could not answer, leaves the user's work untouched, and is recorded with its reason; the dashboard shows successes and failures (f-005).
18. The calls of the AI layer are counted per day, never with their content.

## Limits

- Voice (speaking and listening) is f-023's and f-045's; the gateway itself is `mb-5-mgmt` f-079's; replies at the front desk are f-048's and f-049's.

## Depends on

- f-002 the Vault; f-003 the key test; f-004 Settings → AI; f-005 the dashboard; f-006 languages; f-009 restriction; f-014 demo mode; f-015 sample rows; f-049 approval modes and the action queue; `mb-5-mgmt` f-075 and f-079.
