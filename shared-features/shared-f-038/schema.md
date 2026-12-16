---
title: "shared-f-038-schema"
updated: "2026-12-16"
doc-id: "mb-20be3f2f"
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
| `kind` | string | `physical` / `digital` / `gift_card` |
| `status` | string | `draft` / `published` / `archived` |
| `brand` | string | Shown in product feeds |
| `condition` | string | `new` / `used` / `refurbished`; shown in product feeds |
| `google_product_category` | string | Google's product category, for product feeds |
| `in_product_feeds` | bool | True: the product is listed in every enabled product feed |
| `category_ids` | links → product_categories | |
| `collection_id` | link → product_collections | Optional |
| `tags` | simpleObject | List of tags, used for search and discount rules |
| `thumbnail_id` | link → product_images | The image shown in listings |
| `tax_code` | string | The Stripe tax code of the product; required |
| `discountable` | bool | False: no discount applies to this product |
| `seo_title` | string | |
| `seo_description` | string | |
| `featured` | bool | Shown in the storefront's featured section |
| `sort_order` | number | Order in listings where no other sort is chosen |
| `published_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `product_options`
The choices a product offers, such as Size or Colour (f-038).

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
One buyable version of a product: one value for each of the product's options (f-038, f-059, f-039).

| Column | Type | Notes |
|---|---|---|
| `product_id` | link → products | |
| `title` | string | e.g. `Medium / Blue`; for a product with no options, the product title |
| `option_value_ids` | links → product_option_values | One value per option of the product |
| `sku` | string | Unique when set |
| `barcode` | string | EAN, UPC or other; unique when set |
| `price` | number | The base price, in cents of the system currency; excluding tax; the storefront display follows the statutory tax display rule |
| `compare_at_price` | number | Optional; shown struck through when higher than the price |
| `manage_stock` | bool | True: stock is counted. False: always available (made to order, services, digital) |
| `allow_backorder` | bool | True: may be sold when no stock is available |
| `low_stock_threshold` | number | Optional; overrides `selling_settings.low_stock_threshold` |
| `requires_shipping` | bool | False for a digital variant |
| `weight_grams` | number | Used by weight-based shipping options |
| `length_mm` | number | |
| `width_mm` | number | |
| `height_mm` | number | |
| `download_file_id` | link → files | For a digital variant: the file delivered |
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
| `file_id` | link → files | The image, held in the client's R2 bucket |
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
| `parent_id` | link → product_categories | Empty for a top-level category |
| `image_id` | link → files | |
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
| `image_id` | link → files | |
| `is_active` | bool | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |
