---
title: "shared-f-041-scope"
updated: "2026-12-28"
doc-id: "mb-df56deae"
type: feature
tags: ["media", "payments"]
aliases: ["mb-df56deae"]
---
# shared-f-041 — Scope

## Purpose

Gets what the customer bought into the customer's hands without a courier: goods collected from the client's own premises, and digital products downloaded safely, only by the customer who paid, within a set number of downloads and days.

## Parts

- .1 Collection
- .2 Digital downloads

## Rules

1. A customer may choose collection at any active stock location marked as a pickup point. The order's stock is reserved at that location (f-039).
2. A collection moves from `preparing` to `ready` (the customer is emailed "Ready for collection" with the address, opening times and the date the order is kept until) to `collected`; it may be `cancelled` while not collected. One order may need several collections when goods are ready at different times.
3. At collection a team member confirms the customer's name and the order number, then marks the lines collected; stock leaves through f-039 and the order completes when nothing is left to fulfil (f-040).
4. A collection not collected within the client's collection period (14 days by default) alerts the Owner and Managers; Mybizz never cancels it on its own.
5. A digital product's file is kept in a private downloads folder of the client's own Cloudflare storage, up to 1 GB per file (decision 36). It is never public and never part of the website's media library.
6. After payment the customer receives a download link for each digital line, by email and in My Orders. A consumer within the cancellation period receives it only after the early-access acceptance (f-037).
7. Each download checks that the order is paid and not refunded, and that the line's download count and expiry date allow it; the file is then served through a link signed for 5 minutes. The count and date come from the selling settings (5 downloads, 30 days by default).
8. Every download is recorded with its time and a hash of the address it came from, as proof of delivery for disputes (f-036).
9. The Owner, Managers and Admin may reset a line's count and date for a customer.
10. A file on a sold, non-archived variant cannot be deleted.

## Limits

- No streaming player, licence keys, watermarking or per-customer file versions. No courier delivery (f-042). Mybizz-FDA does not use f-041.

## Depends on

- f-008 the client's storage; f-005 alerts; f-009 rate limits; f-018 email; f-001 roles; f-025 portal; f-036 disputes; f-037 consumer rights; f-038 variants; f-039 stock; f-040 orders.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 36).
- **Uses:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the client's storage); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (alerts); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (portal); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md) (disputes); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md) (consumer rights); [[[default:shared-features/shared-f-038/scope]]](C:/dev/project-library-global/shared-features/shared-f-038/scope.md) (variants); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md) (stock); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (orders); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-041/tests]]](C:/dev/project-library-global/shared-features/shared-f-041/tests.md).
- **Topics:** media; payments.
