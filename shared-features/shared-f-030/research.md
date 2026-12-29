---
title: "shared-f-030-research"
updated: "2026-12-28"
doc-id: "mb-fc8d8f9d"
type: feature
tags: ["outside services", "website pages"]
aliases: ["mb-fc8d8f9d"]
---
# Mybizz Sharing Provider Research

What the public documentation of the share windows states about the points that [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) and [[[default:shared-features/shared-f-030/specification]]](C:/dev/project-library-global/shared-features/shared-f-030/specification.md) rely on. Research date: 2026-12-24.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| WhatsApp share address | `https://wa.me/?text=` opens WhatsApp with the text filled in | https://faq.whatsapp.com/5913398998672934 | Yes |
| Facebook share address | Meta documents its share dialog, which needs an app id; `sharer/sharer.php` is not in its documentation | https://developers.facebook.com/docs/sharing/reference/share-dialog | No: confirm in a browser at build |
| LinkedIn share address | LinkedIn's developer pages do not document `sharing/share-offsite` | https://learn.microsoft.com/en-us/linkedin/consumer/integrations/self-serve/plugins/share-plugin | No: confirm in a browser at build |
| Instagram | No web address composes a feed post; sharing is from a phone app | https://developers.facebook.com/docs/instagram-platform/sharing-to-feed | Yes |
| Device share menu | `navigator.share` cannot share files in every browser; `navigator.canShare` tells whether it can | https://developer.mozilla.org/en-US/docs/Web/API/Navigator/share | Yes |

## 2. Design consequences

- f-030 sends no email, so it relies on no Amazon SES fact.
- Where `navigator.canShare` refuses the image, Instagram behaves as on a computer (specification 1.3 step 2).
- Facebook and LinkedIn addresses are tried in a browser before release.

## 3. To confirm in a browser

1. The Facebook and LinkedIn addresses open a share window showing the post's preview.
2. The device share menu takes the image and caption on an Android phone and an iPhone.

## Links

- **Topics:** outside services; website pages.
