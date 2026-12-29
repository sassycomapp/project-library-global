---
title: "shared-f-022-scope"
updated: "2026-12-28"
doc-id: "mb-f083cc65"
type: feature
tags: ["AI and voice", "personal data and law"]
aliases: ["mb-f083cc65"]
---
# shared-f-022 — Scope

## Purpose

One AI layer serves every product. In the platform applications it gives every page a helper that writes and explains for the team, on Mybizz's keys at no extra cost; in Mybizz-FDA it drafts replies and helps the team write the profile, services and FAQs, on the client's own key, within a budget the client sets (decision 47). No product's core work depends on the AI: every screen works without it.

## Parts

| Part | Name | Rules |
|---|---|---|
| f-022.1 | AI on Mybizz's keys | 4 to 11 |
| f-022.2 | AI on the client's own OpenRouter key, with a monthly spending ceiling | 12 to 15 |
| f-022.3 | AI helper | 7, 19 |
| f-022.4 | Assist menu | 20 |
| f-022.5 | Assist preselection | 21 |
| f-022.6 | Copy result | 22 |
| f-022.7 | Insert result | 23 |
| f-022.8 | Bio/profile writer | 24 |
| f-022.9 | Service description generator | 25 |
| f-022.10 | FAQ generator | 26 |
| f-022.11 | Quote generator | 27 |
| f-022.12 | Blog post drafts | 28 |
| f-022.13 | Email response suggestions | 29 |
| f-022.14 | Invoice message generator | 30 |
| f-022.15 | Terms and conditions plain language explainer | 31 |
| f-022.16 | Customer sentiment summary | 9, 32 |
| f-022.17 | Booking insights | 9, 33 |
| f-022.18 | Availability insights | 9, 34 |
| f-022.19 | Website text | 35, 36 |
| f-022.20 | Shorter text | 35, 37 |
| f-022.21 | Warmer text | 35, 37 |
| f-022.22 | Professional text | 35, 37 |
| f-022.23 | Text translation | 35, 38 |
| f-022.24 | First website text | 39 |
| f-022.25 | Social captions | 40 |
| f-022.26 | AI usage records | 18, 41 |
| f-022.27 | AI usage warning | 42 |
| f-022.28 | AI usage limit | 5, 43 |
| f-022.29 | AI rate limit | 5, 44 |
| f-022.30 | Product description generator | 45 |

Which products use each part is in the register. Rules 1 to 3 and 16 to 18 apply to every part.

## Rules

1. Every AI call in every product goes through one AI layer in the application code, which records each call's purpose, model and outcome.
2. AI processes a person's records only when the person is not restricted (f-009), and receives only the fields the task needs; an assist that analyses figures receives figures and labels, never a person's name. The email reply, invoice message and quote text assists send labels in place of the customer's name and contact details.
3. Nothing the AI writes is saved, sent or published without a user's action, except replies the approval mode allows (f-049).

### f-022.1 On Mybizz's keys

4. Every AI call on Mybizz's keys, and every speech-to-text and Polly voice call in every product (f-023, f-045), goes through Mgmt's AI and voice gateway (`mb-5-mgmt` f-079); no Mybizz AI or voice key is held in a client instance.
5. Mgmt counts each client's AI and voice spend at the gateway, holds the request rate to 20 a minute, and stops the calls at the fair-use hard limit (`adr-fair-use-limits`, `mb-5-mgmt` f-075, f-079); the instance then shows that AI is paused until the next month, and every screen keeps working without it.
6. The gateway passes each request to the provider and returns the result without storing or logging its content; Groq keeps no copy (zero data retention), and Amazon Polly holds a text it reads aloud only as f-023 rule 12 states.
7. The AI helper is one button on every page where an assist applies. It opens a floating panel over the page, with the assist that fits the page already chosen; the result can be edited, copied, inserted or discarded.
8. Each feature registers its own assists. The assists are those of f-022.8 to f-022.25 and f-022.30; each product offers those the register gives it.
9. An assist that needs history (customer sentiment summary, booking insights, availability insights) works on the sample data from the first day and on the client's own data once it has three months of it; on thinner data it says what is missing instead of guessing.
10. Text written for the business's customers is in the business language; explanations for the user are in the user's language (f-006).
11. In demo mode each demo user has 20 AI requests a day, within each demo app's daily cap in the gateway (f-014).

### f-022.2 On the client's own key

12. A Mybizz-FDA client brings its own OpenRouter key, held in the Vault (f-002) and tested in the wizard (f-003); these calls never pass through Mgmt, and every call asks OpenRouter for providers that collect no data and keep none (zero data retention).
13. The Owner chooses a preset, Fast, Balanced (default) or Premium, which Mybizz maps to models at each release.
14. The Owner sets a monthly spending ceiling in US dollars, as OpenRouter bills. Each call's cost is read from OpenRouter and added to the month's total. At the ceiling, and when the key fails, the credit runs out or the AI keeps failing, no AI call is made: each enquiry waits in the action queue for a team member to write and send the reply, and a high-priority item says why (f-049).
15. A usage page shows each month's calls by purpose, model, outcome and estimated spend.

