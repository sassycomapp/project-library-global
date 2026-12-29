---
title: "sec-business-logic-race-conditions"
doc-id: "mb-e8c2e350"
updated: "2026-12-28"
type: security-rule
tags: ["security", "database"]
aliases: ["mb-e8c2e350"]
---
# Threat Model — Business Logic and Race Condition Abuse

## Applicable Threat

A legitimate feature is abused through timing or sequence rather than a technical exploit — two simultaneous requests both booking the same slot before either commits, a discount applied twice through concurrent submission, a refund processed twice due to overlapping requests.

## Security Requirement

Any operation where two concurrent requests could both succeed and produce an inconsistent or duplicated result must use a real, atomic check — a Data Tables transaction, never a "check then act" pattern with a gap between the check and the action.

## Approved Pattern

```python
# Atomic: the check and the write are in one transaction, so no gap
# separates "is this slot free?" from the write.
with tables.Transaction():
    if app_tables.bookings.get(practitioner_id=practitioner, start_datetime=start, status='confirmed'):
        raise BookingConflict()
    app_tables.bookings.add_row(practitioner_id=practitioner, start_datetime=start, status='confirmed', ...)
```

## Prohibited Pattern

```python
existing = app_tables.bookings.search(practitioner_id=practitioner, start_datetime=start, status='confirmed')
if not existing:
    # a second, concurrent request can pass this same check
    # before either one has written its row
    app_tables.bookings.add_row(practitioner_id=practitioner, start_datetime=start, status='confirmed', ...)
```

A check-then-act sequence with no atomicity, leaving a real window for two concurrent requests to both pass the check.

## Implementation Guidance

For any feature involving a limited resource (a booking slot, a one-time discount code, a refund), identify the real race window and close it with a transaction, not a prior read-check alone.

## Verification Requirements

For each such feature, attempt two genuinely concurrent requests for the same resource; confirm only one succeeds.

## Authoritative Sources

- `shared-features/shared-f-031/scope.md` rule 4; test IN-05 (`test-suite/ts-catalogue.md`)

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (atomic checks).
- **Topics:** security; database.
