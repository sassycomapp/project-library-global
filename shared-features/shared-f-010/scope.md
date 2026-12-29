---
title: "shared-f-010-scope"
updated: "2026-12-28"
doc-id: "mb-5561563f"
type: feature
tags: ["screens", "business"]
aliases: ["mb-5561563f"]
---
# shared-f-010 — Scope

## Purpose

Every Mybizz application looks professional and consistent with no design work by the client: one design system, a choice of brand palettes, and light and dark mode that follow the device.

## Parts

f-010 has no parts.

## Rules

1. Every screen is built with `m3-custom-theme` (package `m3`) only. Every colour, type size, spacing, shape, elevation and motion value comes from the theme; no form holds its own; the type family is Roboto ([[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md); [[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md)).
2. The palettes are the theme's eight: `default`, `professional_blue`, `warm_coral`, `calm_teal`, `sophisticated_purple`, `sky_blue`, `forest_green`, `desert_rose`. Each is a complete Material 3 colour scheme in light and dark; every colour value lives in the theme.
3. In a client instance, the application shows the client's palette (`business_profile.palette`, f-004), `professional_blue` until the client chooses. The Owner chooses it in the setup wizard's `palette` step (f-003) where the product has one, and the Owner or a Manager changes it on the Settings Brand palette tab (f-004) at any time.
4. The palette applies to every screen of the instance: the admin area, the public website, the customer portal, and the web form and webchat placed on the client's own website.
5. Light or dark mode follows the device on every screen; there is no user setting ([[[default:shared-features/shared-f-010/decisions/adr-dark-mode]]](C:/dev/project-library-global/shared-features/shared-f-010/decisions/adr-dark-mode.md)).
6. Every text and control colour pair reaches WCAG 2.2 AA contrast in light and dark mode in every palette (test DC-12).
7. The three status colours are fixed in every palette (spec-ui-standards section 7), and a status is always shown with its word as well as its colour.
8. The palette selector shows, for each palette, its swatch, a filled and an outlined button, a card, a heading and a link, and the kind of business it suits; choosing a palette previews it across the screen before it is saved.
9. The admin area (compact) and the public website (generous) are two uses of the one design system, through the theme's own components and settings, never through CSS of their own.

## Limits

- The theme itself, its tokens and its palettes' colour values are `m3-custom-theme`'s.
- The public website's header style is f-027's; a page layout that one feature describes is that feature's own; the `layouts` package is otherwise f-010's.

## Depends on

- `m3-custom-theme`.
- f-003 and f-004: where the palette is chosen and stored.

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (every design value comes from the theme); [[[default:adr-global/adr-ui-customization-approach]]](C:/dev/project-library-global/adr-global/adr-ui-customization-approach.md) (a brand is a palette, never CSS); [[[default:shared-features/shared-f-010/decisions/adr-dark-mode]]](C:/dev/project-library-global/shared-features/shared-f-010/decisions/adr-dark-mode.md) (light or dark follows the device).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the wizard's palette step); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the Settings tab where the palette is stored); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (the public website header style).
- **Tested by:** [[[default:shared-features/shared-f-010/tests]]](C:/dev/project-library-global/shared-features/shared-f-010/tests.md).
- **Topics:** screens; business.
