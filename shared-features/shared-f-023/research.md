---
title: "shared-f-023-research"
updated: "2026-12-28"
doc-id: "mb-127de189"
type: feature
tags: ["AI and voice", "outside services"]
aliases: ["mb-127de189"]
---
# Mybizz Voice Provider Research

What the public documentation of Groq and Amazon Polly states about the points that [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) and [[[default:shared-features/shared-f-023/specification]]](C:/dev/project-library-global/shared-features/shared-f-023/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Whisper models | `whisper-large-v3` and `whisper-large-v3-turbo` are production models | https://console.groq.com/docs/models | Yes |
| Audio accepted | flac, mp3, mp4, mpeg, mpga, m4a, ogg, wav and webm; 25 MB on the free tier, 100 MB on the developer tier; each request is billed as at least 10 seconds | https://console.groq.com/docs/speech-to-text | Yes |
| Languages | The models are multilingual and `language` is optional. The page states neither how a language is detected when none is set nor a list naming the five languages | https://console.groq.com/docs/speech-to-text | No: test one recording in each language |
| Prices | About £0.083 an audio hour for `whisper-large-v3` and £0.03 for turbo | https://groq.com/pricing | Yes |
| Rate limits | The rate-limits page gives 10 requests a minute and 100 a day; the models page gives the developer plan 300 to 400 requests a minute | https://console.groq.com/docs/rate-limits ; https://console.groq.com/docs/models | No: read them in the console |
| Data kept | Audio is not retained by default; logs for troubleshooting or abuse are kept up to 30 days. Every customer may switch on Zero Data Retention in Data Controls. Data is processed in the United States | https://console.groq.com/docs/your-data | Yes |
| Spend limit | Available on paid plans, set in US dollars | https://console.groq.com/docs/spend-limits | Yes |
| Voices | Amy, Léa, Vicki, Lucia and Bianca are neural voices, offered in `eu-west-1` | https://docs.aws.amazon.com/polly/latest/dg/available-voices.html ; https://docs.aws.amazon.com/polly/latest/dg/neural-voices.html | Yes |
| Limits | 3,000 billed characters a request; neural voices 8 requests a second, 10 in a burst | https://docs.aws.amazon.com/polly/latest/dg/limits.html | Yes |
| Price | Neural voices about £12 per million characters; 1 million a month free for the first 12 months | https://aws.amazon.com/polly/pricing/ | Yes |
| Text kept | Amazon "may store and use text inputs" solely to provide and maintain the service and to improve it, and stores such content encrypted. An AI services opt-out policy stops use for improvement and deletes copies held for that purpose, not content held to provide the service | https://aws.amazon.com/polly/faqs/ ; https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html | Yes |

## 2. Design consequences

- Mybizz's Groq account is on a paid plan, with Zero Data Retention switched on and its spend limit set in US dollars.
- A recording shorter than 10 seconds costs as 10 seconds.
- An answer over 3,000 characters is spoken by the device's voice (specification 1.2 step 4).
- Amazon Polly holds the text only to provide the speech, and the opt-out policy stops its use for improvement (scope rule 12, specification 5).

## 3. To confirm in the Groq and AWS accounts

1. One short recording in each of the five languages is turned into text correctly.
2. The account's rate limits in the Groq console.
3. Each default voice answers in `eu-west-1`.

## Links

- **Topics:** AI and voice; outside services.
