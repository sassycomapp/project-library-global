---
title: "shared-f-038-schema"
updated: "2026-12-28"
doc-id: "mb-20be3f2f"
type: feature
tags: ["database", "website pages"]
aliases: ["mb-20be3f2f"]
---
# shared-f-038 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `products`
What the shop sells (f-038). A product has one or more variants; the variant is what is priced, stocked and bought.

| Column | Type | Notes |
|---|---|---|
| `title` | string | |
| `handle` | string | Unique; the web address of the product page (`/shop/{handle}`) |
| `subtitle` | string | |
| `description` | string | Rich text |
| `kind` | string | `physical` / `digital`; `gift_card` in Mybizz-Ecom |
| `item_type` | string | From `kind`: `physical` / `digital` (f-033); `gift_card` in Mybizz-Ecom |
| `status` | string | `draft` / `published` / `archived` |
| `brand` | string | Shown on the product page and in product feeds |
| `condition` | string | `new` / `used` / `refurbished`; shown in product feeds |
| `google_product_category` | string | Google's product category, for Mybizz-Ecom's product feeds |
| `in_product_feeds` | bool | Mybizz-Ecom: True lists the product in every enabled product feed |
| `category_ids` | links → product_categories | |
| `tags` | simpleObject | List of tags, used for search and discount rules |
| `thumbnail_id` | link → product_images | The image shown in listings |
| `tax_code` | string | The Stripe tax code of the product; required; defaults from `item_type` (f-033) |
| `discountable` | bool | False: no discount applies to this product, including a member's plan discount |
| `made_to_specification` | bool | Made to the customer's specification or personalised (f-037) |
| `hygiene_sealed` | bool | Sealed for health or hygiene reasons (f-037) |
| `hs_code` | string | Harmonised System code, for parcels across customs territories (f-042) |
| `country_of_origin` | string | ISO 3166-1 alpha-2; for customs (f-042) |
| `seo_title` | string | |
| `seo_description` | string | |
| `featured` | bool | Shown in the storefront's featured section |
| `sort_order` | number | Order in listings where no other sort is chosen |
| `published_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `product_options`
The choices a product offers, such as Size or Colour (f-038). At most 3 per product.

| Column | Type | Notes |
|---|---|---|
| `product_id` | link → products | |
| `title` | string | e.g. `Size` |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `product_option_values`
The values of one option, such as Small, Medium and Large (f-038).

| Column | Type | Notes |
|---|---|---|
| `option_id` | link → product_options | |
| `value` | string | e.g. `Medium` |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `product_variants`
One buyable version of a product: one value for each of the product's options (f-038; stock f-039). At most 100 per product.

| Column | Type | Notes |
|---|---|---|
| `product_id` | link → products | |
| `title` | string | e.g. `Medium / Blue`; for a product with no options, the product title |
| `option_value_ids` | links → product_option_values | One value per option of the product |
| `sku` | string | Unique when set |
| `barcode` | string | EAN, UPC or other; unique when set |
| `price` | number | The base price, in minor units of the system currency, excluding tax; shown through f-034 `price_in` |
| `compare_at_price` | number | Optional; the client's request to show the variant as reduced. The earlier price shown is computed by f-037 `reference_price` and never exceeds this figure |
| `manage_stock` | bool | True: stock is counted. False: always available (made to order, services, digital) |
| `allow_backorder` | bool | True: may be sold when no stock is available |
| `low_stock_threshold` | number | Optional; overrides `selling_settings.low_stock_threshold` |
| `requires_shipping` | bool | False for a digital variant |
| `weight_grams` | number | Used by weight-based shipping options |
| `length_mm` | number | |
| `width_mm` | number | |
| `height_mm` | number | |
| `download_file_id` | link → files | For a digital variant: the file delivered (f-041) |
| `image_ids` | links → product_images | Images shown when this variant is chosen |
| `status` | string | `active` / `archived` |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `product_images`
Images of a product (f-038).

| Column | Type | Notes |
|---|---|---|
| `product_id` | link → products | |
| `file_id` | link → files | A media library image (f-029, decision 33) |
| `alt_text` | string | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `product_categories`
The shop's category tree, such as Clothing > Women > Dresses (f-038).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `handle` | string | Unique; the web address of the category page (`/shop/c/{handle}`) |
| `description` | string | |
| `parent_id` | link → product_categories | Empty for a top-level category; at most 3 levels |
| `image_id` | link → files | A media library image (f-029) |
| `is_active` | bool | Inactive categories are hidden from the storefront |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `product_collections`
A hand-picked group of products shown together, such as Summer Edit or Gift Ideas (f-038).

| Column | Type | Notes |
|---|---|---|
| `title` | string | |
| `handle` | string | Unique; the web address of the collection page (`/shop/collection/{handle}`) |
| `description` | string | |
| `image_id` | link → files | A media library image (f-029) |
| `is_active` | bool | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `product_collection_items`
A product's place in a collection (f-038).

| Column | Type | Notes |
|---|---|---|
| `collection_id` | link → product_collections | |
| `product_id` | link → products | One row per collection and product |
| `sort_order` | number | Order within the collection |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## `variant_price_history`
Every price a variant has had (f-038), read by f-037 for reference prices. Kept for the life of the variant.

| Column | Type | Notes |
|---|---|---|
| `variant_id` | link → product_variants | |
| `price` | number | Minor units of the system currency, excluding tax |
| `valid_from` | datetime | |
| `valid_to` | datetime | Empty for the current price |
| `created_at` | datetime | |
| `updated_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md).
- **Built from:** [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md).
- **Topics:** database; website pages.
