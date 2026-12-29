---
title: "shared-f-041-tests"
updated: "2026-12-28"
doc-id: "mb-9ecacff9"
type: test
tags: ["media", "testing"]
aliases: ["mb-9ecacff9"]
---
# shared-f-041 — Acceptance tests

Shared by every product that uses f-041. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-041-AT-01 | Two locations, one a pickup point | Buy now with collection | Only the pickup point offered; stock reserved there | 1 | BR |
| f-041-AT-02 | A placed collection order | Prepare, mark ready | Status `ready`; "Ready for collection" email with address, instructions and the kept-until date | 2 | LG |
| f-041-AT-03 | A ready collection | Mark collected with the checked name | Stock `handed_over`; reservation released; order completed | 3 | DM |
| f-041-AT-04 | A collection of 2 units, 1 unfulfilled | Collect 2 | `exceeds_quantity` | 3 | BR |
| f-041-AT-05 | Ready for 15 days | Run the alerts | One `uncollected` alert; the order is not cancelled | 4 | LG |
| f-041-AT-06 | A digital variant | Upload a 1.2 GB file | `file_too_large` | 5 | BR |
| f-041-AT-07 | A file named `book.pdf` holding an executable | Finish the upload | `type_mismatch`; object deleted | 5 | SC |
| f-041-AT-08 | A signed upload address | PUT from another website's origin | Refused by the storage's CORS rule | 5 | SC |
| f-041-AT-09 | An uploaded file | Request its bucket address without a signature | Refused | 5 | SC |
| f-041-AT-10 | A paid order with a digital line | Open the email link | File downloaded under its own name; count 1; one `download_events` row | 6, 7, 8 | IN |
| f-041-AT-11 | A UK consumer buys a download without early access | Look for the link | No link until 14 days pass | 6 | BR |
| f-041-AT-12 | Count 5 of 5 | Download | `limit_reached` | 7 | BR |
| f-041-AT-13 | Past the expiry date | Download | `expired` | 7 | BR |
| f-041-AT-14 | A refunded order | Download | `not_paid` | 7 | BR |
| f-041-AT-15 | A signed address | Use it after 6 minutes | Refused by the storage | 7 | SC |
| f-041-AT-16 | A disputed digital order | Build the evidence pack | Download times and address hashes included | 8 | IN |
| f-041-AT-17 | Count 5 of 5 | An Admin resets with 3 more | Downloads allowed; activity recorded | 9 | LG |
| f-041-AT-18 | A file on a published variant | Delete it | `in_use` | 10 | DM |
| f-041-AT-19 | A file replaced after an order | The earlier customer downloads | The earlier file is served | 10 | DM |
| f-041-AT-20 | 31 downloads from one address in an hour | Download | `rate_limited` | 7 | SC |
| f-041-AT-21 | The database | Read an order line | Only the token's hash is stored | 7 | SC |

## Links

- **Built from:** [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-041/specification]]](C:/dev/project-library-global/shared-features/shared-f-041/specification.md).
- **Topics:** media; testing.
