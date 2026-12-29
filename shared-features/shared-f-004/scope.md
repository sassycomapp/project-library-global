---
title: "shared-f-004-scope"
updated: "2026-12-28"
doc-id: "mb-2dd295fc"
type: feature
tags: ["screens", "access and roles", "business"]
aliases: ["mb-2dd295fc"]
---
# shared-f-004 — Scope

## Purpose

Settings is the one place where a team member changes how the instance works, in tabs, each role seeing only what it may change. The business profile holds who the business is, once, for every page, email and document that names it.

## Parts

f-004 has no parts.

## Rules

### The Settings hub

1. Settings is one form with one tab per subject. Each tab belongs to the feature named beside it in the tab table of `specification.md`, which holds the tab's fields, checks and actions.
2. Each product shows the tabs the tab table gives it, in the table's order.
3. A tab is shown only to the roles the table names, and every read and save is checked again on the server (f-001 rule 5). Admin, Staff and Customers have no Settings.
4. Every save writes one audit row with each changed field's value before and after (f-001); a credential is never shown or saved in a tab (f-002 rule 4).
5. While setup is in progress, a tab opened from the setup wizard shows "Return to setup" (f-003 rule 11).
6. A value fixed at setup (f-003 rule 12) is shown read-only.
7. The Feature switches tab turns off a whole area the business does not use (marketing, blog, blog comments); a switched-off area leaves the menu and the public site, and its data is kept.

### The business profile

8. The business profile holds the business's name, description, tagline, logos, contact details, address, time zone, business language (f-006), entity type, social links and accreditations.
9. The business name (2 to 100 characters), contact email (a valid address), phone (E.164), country (ISO 3166-1) and time zone (an IANA zone) are required; the setup wizard's `business_profile` step is done when they are set (f-003).
10. A logo is a PNG, JPEG or WebP file of at most 2 MB.

### Settings kept as keys

11. Settings that are not columns of a feature's own table are kept in `config` as one row per key. Each key is registered in `shared-f-004-schema.md` with the feature that owns it.
12. Settings that Mybizz sets for every instance at once (for example `whatsapp_available`, f-046) are written only by Mgmt (`mb-5-mgmt` f-077); no tab changes them.
13. The key `mgmt_endpoint` holds Mgmt's base address, written at New client (`mb-5-mgmt` f-071).

## Limits

- Settings is not part of Mgmt: Mgmt keeps its own settings (`mb-5-mgmt`).
- In a demo app the business profile is read-only (f-014 rule 7).
- Every tab other than Business profile and Feature switches is its feature's own screen; f-004 provides only the hub around it.

## Depends on

- f-001: roles and the audit trail.
- f-003: "Return to setup" and fixed values.
- Every feature named in the tab table.

## Links

- **Governs:** [[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md) (values fixed at setup are read-only).
- **Uses:** [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (the registered settings keys); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (read-only profile in demos); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles and the audit trail); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (return to setup and fixed values); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-004/tests]]](C:/dev/project-library-global/shared-features/shared-f-004/tests.md).
- **Topics:** screens; access and roles; business.
