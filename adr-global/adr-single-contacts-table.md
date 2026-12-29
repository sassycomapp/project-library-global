---
title: "adr-single-contacts-table"
doc-id: "mb-c307af98"
updated: "2026-12-28"
type: decision
tags: ["contacts", "database"]
aliases: ["mb-c307af98"]
---
# Single Contacts Table
**Consolidated Contact Model for CRM**

Status: Accepted

---

## Context

A person appears across an application in many roles: a lead, a customer who books or buys, a recipient of invoices and notes. Two overlapping person tables (one for CRM, one for bookings and invoices) force every query to know which table to join, and split one person's history in two.

Leads and contacts are created together at capture time ([[[default:shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation|Lead Capture Simultaneous Creation]]](C:/dev/project-library-global/shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation.md)), so the contact exists from the person's first interaction.

---

## Decision

**A single `contacts` table is the person record for the entire application.** All customers are contacts; not all contacts are customers. There is no `customers` table.

Every table that refers to a person does so with `contact_id`, a link to `contacts` (for example `bookings.contact_id`, `invoice.contact_id`, `time_entries.contact_id`, `contact_events.contact_id`).

The table's columns are in [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md); how contacts are found, created, merged and erased is in [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md).

---

## Consequences

- One source of truth for every person record
- Simpler queries: no join between two person tables
- The built-in CRM and email marketing read one table ([[[default:adr-global/adr-amazon-ses-email-and-crm|Amazon SES for Email; CRM Built In]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md))
- A column named `customer_id`, or a `customers` table, is a defect

## Links

- **Governs:** [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (the CRM is built in).
- **Uses:** [[[default:shared-features/shared-f-016/shared-f-016-schema]]](C:/dev/project-library-global/shared-features/shared-f-016/shared-f-016-schema.md) (the contacts columns); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (finding, merging and erasing contacts); [[[default:shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation]]](C:/dev/project-library-global/shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation.md) (contacts exist from first contact); [[[default:anvil-docs/data-tables/links-between-tables]]](C:/dev/project-library-global/anvil-docs/data-tables/links-between-tables.md) (linking records to a contact).
- **Topics:** contacts; database.
