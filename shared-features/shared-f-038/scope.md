---
title: "shared-f-038-scope"
updated: "2026-12-28"
doc-id: "mb-e2fa928f"
type: feature
tags: ["website pages", "payments"]
aliases: ["mb-e2fa928f"]
---
# shared-f-038 — Scope

## Purpose

Holds what the client sells besides services and packages: physical goods and digital items, each with the options and variants the customer chooses from, priced, taxed and shown on the client's website, so one catalogue serves online sales, counter sales and posted orders.

## Parts

- .1 Products, options and variants
- .2 Categories and collections
- .3 Product pages
- .4 Import and export

## Rules

1. A product is `physical` or `digital`; Mybizz-Ecom adds `gift_card` for its gift cards. Each product has up to 3 options (such as Size and Colour) and up to 100 variants, one per combination of option values; a product with no options has one variant.
2. The variant is what is priced, stocked and bought: its own SKU and barcode (each unique when set), price, weight and dimensions, images and status.
3. A price is entered in the system currency, excluding tax, and shown in the customer's currency and tax display by f-034 and f-033. A reduced price shows a struck-through earlier price only as f-037 allows: the lowest price of the 30 days before the reduction. Every price change is kept in the variant's price history.
4. Every product carries an item type from its kind and a Stripe tax code, defaulting from the item type and changeable to a more specific code (f-033).
5. Products sit in a category tree of up to 3 levels and in any number of hand-picked collections, and carry tags.
6. A product is `draft`, `published` or `archived`. Only a published product with at least one active variant is shown on the website or sold. A product or variant that is on any order is archived, never deleted.
7. Product images come from the media library and count against its image limit (f-029, decision 33). Every image has alternative text.
8. A digital variant delivers one file (f-041) and needs no shipping.
9. A product may be marked made to the customer's specification or sealed for health or hygiene reasons, which sets the customer's cancellation rights (f-037).
10. A product marked not discountable takes no discount of any kind, including a member's plan discount.
11. Each published product, category and collection has its own page on the client's website, with its own web address and search-engine title and description, listed in the sitemap.
12. Products import and export by CSV, with the same checks as the product form.
13. The Owner and Managers manage the catalogue; Admin and Staff view it and sell from it.

## Limits

- No product reviews, bundles or product subscriptions. Stock is f-039, selling and the buy action f-040, collection and downloads f-041, shipping f-042. Mybizz-FDA does not use f-038.

## Depends on

- f-008 backups; f-009 rate limits; f-015 sample data; f-001 roles; f-022 the `product_description` assist; f-027 public pages and sitemap; f-029 media library; f-033 tax codes; f-034 prices; f-037 consumer rights.

## Links

- **Governs:** [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) (one selling module); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 33).
- **Uses:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (backups); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample data); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the product_description assist); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (public pages and sitemap); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md) (media library); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax codes); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (prices); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md) (consumer rights); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-038/tests]]](C:/dev/project-library-global/shared-features/shared-f-038/tests.md).
- **Topics:** website pages; payments.
