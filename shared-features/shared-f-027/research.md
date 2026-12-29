---
title: "shared-f-027-research"
updated: "2026-12-28"
doc-id: "mb-10c60ba6"
type: feature
tags: ["website pages", "outside services"]
aliases: ["mb-10c60ba6"]
---
# Mybizz Website Provider Research

What the public documentation of Cloudflare and Google Maps states about the points that [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) and [[[default:shared-features/shared-f-027/specification]]](C:/dev/project-library-global/shared-features/shared-f-027/specification.md) rely on. Research date: 2026-12-24.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Adding a domain | In a full setup the domain's nameservers are changed at its registrar. The quick scan imports existing records but is not guaranteed to find them all | https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/ ; https://developers.cloudflare.com/dns/zone-setups/reference/dns-quick-scan/ | Yes |
| Cloudflare cookies | Cloudflare sets `__cf_bm` with its bot features, `cf_clearance` after a challenge and `_cfuvid` with a rate limiting option. Whether a public R2 custom domain without those features sets a cookie is not stated | https://developers.cloudflare.com/fundamentals/reference/policies-compliances/cloudflare-cookies/ ; https://developers.cloudflare.com/r2/buckets/public-buckets/ | No: `media.mybizz.live` is not set up; its cookies are read once it is |
| Google Maps embed | The Maps Embed API is free without limit and needs an API key. The map frame copied from Google Maps' share window needs no key: Google's guidelines say embedding it needs no permission and attribution to Google must show, which web embeds do by themselves; the Maps Additional Terms apply | https://developers.google.com/maps/documentation/embed/usage-and-billing ; https://about.google/brand-resource-center/products-and-services/geo-guidelines/ ; https://maps.google.com/help/terms_maps/ | Yes |
| Google cookies | Google's cookie page describes its cookies and does not mention embedded maps | https://policies.google.com/technologies/cookies | Yes |

## 2. Design consequences

- The quick scan can miss records, so a client moving a domain to Cloudflare compares them before changing the nameservers.
- The map is the frame the client copies from Google Maps; it needs no key, and the page leaves Google's attribution on the map visible.

## 3. To confirm in the Cloudflare account

1. The cookies an instance's public page sets before any choice.
2. A pasted Google Maps frame shows its map after consent.

## Links

- **Topics:** website pages; outside services.
