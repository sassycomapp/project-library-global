---
title: "sec-insecure-direct-object-reference"
doc-id: "mb-841c6c1f"
updated: "2026-12-28"
type: security-rule
tags: ["security", "access and roles"]
aliases: ["mb-841c6c1f"]
---
# Threat Model — Insecure Direct Object Reference

**Scope note:** related to, but distinct from, [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md), which covers a query returning too much data. This document covers a single, specific object (an invoice or credit note PDF, an e-invoice XML, an uploaded file) being reachable directly by guessing or incrementing its identifier.

## Applicable Threat

An invoice or credit note, stored in private R2 per [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (`pdf_r2_key`, `einvoice_xml_r2_key`), or any uploaded file, is reachable via a predictable or sequential identifier, letting a user access another user's specific document by changing an ID in a URL or request, without going through any search function's own filtering.

## Security Requirement

Any server function that retrieves a specific object by ID (not a search/list) verifies the requesting user actually owns or is permitted to access that specific object — the same ownership check required generally in [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md), applied specifically to single-object retrieval by ID.

## Approved Pattern

```python
@anvil.server.callable
@require_role('owner', 'manager', 'customer')
def get_invoice_pdf(invoice_id):
    user = anvil.users.get_user()
    invoice = app_tables.invoice.get(invoice_id=invoice_id)
    if invoice['contact_id'] != user['contact_id'] and user['role'] not in ('owner', 'manager'):
        raise anvil.server.PermissionDenied()
    return r2_service.get(invoice['pdf_r2_key'])
```

The same check applies to `einvoice_xml_r2_key` and to credit note documents. No public R2 URL and no `BlobMedia` column holds these documents.

## Prohibited Pattern

```python
@anvil.server.callable
def get_invoice_pdf(invoice_id):
    return r2_service.get(app_tables.invoice.get(invoice_id=invoice_id)['pdf_r2_key'])
```

Retrieving by ID with no ownership check — any authenticated user supplying any valid ID receives that document.

## Implementation Guidance

Every "get by ID" function is a candidate for this check — not just the obviously sensitive ones. Review each one explicitly rather than assuming only "important" objects need it.

## Verification Requirements

For each get-by-ID function, log in as a user with no relationship to a specific object, attempt to retrieve it directly by ID, confirm rejection.

## Authoritative Sources

- [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md)
- [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md)

## Known Exceptions

Roles explicitly permitted broader access (Owner, Manager) per the RBAC table are exempt, same as [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md).

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Governs:** [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (private documents).
- **Uses:** [[[default:security-global/threat-models/sec-broken-access-control-within-instance]]](C:/dev/project-library-global/security-global/threat-models/sec-broken-access-control-within-instance.md) (the ownership check); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (checking before returning a row).
- **Topics:** security; access and roles.
