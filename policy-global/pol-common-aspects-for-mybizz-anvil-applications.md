---
title: "pol-common-aspects-for-mybizz-anvil-applications"
updated: "2026-12-28"
doc-id: "mb-ab18d72d"
type: policy
tags: ["hosting", "database", "security"]
aliases: ["mb-ab18d72d"]
---
# Policy — Common Aspects for Mybizz Anvil Applications

**Binding.** Every Mybizz application built on Anvil.works conforms to every aspect below, in the same way. An application deviates only where its business domain requires it, and records the deviation and its reason as an ADR in its own project library. See [[[default:adr-global/adr-common-architecture-across-mybizz-applications|Common Architecture Across Mybizz Applications]]](C:/dev/project-library-global/adr-global/adr-common-architecture-across-mybizz-applications.md) ADR.

---

## What

### 1. The five-app structure, never multi-tenant

Every project has App 1 (development workspace), App 2 (`master_template`, the published dependency) and App 3 (`blank_client_template`, the client app), with its deployment repository `{slug}-deploy` defining the release image ([[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md)). App 4 is one client instance per client, created from the release image, with no repository. Mgmt (`mb-5-mgmt`, the Mybizz management app) is one app shared by every project. Every client has its own App Server and its own database. No application ever shares a database between clients or separates clients by filtering. [[[default:specifications-global/spec-five-app-architecture-model|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md), [[[default:adr-global/adr-dependency-based-not-multi-tenant|Dependency-Based, Not Multi-Tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md).

### 2. Client instance hosting

Each client instance runs on the Anvil App Server, in its own container on a Mybizz Hetzner application server, named after the client's business, with its own database ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)). Server resources are raised for that client's container alone, with no change to App 2 and no effect on any other client. A client's transactions run in its own instance; App 2 carries no client load. Every client of a platform application pays £119 a month or £1,190 a year; every client of an AI solution pays £45 a month, with no annual plan; Enterprise, for platform applications only, is £299 a month or £2,990 a year; each at the fixed price in the client's currency. [[[default:adr-global/adr-tiers-model|Tiers Model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md).

### 3. Configuration, never code, in a client instance

App 4 runs the release image: App 3's table definitions and startup module, and App 2, nothing else. Anything that differs between clients is data in the client's own tables, set through the application's settings, never code in the client instance. [[[default:adr-global/adr-client-instance-architecture|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md).

### 4. Schema designed up front, extended without breaking

- The schema is designed in App 1, published through App 2 and carried by App 3's table definitions, from which each client's App Server builds its tables. No application code creates or alters tables.
- Every core table carries a metadata column (a Simple Object column) for client-level attributes, and client-defined attributes use attribute tables, so that most new needs are met without a schema change. A core table is one that holds a business record a client works with, such as a contact, a booking, an invoice or a service. Log, control, link, lookup and attribute tables are not core tables.
- Every table carries `created_at`. Every table whose rows are edited after creation also carries `updated_at`.
- A later schema change adds only new tables or nullable columns. It is written into App 3's table definitions and recorded in the schema migration log; the release image carries it to every client instance, and the table-change check stops any release that removes, renames or retypes a table or column. [[[default:specifications-global/spec-deployment|Deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md).

### 5. Secrets in the Vault

The client's own keys live in the Vault; the credentials Mybizz creates for the instance are platform credentials in its settings (f-002, decision 25). [[[default:shared-features/shared-f-002/specification|Vault System]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md).

### 6. Payments, webhooks and outbound calls

- Stripe as the sole online payment gateway of every client instance. [[[default:specifications-global/spec-integration|Integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md).
- Every webhook handler returns 200 at once, processes in a background task, and is idempotent by the event's transaction id, so a repeated delivery never charges or fulfils twice ([[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) section 2.4).
- Every outbound call to a third party retries with backoff when rate-limited. Rate limits apply per client instance, so one client's volume never affects another's.

### 7. Email

Amazon SES for every email received and sent, one SES tenant per client; Anvil's system email goes through SES as its custom mail server. The CRM is built into the application. [[[default:adr-global/adr-amazon-ses-email-and-crm|Amazon SES for Email; CRM Built In]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md).

### 8. Client storage and exit

Each client has one Cloudflare R2 bucket, in a free Cloudflare account in the client's own name; Mybizz is an invited member. Raw webhook payloads, archived logs, email bodies and backups go to the bucket; Data Tables keep an index row. When the client leaves, all its data is written to its bucket and Mybizz leaves the account. [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover|Client R2 Storage and Exit Handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md).

### 9. Management and health

- Every client instance exposes the management endpoints from its first release, secured with a per-client token. [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility|Mybizz Management Visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md).
- Every client instance pushes a heartbeat of its health and resource use to Mgmt on a schedule. Mgmt never polls client instances. Mgmt flags any client nearing its container's memory the project's servers nearing their last free places, and Mybizz nearing the next database stage. [[[default:adr-global/adr-observability-architecture|Observability Architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md).

### 10. Background work and real-time updates

Background tasks stay within each client container's memory. Near-real-time updates use client-side polling. [[[default:adr-global/adr-real-time-and-background-tasks|Real-Time and Background Tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md).

### 11. Access, currency and time

Role-based access with the same roles in every application. [[[default:specifications-global/spec-security-architecture|Security Architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md). One system currency, set at onboarding, for books, reports and tax returns; the client prices in the system currency and displays in the system currency, one nominated currency, or the currency of the customer's region; each payment is recorded at the system-currency amount actually received; refunds are paid in the currency the customer paid in ([[[default:shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization]]](C:/dev/project-library-global/shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md)). Times are stored in UTC and shown in the client's timezone. [[[default:adr-global/adr-timezone-utc-storage-display-conversion|Timezone]]](C:/dev/project-library-global/adr-global/adr-timezone-utc-storage-display-conversion.md).

### 12. Compliance

UK GDPR in every application, with each client's own privacy law for the data it controls; PCI DSS where it applies; the Owner's legal acknowledgement before go-live, with every acceptance of the client's published policies and every cookie choice recorded; the standard offboarding. [[[default:specifications-global/spec-regulatory-compliance-baseline|Regulatory Compliance Baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md), [[[default:shared-features/shared-f-026/scope|Legal Documents and Consent]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md).

### 13. User interface

`m3-custom-theme` only; Anvil standard components only where the theme has none; Anvil Extras and `HTMLTemplate` are not used; dark mode from the first release. [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).

### 14. Reference platforms

An application may take a reference platform (for example Medusa, for e-commerce) as the model for its business domain and workflows. Only the domain and the workflows are taken. The reference's technology (its language, runtime, cache and queue services, connection poolers, or any shared-database tenancy) is never carried over: everything is rebuilt in Python for Anvil, to this policy.

### Both directions

An improvement to any aspect above, made while building one application, is written back to `project-library-global` and applied to every other application in its next release.

---

## Why

Mybizz applications differ in their business domain, not in how they are built, hosted, secured or managed. Building the shared aspects once keeps every application on one method, lets one fix serve all, and lets what one application teaches improve the others. Every difference that remains is deliberate and recorded.

---

## Where

Every Mybizz application built on Anvil.works, from its first build through PDLF, and every release after it.

## Links

- **Governs:** [[[default:adr-global/adr-common-architecture-across-mybizz-applications]]](C:/dev/project-library-global/adr-global/adr-common-architecture-across-mybizz-applications.md) (the decision behind this policy); [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (configuration, never code); [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) (never multi-tenant); [[[default:adr-global/adr-observability-architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md) (monitoring); [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) (background work); [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (one price); [[[default:adr-global/adr-timezone-utc-storage-display-conversion]]](C:/dev/project-library-global/adr-global/adr-timezone-utc-storage-display-conversion.md) (times); [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (email and contacts).
- **Uses:** [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) (the deployment repository); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (where instances run); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (secrets); [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) (client storage); [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (management visibility); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (legal pages and consent); [[[default:anvil-docs/deployment/dependencies]]](C:/dev/project-library-global/anvil-docs/deployment/dependencies.md) (the published dependency).
- **Topics:** hosting; database; security.
