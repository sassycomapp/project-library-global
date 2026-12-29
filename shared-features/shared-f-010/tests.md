---
title: "shared-f-010-tests"
updated: "2026-12-28"
doc-id: "mb-a3a7b844"
type: test
tags: ["testing", "screens"]
aliases: ["mb-a3a7b844"]
---
# shared-f-010 — Acceptance tests

Shared by every product that uses f-010. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-010-AT-01 | Every form template | Run the UI scan | No hex, `rgb()`, `rgba()` or `hsl()` value, no own font, size or spacing value | 1 | BR |
| f-010-AT-02 | Each of the eight palettes | Apply it | Every screen shows it in light and dark | 2 | LG |
| f-010-AT-03 | A new instance | Open any screen | Professional Blue shows | 3 | LG |
| f-010-AT-04 | Signed in as Manager | Choose Calm Teal and save | The screens change without reload; `palette_updated_at` is set; an audit row exists | 3 | LG |
| f-010-AT-05 | Signed in as Admin | Call `set_palette` | Refused with `not_allowed` | 3 | SC |
| f-010-AT-06 | Palette Warm Coral | Open the public website, the customer portal and the webchat on the client's site | All show Warm Coral | 4 | LG |
| f-010-AT-07 | Any screen | Switch the device to dark, then back | The screen follows each time, with no reload | 5 | LG |
| f-010-AT-08 | Every palette, light and dark | Measure every text and control colour pair | All reach WCAG 2.2 AA (DC-12) | 6 | BR |
| f-010-AT-09 | A list with statuses | Look at each status | Each shows its word as well as its fixed colour | 7 | LG |
| f-010-AT-10 | The palette selector | Pick Forest Green, then Cancel | The preview shows Forest Green; Cancel restores the saved palette | 8 | LG |
| f-010-AT-11 | Every layout | Search the app's CSS | No stylesheet of the application's own sets a design value | 9 | BR |
| f-010-AT-12 | A browser that last showed Desert Rose | Reload | Desert Rose shows at once, with no flash of another palette | 3 | LG |
| f-010-AT-13 | The selector | Open it in each of the five languages | Every palette name, fit and label is in that language | — | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md); [[[default:shared-features/shared-f-010/specification]]](C:/dev/project-library-global/shared-features/shared-f-010/specification.md).
- **Topics:** testing; screens.
