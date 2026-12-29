---
title: "shared-f-041-specification"
updated: "2026-12-28"
doc-id: "mb-870d63c7"
type: feature
tags: ["media", "payments", "security"]
aliases: ["mb-870d63c7"]
---
# shared-f-041 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Collection

1. Collection is offered at Buy now (f-040 specification 1.2) and in Mybizz-Ecom's checkout when at least one active `stock_locations` row has `is_pickup_point`; the order records `delivery_method` `collection` and `pickup_location_id`, and f-039 reserves at that location.
2. Sales → Collections lists collections by location and status. `prepare_collection(order, lines)` creates a `collections` row `preparing` with its `collection_items`; `mark_ready` sets `ready` and `ready_at` and sends the "Ready for collection" email (f-018 transactional, the customer's language) with the location's address, the `collection_instructions` of `selling_settings` and the date the order is kept until (`ready_at` plus `selling_settings.collection_days`).
3. `mark_collected(collection, checked_name)`, in one transaction: for each line f-039 `move_stock(variant, location, −quantity, "handed_over", order_item)`, which releases the reservation; `order_items.handed_over_quantity` rises; `collected_at` and `handed_over_by` are set; then f-040 `complete_if_done(order)`. A collection item cannot exceed the line's unfulfilled quantity.
4. `cancel_collection` while not collected returns the lines to unfulfilled; cancelling the order is f-040's.
5. f-041 registers the alert `uncollected` with f-005 `register_alert`: collections `ready` for longer than `selling_settings.collection_days` (default 14).
6. The f-036 evidence for a collected order is the collection row: `collected_at`, the location, the team member and the checked name (f-040 specification 1.4 step 5).

### 1.2 Uploading a digital file

1. On a `digital` variant (f-038) the team member chooses Upload file. `start_download_upload(variant, name, size, type)` (Owner, Manager) checks the size (up to 1 GB, `file_too_large`) and the type against an allow-list (PDF, EPUB, ZIP, MP3, M4A, WAV, MP4, MOV, JPG, PNG, DOCX, XLSX, PPTX), creates a `files` row of `kind` `download` with `path` `downloads/{file_id}/{safe name}`, and returns an f-008 `r2_service.signed_upload_url` valid 15 minutes. The browser uploads straight to the client's storage, which accepts a `PUT` only from the instance's own origins (f-008 CORS rule).
2. `finish_download_upload(file)` checks with `r2_service.head` that the object exists with the declared size, reads its first 4 KB with `r2_service.read_range(path, 0, 4096)` to confirm by the file's signature that the type matches the content, records `bytes` and links the file to `product_variants.download_file_id`; a mismatch deletes the object and the row (`type_mismatch`).
3. Replacing a variant's file keeps the old file for orders already placed (their lines keep `download_file_id`), and the new file serves new orders. A `download` file linked to any non-archived variant or any order line within its download period cannot be deleted (`in_use`).
4. The files are part of the client's storage, not of the nightly copies, and stay in the client's bucket at exit (f-008).

### 1.3 Downloading

1. At placing (f-040 specification 1.1 step 4) each digital line gets `download_file_id`, `download_count` 0 and `download_expires_at` = placing + `selling_settings.digital_link_days`, and a random `download_token` whose hash only is stored. A consumer line within the cancellation period without the f-037 early-access acceptance gets its token when the period ends, from the hourly task `release_downloads`, which emails the link and sets `download_expires_at` from that time.
2. The link `/download/{token}` is in the confirmation email (f-040 specification 1.5 step 2). My Orders downloads by order line after the Customer ownership check, with the same checks as step 3. Resending the confirmation gives each digital line a new token, which replaces the old one.
3. `download(token)`: finds the line by the token's hash; refuses `not_found`, `not_paid` (the order's `payment_status` is neither `paid` nor `partially_refunded`, or the line itself has been refunded in full), `limit_reached` (`download_count` ≥ `selling_settings.digital_download_limit`) or `expired`; otherwise, in one transaction, raises `download_count` and writes a `download_events` row; then redirects to `r2_service.signed_url(path, 300, filename)` with the original file name. A refused page tells the customer how to contact the client.
4. `reset_download(order_item, extra_downloads, new_expiry)` (Owner, Manager, Admin) is recorded in the activity log.
5. A refund of a digital line in full, or a withdrawal accepted under f-037, ends its link.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `prepare_collection`, `mark_ready`, `mark_collected`, `cancel_collection`, `list_collections` | Team members | Order, lines, checked name | Collection | `invalid`, `exceeds_quantity` |
| `start_download_upload`, `finish_download_upload`, `delete_download_file` | Owner, Manager | Variant, file details | Upload address; file | `file_too_large`, `type_not_allowed`, `type_mismatch`, `in_use` |
| `download` | Anyone with the link; a Customer for their own order line | Token or order line | Redirect to a signed address | `not_found`, `not_paid`, `limit_reached`, `expired`, `rate_limited` |
| `reset_download` | Owner, Manager, Admin | Order line, downloads, date | Line | — |

Server-only: the hourly task `release_downloads` (1.3 step 1).

`download` counts against f-009 `check_rate("download:"+IP hash, 30, 1 hour)`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `collections`, `collection_items` | Orders, disputes, alerts | Collection functions |
| `download_events` | Order viewer, disputes | `download` |
| `files` of `kind` `download` | `download` | Upload functions |
| `order_items` download columns, `handed_over_quantity` | Orders, portal | f-041 |

`collections` and `download_events` are kept with the order, 10 years (decision 34).

## 4. Integrations

The client's Cloudflare R2 bucket through f-008 `r2_service`: signed upload and download addresses; no other outside service.

## 5. Security

- Files are private: the bucket has no public access, every address is signed and short-lived, and a download is served only after the server's checks.
- Download tokens are 32 random bytes; only their SHA-256 hash is stored; a token is never logged.
- Uploads are checked for size and for type by content, not by name; file names are made safe before use as a key.
- The address of a download is stored only as a hash (f-009 privacy).

## 6. Text and languages

Emails, the download page and its refusals in all five languages; emails in the customer's language (decision 26).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (uncollected alert); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (signed upload and download addresses); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (collection emails); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (orders and confirmation email); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (privacy of download addresses); [[[default:anvil-docs/how-to/upload-large-files-to-s3]]](C:/dev/project-library-global/anvil-docs/how-to/upload-large-files-to-s3.md) (browser upload straight to storage); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (collecting and downloading safely); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (releasing downloads); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md).
- **Built from:** [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-041/shared-f-041-schema]]](C:/dev/project-library-global/shared-features/shared-f-041/shared-f-041-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-041/tests]]](C:/dev/project-library-global/shared-features/shared-f-041/tests.md).
- **Topics:** media; payments; security.
