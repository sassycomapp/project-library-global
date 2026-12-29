---
title: "shared-f-004-tests"
updated: "2026-12-28"
doc-id: "mb-de374753"
type: test
tags: ["testing", "screens"]
aliases: ["mb-de374753"]
---
# shared-f-004 — Acceptance tests

Shared by every product that uses f-004. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-004-AT-01 | An `mb-3-cs` instance, signed in as Owner | Open Settings | The `mb-3-cs` tabs of specification 1.2 show, in order, and no other | 1, 2 | LG |
| f-004-AT-02 | An instance of each product | `get_settings_tabs` as Owner | The tabs returned are the product's tabs of 1.2 | 2 | BR |
| f-004-AT-03 | Signed in as Manager | Open Settings, then call the Payment gateways tab's read function directly | Only the Manager tabs of 1.2 show; the direct call is refused with `not_allowed` | 3 | SC |
| f-004-AT-04 | Signed in as Admin, then as Staff | Look for Settings; call `get_settings_tabs` | No menu item; the call is refused with `not_allowed` | 3 | SC |
| f-004-AT-05 | Signed in as Owner | Change the business name | One `setting_changed` row holds the old and new name | 4 | SC |
| f-004-AT-06 | The setup wizard in progress | Open Business profile from the wizard | "Return to setup" shows and returns to the wizard | 5 | LG |
| f-004-AT-07 | Setup complete | Open System currency | The currency shows read-only | 6 | BR |
| f-004-AT-08 | The blog on, with posts | Switch the blog off | The blog leaves the menu and the public site; every post is kept; switching on restores it | 7 | BR |
| f-004-AT-09 | An empty business profile | Save without a business name, with phone `0123` and time zone `London` | Refused: `field_invalid` for each of the three fields, with its message | 9 | BR |
| f-004-AT-10 | Every required field set | Run `business_profile_complete` | It passes | 9 | BR |
| f-004-AT-11 | The Business profile tab | Upload an SVG file, then a 3 MB PNG | Refused with `file_type`, then `file_too_large` | 10 | SC |
| f-004-AT-12 | A feature's server code | `set_config('my_key', 1)` | Refused; no row written | 11 | BR |
| f-004-AT-13 | 50 invoices raised at the same moment | Read their numbers | 50 different numbers with no gap | 11 | BR |
| f-004-AT-14 | Signed in as Owner | Call `set_config('whatsapp_available', True)` through any browser path | No path exists; the key changes only through the management endpoint | 12 | SC |
| f-004-AT-15 | A new instance | Read `mgmt_endpoint` | It holds Mgmt's base address | 13 | IN |
| f-004-AT-16 | A demo instance | Save the business profile | Refused with `demo_read_only` | Limits | DM |
| f-004-AT-17 | Settings | Open every tab in each of the five languages | Every tab name, label, tooltip and message is in that language | — | LG |
| f-004-AT-18 | Signed in as Owner | Save a valid value in every field of rule 8, then read the profile | `get_business_profile` returns every value as saved; `business_identity()` returns the name, logos, contact details, address and time zone | 8 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-004/specification]]](C:/dev/project-library-global/shared-features/shared-f-004/specification.md).
- **Topics:** testing; screens.