### Every part

16. AI answers to visitors and customers leave out sample rows outside demo mode; the team's own assists may use them (f-015).
17. A failed AI call shows that the AI could not answer, leaves the user's work untouched, and is recorded with its reason; the dashboard shows successes and failures (f-005).
18. The calls of the AI layer are counted per day, never with their content.

### The AI helper (f-022.3 to f-022.7)

19. The AI helper serves every product. The floating panel keeps the page underneath visible, so the team member never leaves the page. In Mybizz-FDA it runs on the client's own key: rules 7, 8, 10 and 12 to 15 apply to it.
20. The assist menu lists every assist the product has and the user's role allows. The team member can switch to any of them; an assist that needs a record (a customer, a quote, an invoice) asks for it when the page does not supply it.
21. The assist that fits the page is chosen when the helper opens: the invoice message generator on an invoice, the bio/profile writer on the business profile.
22. One tap copies the result.
23. The team member can edit the result, then insert it, replace the field's text with it, or append it to the field's text. Cancel changes nothing.

### The assists (f-022.8 to f-022.18)

24. The bio/profile writer writes the business's profile text or a person's bio from the profile and a few words from the team member.
25. The service description generator writes the description of a service. In Mybizz-Subs it also writes the description of a membership plan.
26. The FAQ generator writes questions and answers from the profile and services; each result is a draft for approval (f-043).
27. The quote generator writes the text of a quote from its lines, its customer and the team member's notes. It never sets or changes a price.
28. Blog post drafts writes a post from a subject and key points.
29. Email response suggestions writes a reply to the open conversation. Mybizz-FDA does not have it: its front desk drafts the replies (f-048).
30. The invoice message generator writes the message that goes with an invoice, or a polite reminder of an unpaid one, in the tone the team member asks for. It never changes an amount or a date.
31. The terms and conditions plain language explainer explains a clause in plain words. It never changes a clause and says that it is no legal advice.
32. The customer sentiment summary reads the stored messages with one customer and the customer's dealings with the business. It says how the relationship stands (good, mixed, at risk or unclear), why, what has changed lately and what needs care before a meeting or a quote. It needs three months of activity in the application and at least one stored message from that customer. The result is shown to the team member and is never stored or shown to the customer, and no action follows from it automatically.
33. Booking insights says when demand peaks and which services are most and least booked, with advice on the service offering.
34. Availability insights says which open hours stay empty and where more or fewer open hours fit the demand, with advice on scheduling. It never changes working hours.

### Website text and social captions (f-022.19 to f-022.25)

35. In edit mode on a website page, a landing page or a published blog post, the Owner or a Manager selects a text and chooses one of five actions: write, shorter, warmer, more professional, or translate. The result replaces the text when accepted; nothing is published until Save (f-027).
36. Website text writes the selected text from the page and the business profile.
37. Shorter, warmer and more professional rewrite the selected text and keep its facts.
38. Text translation turns the selected text into the business language.
39. First website text writes the first text of the website's pages from the business profile during onboarding, as unpublished text that the Owner edits and saves.
40. Social captions writes one caption per platform on the first publishing of a blog post; each caption can be edited and written again (f-030).

### Usage on Mybizz's keys (f-022.26 to f-022.29)

41. The instance records every AI and voice call with its purpose, model and outcome; Mgmt's gateway counts its cost.
42. When a client's AI and voice spend reaches the warning figure of `adr-fair-use-limits`, Mgmt emails every Owner with the figure and the limit (`mb-5-mgmt` f-075).
43. At the hard limit, AI writing and the natural voice pause until the next month; typing replaces speaking, and the device's own voice reads answers aloud, so every screen keeps working.
44. Requests above 20 a minute wait their turn; none is lost.

### Product descriptions (f-022.30)

45. The product description generator writes the description of a product from its title, options and the team member's notes. It never states a feature, size or material that the product record or the notes do not hold, and never changes a price (decision 49).

## Limits

- Voice (speaking and listening) is f-023's and f-045's; the gateway itself is `mb-5-mgmt` f-079's; replies at the front desk are f-048's and f-049's.

## Depends on

- f-002 the Vault; f-003 the key test; f-004 Settings → AI; f-005 the dashboard; f-006 languages; f-009 restriction; f-014 demo mode; f-015 sample rows; f-049 approval modes and the action queue; `mb-5-mgmt` f-075 and f-079.

## Links

- **Governs:** [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (spend limits and request rate).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the Vault); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the key test); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (Settings, AI tab); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the dashboard); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (languages); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (restriction); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (demo mode); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approval modes and action queue); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (website text saved in the page editor); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) (social captions on blog posts); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-022/tests]]](C:/dev/project-library-global/shared-features/shared-f-022/tests.md).
- **Topics:** AI and voice; personal data and law.
