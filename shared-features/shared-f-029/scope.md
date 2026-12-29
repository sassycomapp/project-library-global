---
title: "shared-f-029-scope"
updated: "2026-12-28"
doc-id: "mb-cb80d6df"
type: feature
tags: ["media", "website pages"]
aliases: ["mb-cb80d6df"]
---
# shared-f-029 — Scope

## Purpose

Shows the client's images, video and audio on the website, landing pages and blog, the same way everywhere: a media library of web-ready images, one video and audio player for addresses on the usual hosts, galleries, carousels and a gentle parallax hero.

## Rules

1. The media library holds the website's images only. The client keeps the originals in its own storage and uploads an image when the website needs it (decision 33).
2. An upload is a JPEG, PNG or WebP of up to 20 MB and at most 50 megapixels. The instance stores one web copy, at most 2,000 pixels on the long side, and one thumbnail, both with every embedded detail removed (camera, date and location). The original is not kept. SVG and other formats are refused.
3. Each client has an image limit by plan: 500 images on Mybizz-CS and Mybizz-Subs, 1,000 on Mybizz-Ecom, 3,000 on the Enterprise plan (decision 33, [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md)). At 80% the Owner is told; at the limit an upload is refused with a message to delete unused images or take Enterprise. Nothing already stored is ever removed by the limit.
4. Media library images are not copied to the client's Cloudflare storage, neither in the nightly copies nor in the exit export (f-008); the database's own backups hold them. After a rebuild from the nightly copies the library's images are missing: each placed image shows a neutral placeholder on the public pages with its alternative text kept, the library lists the missing images with where each was used, and the Owner uploads them again from the originals.
5. Every image placed on a page carries alternative text, or is marked decorative. An image cannot be placed without one of the two.
6. Video and audio are never uploaded. They are shown by address: YouTube, Vimeo or Dailymotion video, Spotify or Apple Podcasts audio, or a direct `https` video or audio file. An address from a host is loaded only after cookie consent (f-026); before that a placeholder names the host with a Load button.
7. An image in use cannot be deleted; the library shows where each image is used.
8. Motion follows WCAG 2.2: a carousel that advances by itself has a pause button, stops for good when the visitor moves it, and never starts under reduced motion; the parallax hero is off under reduced motion; text over an image keeps AA contrast.
9. The Owner and Managers manage the library (decision 19); team members who write blog posts (f-030) or product pages (`mb-4-ecom`) choose and upload images from the same library.

## Limits

- No image editing beyond the automatic resize and crop to the place's shape; no video or audio hosting; no stock image search.

## Depends on

- f-004 business profile; f-008 backups and exit export; f-010 palette and motion; f-013 plan; f-015 sample images; f-026 consent; f-027 edit mode and sections; f-028 and f-030 hosts.

## Links

- **Governs:** [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (image limit by plan); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decisions 19 and 33).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (business profile); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (backups and exit export); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (palette and motion); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (plan); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample images); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (consent); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (edit mode and sections); [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md) (host of the images); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) (host of the images).
- **Tested by:** [[[default:shared-features/shared-f-029/tests]]](C:/dev/project-library-global/shared-features/shared-f-029/tests.md).
- **Topics:** media; website pages.
