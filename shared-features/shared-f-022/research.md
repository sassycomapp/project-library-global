---
title: "shared-f-022-research"
updated: "2026-12-28"
doc-id: "mb-2ed8061c"
type: feature
tags: ["AI and voice", "outside services"]
aliases: ["mb-2ed8061c"]
---
# Mybizz AI Line Provider Research

What the public documentation of OpenRouter states about the points that [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) and [[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| No data kept | `data_collection` `deny` excludes providers that collect data. `zdr` `true` still allows endpoints that keep prompts for abuse prevention unless the account's privacy setting is "ZDR only", which is set for Google and for other models separately; no request parameter does this | https://openrouter.ai/docs/features/zdr ; https://openrouter.ai/docs/features/provider-routing ; https://openrouter.ai/settings/privacy | Yes |
| Cost of a call | `usage.cost` in the answer, and `total_cost` of `GET /api/v1/generation`, are in US dollars; 1 credit is 1 US dollar | https://openrouter.ai/docs/use-cases/usage-accounting ; https://openrouter.ai/docs/api-reference/get-a-generation | Yes |
| Errors | 401: key invalid or expired. 402: negative balance. 403 with `limit_source` `openrouter_key_limit`: the key's own limit is spent (the limits page gives 402 for it). 503: no provider meets the request's requirements | https://openrouter.ai/docs/api-reference/errors ; https://openrouter.ai/docs/api-reference/limits | Yes |
| Credit and account | Buying credit costs 5.5% (at least £0.60). Unused credit may be expired 365 days after purchase. The account holder is 18 or over. A key can be given its own credit limit | https://openrouter.ai/docs/faq ; https://openrouter.ai/terms | Yes |

## 2. Design consequences

- The client sets its OpenRouter account's privacy setting to "ZDR only"; the wizard step says how, and without it a request can reach an endpoint that keeps prompts (specification 1.3 step 1).
- A 403 with `limit_source` `openrouter_key_limit` starts the fallback like a 402 (specification 1.3 step 3).
- Each preset's model has a provider that meets zero data retention, or calls fail with 503.
- The client's ceiling covers the calls' cost, not the fee for buying credit.

## 3. To confirm in the OpenRouter account

1. A request with the setting on is served, and the answer carries its cost.
2. Each preset's model is served under "ZDR only".
3. The status a spent key limit returns.

## Links

- **Topics:** AI and voice; outside services.
