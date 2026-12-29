---
title: "shared-f-038-specification"
updated: "2026-12-28"
doc-id: "mb-5c6c7d5c"
type: feature
tags: ["website pages", "payments"]
aliases: ["mb-5c6c7d5c"]
---
# shared-f-038 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Products, options and variants

1. Products → New asks for the title, kind, description, item type and tax code (f-033 specification 1.1), category, collections, tags and images. The handle is made from the title (lower case, hyphens, unique; a clash adds `-2`, `-3`) and can be edited while the product is a draft.
2. Options and values are added on the product; `generate_variants(product)` creates one variant per combination, keeping existing variants whose values still exist and archiving the rest. More than 3 options is refused `too_many_options`; more than 100 combinations `too_many_variants`.
3. Each variant row shows SKU, barcode, price, compare-at price, stock settings (f-039), weight and dimensions (physical only), images and status. A `digital` variant has `requires_shipping` False, no weight, and its download file chosen through f-041.
4. `save_product` and `import_products` close the variant's open `variant_price_history` row and open a new one whenever a price changes, and `record_public_price(variant, price, at)` does the same when a product feature's timed sale for every customer starts or ends, so every price the public has seen is kept.
5. `save_product` checks the whole product before saving: a title; a valid tax code; prices of zero or more, in whole minor units; SKUs and barcodes unique among active variants; a physical variant that requires shipping has a weight when the shop ships (f-042). Errors are returned per field.
6. Publishing needs at least one active variant and a thumbnail; `published_at` is set on first publish. Archiving hides the product and its variants from sale; `delete_product` is refused `on_orders` once any order line holds a variant, and otherwise removes the product, its options, variants and image links (the images stay in the media library).
7. Products marked `made_to_specification` or `hygiene_sealed` pass the mark to f-037 `consumer_terms`; `discountable` False is honoured by every discount and by the member plan discount.

### 1.2 Categories and collections

1. Products → Categories edits the tree by drag and drop, at most 3 levels; a category with products or child categories cannot be deleted (`in_use`); an inactive category is hidden with its children.
2. Products → Collections holds hand-picked groups, each with its products in a chosen order.

### 1.3 Product pages

1. f-038 registers with f-027 `register_public_page` the routes `/shop`, `/shop/{handle}`, `/shop/c/{handle}` and `/shop/collection/{handle}`; published products, active categories and active collections are in the sitemap.
2. The product page shows the images, the title, the description, the option choices, the chosen variant's price in the visitor's currency (f-034 `price_in`), with the struck-through earlier price only when f-037 `reference_price(variant)` returns one, converted at the same rate, its availability (f-039) and the buy action of the product's ordering feature (f-040, or the cart where one exists).
3. Each page carries its SEO title and description (falling back to the title and the first 155 characters of the description) and schema.org `Product` structured data with price, currency and availability.
4. The catalogue page lists published products by category, collection and tag, sorted by `sort_order`, newest or price, with a text search over title, SKU and tags. Each product shows as a card from `product_cards(products, visitor)`: the thumbnail, the title, the lowest price of its active variants in the visitor's currency (f-034 `price_in`), prefixed "From" when its variants' prices differ, with that variant's struck-through earlier price only when f-037 `reference_price(variant)` returns one, and the link to `/shop/{handle}`. A product's layouts feature uses the same cards in its website sections; sample products are left out outside demo mode.
5. f-038 registers its image places with f-029 `register_image_place("f-038", "product_images", "file_id")`, and the category and collection image columns likewise.
6. `register_storefront(filters_fn, reviews_fn)` lets a product's storefront feature (Mybizz-Ecom) extend the public pages: when one is registered, the catalogue page takes its products and filter counts from `filters_fn(listing, query)`, and the product page shows the reviews `reviews_fn(product)` returns, adding `aggregateRating` and `review` to the `Product` structured data when there is at least one.
7. f-038 registers the `product_description` assist with f-022 `register_assist` on the product editor (f-022.30).

### 1.4 Import and export

1. `export_products` writes one CSV row per variant with the product's columns repeated, in the business's language headings, and offers it for download for 24 hours (f-008 `exports/`).
2. `import_products(file)` reads a CSV of the same layout (up to 5,000 rows, 10 MB), matches rows to products by handle and to variants by SKU, runs the checks of 1.1 step 5 on every row, and saves nothing unless every row passes; it is refused while f-012 `imports_paused()`; the result lists each error by row and column. Images are not imported; they are added from the media library.
3. Every exported cell beginning with `=`, `+`, `-`, `@`, a tab or a carriage return is prefixed with `'`, so a spreadsheet never runs it as a formula.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_products`, `get_product` | Team members | Filters, id | Products | `not_found` |
| `save_product`, `generate_variants`, `set_product_status`, `delete_product` | Owner, Manager | Product | Product | `invalid`, `too_many_options`, `too_many_variants`, `on_orders` |
| `save_category`, `save_collection`, `delete_category`, `delete_collection` | Owner, Manager | Row | Row | `in_use` |
| `export_products`, `import_products` | Owner, Manager | Filters; file | File; result | `invalid`, `too_large`, `rate_limited`, `imports_paused` |
| `shop_page`, `product_page` | Anyone | Route | Page data | `not_found` |

`import_products` counts against f-009 `check_rate("import:"+user, 10, 1 hour)`. Public reads return published products and active variants only.

Server-only: `register_storefront` (a product's storefront feature, at start-up), `product_cards` (the catalogue page and website sections).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `products`, `product_options`, `product_option_values`, `product_variants` | Website, orders, stock, tax, prices | Products screens, import |
| `variant_price_history` | f-037 reference prices | `save_product`, import |
| `product_images` | Website, product feeds | Products screens |
| `product_categories`, `product_collections` | Website, discounts | Products screens |

## 4. Integrations

No outside service. Tax codes through f-033; prices through f-034.

## 5. Security

- Only the Owner and Managers change the catalogue (f-001); the server checks the role on every call.
- Imports are checked whole before any row is saved, limited in size and rate; exports are protected against formula injection.
- Product text is stored as entered and escaped on display; the rich-text description is sanitised to an allow-list of tags on save.
- Sample products (f-015 `is_sample`) are left out of exports and the sitemap.

## 6. Text and languages

Products are written in the business's language, which sets the website (decision 26). Screens, errors and CSV headings are in all five languages.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (imports paused); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md) (availability on the product page); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (the buy action); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md) (digital download files); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md) (weights for shipping); [[[default:anvil-docs/client/navigation/routing/router]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/router.md) (product and catalogue routes); [[[default:anvil-docs/data-tables/csv-and-excel]]](C:/dev/project-library-global/anvil-docs/data-tables/csv-and-excel.md) (product import and export); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md).
- **Built from:** [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md); [[[default:shared-features/shared-f-038/shared-f-038-schema]]](C:/dev/project-library-global/shared-features/shared-f-038/shared-f-038-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-038/tests]]](C:/dev/project-library-global/shared-features/shared-f-038/tests.md).
- **Topics:** website pages; payments.
