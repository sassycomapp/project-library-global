---
title: "adr-onboarding-data-schema-alignment"
doc-id: "mb-00eef3b7"
updated: "2026-12-28"
type: feature
tags: ["database", "screens"]
aliases: ["mb-00eef3b7"]
---
# Onboarding Data Schema Alignment
Status: Accepted

---

## Context

Every Mybizz application has an authoritative schema that defines the database structure. Onboarding processes must align with this schema to maintain data integrity and consistency.

### Problem Statement

Onboarding processes can:
- Invent substitute table names or field structures
- Create client-side fields that conflict with the authoritative schema
- Lead to data inconsistencies between onboarding and main application

Without strict alignment:
- Data integrity issues between onboarding and main application
- Maintenance complexity from divergent schemas
- Potential data migration challenges

---

## Decision

**All onboarding-related schema must align strictly with the authoritative schema (`docs-platform/authoritative-schema` and the owning features' `{folder}-schema.md` files).**

**The application's authoritative schema is the sole source of truth for table and field structure.**

**No onboarding plan may invent substitute table names or client-side fields that conflict with the authoritative schema.**

### Architectural Rules

1. **Schema Authority:**
   - The application's authoritative schema is the sole source of truth
   - All database structures must match this schema
   - No exceptions for onboarding or any other process

2. **Onboarding Alignment:**
   - Onboarding must use exact table and field names from schema
   - No substitute or temporary structures allowed
   - Client-side fields must not conflict with schema

3. **Validation Enforcement:**
   - Onboarding plans must be validated against schema
   - Any deviations must be corrected before implementation
   - Schema changes must be reflected in onboarding

---

## Implementation Guidelines

### Onboarding Development
1. Reference authoritative schema for all data structures
2. Use exact table and field names from schema
3. Validate all onboarding data against schema
4. No client-side fields that conflict with schema

### Schema Management
1. Maintain authoritative schema as single source of truth
2. Any schema changes must be reflected in onboarding
3. Regular validation of onboarding against schema
4. Clear process for schema updates

### Validation Process
1. Onboarding plans must include schema validation step
2. Automated checks for schema alignment
3. Manual review for complex onboarding flows
4. Clear error messaging for schema conflicts

---

## Consequences

### Positive
- Data integrity between onboarding and main application
- Simplified maintenance with single schema source
- Consistent data structures across the platform
- Clear validation and enforcement process

### Negative
- Requires strict adherence to schema during onboarding development
- May require additional validation steps
- Schema changes require coordinated updates

### Neutral
- Primarily affects development and validation processes
- No impact on business logic
- Aligns with database best practices

---

## Related Documents

- The authoritative schema (`docs-platform/authoritative-schema` and the owning features' `{folder}-schema.md` files) — the sole source of truth for its database schema
- [[[default:adr-global/adr-onboarding-vs-settings-boundary|Onboarding vs Settings Boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md) — Onboarding scope definition
- Database architecture documentation

## Links

- **Uses:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (the schema onboarding must match); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the onboarding feature); [[[default:shared-features/shared-f-003/shared-f-003-schema]]](C:/dev/project-library-global/shared-features/shared-f-003/shared-f-003-schema.md) (the onboarding tables).
- **Topics:** database; screens.
