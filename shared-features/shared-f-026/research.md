---
title: "shared-f-026-research"
updated: "2026-12-28"
doc-id: "mb-2020f49b"
type: feature
tags: ["personal data and law", "outside services"]
aliases: ["mb-2020f49b"]
---
# Mybizz Policies and Consent Provider Research

What the public documentation of Cloudflare and Google Maps states about the points that [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) and [[[default:shared-features/shared-f-026/specification]]](C:/dev/project-library-global/shared-features/shared-f-026/specification.md) rely on. Research date: 2026-12-24. Prices are shown in £ at £0.75 to the US dollar; the provider lists them in US dollars.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Cloudflare cookies | Cloudflare sets `__cf_bm` with its bot features, `cf_clearance` after a challenge and `_cfuvid` with a rate limiting option. Whether a public R2 custom domain without those features sets a cookie is not stated | https://developers.cloudflare.com/fundamentals/reference/policies-compliances/cloudflare-cookies/ ; https://developers.cloudflare.com/r2/buckets/public-buckets/ | No: `media.mybizz.live` is not set up; its cookies are read once it is |
| Signed addresses | A presigned address lasts up to 7 days and works on the S3 API domain, not on a custom domain | https://developers.cloudflare.com/r2/api/s3/presigned-urls/ | Yes |
| R2 free use and prices | Each month 10 GB-month, 1 million Class A and 10 million Class B operations are free, and downloads carry no charge. Above that: about £0.014 per GB-month (£0.011 until 15 March 2027 for earlier subscriptions), £3.38 per million Class A and £0.27 per million Class B | https://developers.cloudflare.com/r2/pricing/ | Yes |
| Google Maps embed | The Maps Embed API is free without limit and needs an API key. The map frame copied from Google Maps' share window needs no key: Google's guidelines say embedding it needs no permission and attribution to Google must show, which web embeds do by themselves; the Maps Additional Terms apply | https://developers.google.com/maps/documentation/embed/usage-and-billing ; https://about.google/brand-resource-center/products-and-services/geo-guidelines/ ; https://maps.google.com/help/terms_maps/ | Yes |
| Google cookies | Google's cookie page describes its cookies and does not mention embedded maps | https://policies.google.com/technologies/cookies | Yes |

## 2. Design consequences

- No Cloudflare bot or rate limiting option is switched on for `media.mybizz.live`.
- A map loads only after consent, which holds whatever cookies Google sets (specification 1.5 step 4).

## 3. To confirm in the Cloudflare account

1. The cookies a help video sets from `media.mybizz.live`.
2. The cookies an instance's public page sets before any choice.

## Links

- **Topics:** personal data and law; outside services.
