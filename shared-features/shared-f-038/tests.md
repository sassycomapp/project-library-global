---
title: "shared-f-038-tests"
updated: "2026-12-28"
doc-id: "mb-49fb5fe6"
type: test
tags: ["website pages", "testing"]
aliases: ["mb-49fb5fe6"]
---
# shared-f-038 — Acceptance tests

Shared by every product that uses f-038. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-038-AT-01 | A product with Size (3 values) and Colour (2) | Generate variants | 6 variants, each with one value per option | 1 | LG |
| f-038-AT-02 | A product with 3 options | Add a fourth; add values to reach 101 combinations | `too_many_options`; `too_many_variants` | 1 | BR |
| f-038-AT-03 | A product with no options | Save | One variant with the product title | 1 | LG |
| f-038-AT-04 | Two active variants | Give both the same SKU | Refused per field; nothing saved | 2 | BR |
| f-038-AT-05 | A variant priced 10.00 in GBP; a visitor in France | Open the product page | The euro price with French VAT shown, from `price_in` | 3 | IN |
| f-038-AT-06 | Price 12.00 for 40 days, compare-at 12.00, then price 10.00 | Open the page | 12.00 struck through beside 10.00 | 3 | LG |
| f-038-AT-07 | Price 10.00, raised to 15.00 for 5 days, then 12.00 with compare-at 15.00 | An EU visitor opens the page | 10.00 is the 30-day low and below 12.00, so no earlier price is shown | 3 | BR |
| f-038-AT-08 | Three price changes | Read the history | Four rows; only the last open | 3 | DM |
| f-038-AT-09 | A new digital product | Open the form | Item type `digital`, tax code `txcd_10000000`; a specific code can be chosen | 4 | IN |
| f-038-AT-10 | Categories three levels deep | Add a fourth level | Refused | 5 | BR |
| f-038-AT-11 | A product in two collections | Open each collection | Shown in each, in the collection's order | 5 | LG |
| f-038-AT-12 | A draft product | Publish with no active variant; then with one and a thumbnail | First refused; then published and in the sitemap | 6 | BR |
| f-038-AT-13 | A product on an order | Delete | `on_orders`; archive succeeds and hides it from sale | 6 | DM |
| f-038-AT-14 | A product image | Delete it from the media library | `in_use` | 7 | DM |
| f-038-AT-15 | The image limit reached | Add a new image to a product | `image_limit` | 7 | BR |
| f-038-AT-16 | A digital variant | Save | No shipping, no weight required | 8 | LG |
| f-038-AT-17 | A product marked `hygiene_sealed` | A UK consumer buys | f-037 records the hygiene exception | 9 | IN |
| f-038-AT-18 | A product not discountable; a member with a plan discount | Order it | No discount applied | 10 | BR |
| f-038-AT-19 | A published product | Fetch its page | SEO title, description and `Product` structured data with price and availability | 11 | IN |
| f-038-AT-20 | An archived product | Fetch its address | `not_found`; not in the sitemap | 11 | LG |
| f-038-AT-21 | An export | Open the CSV | One row per variant; a title starting `=` is exported as `'=` | 12 | SC |
| f-038-AT-22 | A CSV with one bad row in 200 | Import | Nothing saved; the error listed by row and column | 12 | DM |
| f-038-AT-23 | 11 imports in an hour | Import | `rate_limited` | 12 | SC |
| f-038-AT-24 | A Staff member | Save a product | Refused; listing allowed | 13 | SC |
| f-038-AT-25 | A description with a `<script>` tag | Save and view | The script removed; text shown | 13 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md); [[[default:shared-features/shared-f-038/specification]]](C:/dev/project-library-global/shared-features/shared-f-038/specification.md).
- **Topics:** website pages; testing.
