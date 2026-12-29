---
title: "adr-data-access-patterns"
doc-id: "mb-c468c49c"
updated: "2026-12-28"
type: decision
tags: ["database", "reports"]
aliases: ["mb-c468c49c"]
---
# `data-access-patterns` ADR — Data Access Patterns and Query Limitations

**Status:** Approved  

---

## Context

Anvil Data Tables are backed by PostgreSQL but expose a simplified query API. The query model does not support:

- SQL JOINs across tables
- Complex aggregations (GROUP BY, HAVING, window functions)
- Subqueries
- Raw SQL execution

All data access goes through Anvil's `app_tables` API, which provides `.search()`, `.get()` and `.get_by_id()` methods, with `tables.order_by()` for sorting and slicing for a bounded result. These are adequate for simple lookups but insufficient for complex reporting and analytics.

---

## Decision

### Data Access Rules

1. **All data access is server-side.** Client code never reads Data Tables directly. All queries go through server functions ([[[default:adr-global/adr-client-instance-architecture|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) ADR).

2. **Use `.search()` with filters, not iteration.** Never iterate over all rows. Always use `.search()` with keyword arguments to filter, or a slice to bound the result set.

3. **Denormalize where needed.** Since JOINs are not available, a server function follows the row links (for example `booking['contact_id']`). Related data is copied into another table only where the owning feature's `{folder}-schema.md` defines the column.

4. **Pre-compute aggregations.** Complex aggregations (revenue by service, booking completion rates) are computed by background tasks and stored in summary tables, not computed on-the-fly.

5. **Server-side filtering for lists.** When a form needs to display a filtered list (e.g., bookings for a specific date range), the filter is applied server-side in a server function, not client-side after loading all rows.

### Query Patterns

**Pattern 1: Simple lookup**
```python
# Server module
def get_contact(contact_id):
    return app_tables.contacts.get_by_id(contact_id)
```

**Pattern 2: Filtered search**
```python
# Server module
def get_bookings_for_date(day_start, day_end):
    return app_tables.bookings.search(
        tables.order_by('start_datetime'),
        start_datetime=q.between(day_start, day_end, max_inclusive=False)
    )
```

**Pattern 3: Read through row links**
```python
# Server module
def get_booking_list():
    bookings = app_tables.bookings.search(tables.order_by('start_datetime', ascending=False))
    return [
        {
            'id': b.get_id(),
            'contact_name': f"{b['contact_id']['first_name']} {b['contact_id']['last_name']}",
            'service': b['service_id']['name'],
            'date': b['start_datetime'],
            'amount': b['total_price'],
            'status': b['status']
        }
        for b in bookings
    ]
```

**Pattern 4: Pre-computed aggregation**

A summary write is keyed by its period and runs inside `@tables.in_transaction`: if the period's row exists it is updated with the recalculated figures, otherwise it is added. A retried or repeated task therefore never leaves two rows for one period.

```python
# f-031's summary function, registered with f-005:
# register_summary("f-031", summarise_booking_day, "daily_summary").
# f-005's one hourly task calls it for today and yesterday by the business's time zone.
def summarise_booking_day(day):
    start, end = day_bounds(day)  # the day in the business's time zone
    made = app_tables.bookings.search(created_at=q.between(start, end, max_inclusive=False))
    on_day = app_tables.bookings.search(start_datetime=q.between(start, end, max_inclusive=False))
    return {
        'booking_count': len(made),
        'meetings_attended': sum(1 for b in on_day if b['status'] == 'completed'),
        'meetings_no_show': sum(1 for b in on_day if b['status'] == 'no_show')
    }

# f-005 writes the returned columns
@tables.in_transaction
def write_daily_summary(day, figures):
    now = datetime.now(timezone.utc)
    row = app_tables.daily_summary.get(date=day)
    if row:
        row.update(updated_at=now, **figures)
    else:
        app_tables.daily_summary.add_row(date=day, created_at=now, updated_at=now, **figures)
```

**Pattern 5: Bounded pagination**
```python
# Server module
def get_contacts_page(start=0, page_size=50):
    rows = app_tables.contacts.search(tables.order_by('last_name'))
    return rows[start:start + page_size]
```

### Summary Tables

For reporting and analytics, pre-computed summary tables store aggregated data. The tables, their owners and the summary task are in [[[default:shared-features/shared-f-005/specification]]](C:/dev/project-library-global/shared-features/shared-f-005/specification.md) section 1.1.

These tables are populated by background tasks ([[[default:adr-global/adr-real-time-and-background-tasks|Real-Time and Background Tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) ADR) and read directly by dashboard and reporting forms.

---

## Consequences

- ✅ All data access follows a consistent, server-side pattern
- ✅ Denormalization avoids the JOIN limitation for frequently accessed data
- ✅ Pre-computed aggregations enable fast dashboard loading
- ✅ Bounded pagination prevents timeout on large result sets
- ⚠️ Denormalization introduces data consistency risk — denormalized fields must be updated when source data changes
- ⚠️ Summary tables require background task scheduling — adds to per-client task load ([[[default:adr-global/adr-real-time-and-background-tasks|Real-Time and Background Tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) ADR)
- ⚠️ Complex ad-hoc queries are not possible — reporting is limited to pre-computed summaries

---

## Related Documents

| Document | Relationship |
|---|---|
| [[[default:adr-global/adr-anvil-platform-constraints\|Anvil Platform Constraints and Design Boundaries]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) | Data Table limitations and lazy-load behavior |
| [[[default:adr-global/adr-client-instance-architecture\|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) | All data access is server-side |
| [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) | Background tasks compute summary tables |

## Links

- **Governs:** [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (all data access is server-side); [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) (background tasks compute summaries); [[[default:adr-global/adr-anvil-platform-constraints]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) (Data Table limits).
- **Uses:** [[[default:anvil-docs/data-tables/data-tables-in-code]]](C:/dev/project-library-global/anvil-docs/data-tables/data-tables-in-code.md) (searching and reading rows); [[[default:anvil-docs/api/anvil.tables.query]]](C:/dev/project-library-global/anvil-docs/api/anvil.tables.query.md) (filters such as between); [[[default:anvil-docs/data-tables/links-between-tables]]](C:/dev/project-library-global/anvil-docs/data-tables/links-between-tables.md) (following row links); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (keyed summary writes); [[[default:anvil-docs/data-tables/indexes]]](C:/dev/project-library-global/anvil-docs/data-tables/indexes.md) (making searches fast); [[[default:shared-features/shared-f-005/specification]]](C:/dev/project-library-global/shared-features/shared-f-005/specification.md) (summary tables and the summary task).
- **Topics:** database; reports.
