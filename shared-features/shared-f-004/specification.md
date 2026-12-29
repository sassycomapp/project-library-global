---
title: "shared-f-004-specification"
updated: "2026-12-28"
doc-id: "mb-ccb8c043"
type: feature
tags: ["screens", "access and roles", "business", "database"]
aliases: ["mb-ccb8c043"]
---
# shared-f-004 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Opening Settings

1. Settings opens from the menu for an Owner or Manager; other roles do not see the menu item.
2. `get_settings_tabs` returns the product's tabs the user's role may see, in the order of 1.2. The form shows them with the theme's Tabs and opens the first, or the tab named in the address (for example from the setup wizard).
3. Each tab loads its own feature's screen and calls that feature's functions.

### 1.2 Tabs

The order of the table is the order of the tabs. ✔: the product has the tab.

| Key | Tab | Feature | Roles | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|---|---|
| `business_profile` | Business profile | f-004 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `palette` | Brand palette | f-010 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `hours` | Hours | f-031 | Owner, Manager | ✔ | ✔ | ✔ | |
| `system_currency` | System currency (view) | f-034 | Owner | | ✔ | ✔ | ✔ |
| `storefront_currency` | Storefront currency | f-034 | Owner, Manager | | ✔ | ✔ | ✔ |
| `legal_ack` | Legal acknowledgement (view) | f-026.2 | Owner | ✔ | ✔ | ✔ | ✔ |
| `payment_gateways` | Payment gateways | f-032 | Owner | | ✔ | ✔ | ✔ |
| `invoicing` | Invoicing | f-032 | Owner | | ✔ | ✔ | ✔ |
| `memberships` | Memberships | f-050, f-051 | Owner, Manager | | ✔ | | |
| `stock_locations` | Stock locations | f-039 | Owner, Manager | | ✔ | ✔ | ✔ |
| `selling` | Selling | f-040 | Owner, Manager | | ✔ | ✔ | ✔ |
| `gift_cards` | Gift cards | `mb-4-ecom` f-067 | Owner, Manager | | | | ✔ |
| `shipping` | Shipping | f-042 | Owner | | ✔ | | ✔ |
| `users` | Users and permissions | f-001 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `email` | Email | f-018 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `domain` | Domain | f-018 | Owner | | ✔ | ✔ | ✔ |
| `channels` | Channels and embeds | f-020.1, f-046, f-047 | Owner | ✔ | ✔ | ✔ | ✔ |
| `webchat` | Webchat | f-044 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `approval` | Approval and follow-up | f-049, f-021.1, f-048 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `voice` | Voice | f-045 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `ai` | AI key and spending | f-022.2 | Owner | ✔ | | | |
| `theme` | Theme | f-027 | Owner, Manager | | ✔ | ✔ | ✔ |
| `feature_switches` | Feature switches | f-004 | Owner | | ✔ | ✔ | ✔ |
| `legal_pages` | Legal pages | f-026.1 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `data` | Data | f-008 | Owner | ✔ | ✔ | ✔ | ✔ |
| `plan_billing` | Plan and billing | f-013 | Owner | ✔ | ✔ | ✔ | ✔ |
| `vault` | Vault | f-002 | Owner | ✔ | ✔ | ✔ | ✔ |
| `setup` | Setup | f-003 | Owner | ✔ | ✔ | ✔ | ✔ |

### 1.3 Business profile tab

1. The tab shows the fields of rule 8, with the required fields of rule 9 marked.
2. `update_business_profile` checks each field (rules 9 and 10), saves only the fields this tab owns, writes the audit row, and returns each refused field with its message. A changed `business_name` is pushed to Mgmt as `business_name_changed` with the new name (f-012).
3. A logo is stored in Anvil Media in `business_profile`; the public website uses `business_logo`, the admin area and documents use `logo`.
4. The check `business_profile_complete` is registered for the setup wizard's `business_profile` step (f-003).

### 1.4 Feature switches tab

1. The tab shows `marketing_enabled` (f-019), `blog_enabled` (f-030) and `business_profile.enable_comments` (f-030), and, in the products with f-024, `review_requests_on` (f-024).
2. `set_feature_switch` saves the switch; the menu and public routes read the switches at each load.
3. Switching an area off hides its menu items and public pages and stops its scheduled sends; no record is deleted. Switching it on again restores them.

### 1.5 Settings kept as keys

1. `get_config(key)` and `set_config(key, value)` are server-only. `set_config` accepts only a registered key, from the feature that owns it, and writes `updated_at` and `updated_by`.
2. Keys of category `sequence` are read and raised inside one transaction, so no number repeats or is skipped.
3. A key marked "Mgmt only" is written only through the management endpoint (f-012). f-004 registers the action `set_platform_config(key, value)`, which accepts only such a key, for the settings Mybizz sets for every instance (`mb-5-mgmt` f-077).

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_settings_tabs` | Owner, Manager | — | The visible tabs of 1.2 | `not_allowed` |
| `get_business_profile` | Owner, Manager | — | The fields of rule 8 | `not_allowed` |
| `update_business_profile` | Owner, Manager | Changed fields of rule 8 | — | `not_allowed`, `field_invalid` with the field and message, `demo_read_only` |
| `upload_logo` | Owner, Manager | `which` (`logo` / `business_logo`), file | — | `not_allowed`, `file_type`, `file_too_large`, `demo_read_only` |
| `get_feature_switches` | Owner | — | The switches of 1.4 | `not_allowed` |
| `set_feature_switch` | Owner | `switch`, `on` | — | `not_allowed`, `unknown_switch`, `demo_read_only` |
| `get_public_header` | Anyone | — | `business_name`, `logo`, `business_logo`, `contact_email`, `phone`, `address` | — |

Server-only functions:

| Function | Used by | Does |
|---|---|---|
| `register_tab(key, check_roles)` | Each feature named in 1.2 | Adds the feature's tab and its role check |
| `register_assist("bio", …)` (f-022) | At start-up | Registers the profile and bio writer on the Business profile tab ([[[default:shared-features/shared-f-022/specification]]](C:/dev/project-library-global/shared-features/shared-f-022/specification.md) 1.2) |
| `business_profile_complete()` | f-003 | The check of rule 9 |
| `get_config(key)`, `set_config(key, value)` | The owning feature of each key | 1.5 |
| `next_sequence(key)` | f-031, f-032, f-040, f-017 | Raises a `sequence` key inside a transaction and returns the new number |
| `business_identity()` | Every page, email and document | Name, logos, contact details, address and time zone |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `business_profile` | Every feature that names the business; `get_business_profile` | `update_business_profile`, `upload_logo`, `set_feature_switch` (`enable_comments`); columns marked with another feature by that feature |
| `config` | `get_config`, menus and public routes (switches) | `set_config`, `set_feature_switch`, `next_sequence`, the management endpoint for "Mgmt only" keys |
| `activity_log` (f-001) | — | Every save |

## 4. Integrations

None.

## 5. Security

- **Role scope:** as the Roles column of 1.2 and section 2.
- **Fresh second factor:** none in the hub; a tab's feature asks for one where its rules need it (for example f-032's gateway change).
- **Audited:** every save, as `setting_changed`, with before and after.
- **Level 3 controls:** the payment gateway, invoicing, users and Vault tabs follow their features.
- **Uploads:** logos are checked by type from the file's content, not its name, and never served as SVG.

## 6. Text and languages

Every tab name, field label, tooltip, help video and message of f-004 exists in English, French, German, Spanish and Italian, in the user's language. The business name, description and tagline are the client's own text and are not translated.

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (Tabs and page rules); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (role check on every read and save); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-injection-unsafe-input]]](C:/dev/project-library-global/security-global/threat-models/sec-injection-unsafe-input.md) (field checks and logo uploads); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (tab texts in five languages).
- **Uses:** [[[default:anvil-docs/client/forms/forms-as-components]]](C:/dev/project-library-global/anvil-docs/client/forms/forms-as-components.md) (each tab loads its feature's form); [[[default:anvil-docs/other-concepts/working-with-files/media/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/working-with-files/media/quickstart.md) (logos held as Media); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (sequence numbers raised without gaps); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (tab Brand palette); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (tab Hours); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (currency tabs); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (legal tabs); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (payment and invoicing tabs); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md) (tab Stock locations); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md) (tab Selling); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md) (tab Shipping); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (tabs Email and Domain); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (tab Channels and embeds); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (WhatsApp channel); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) (SMS channel); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (tab Webchat); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (tab Approval); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (follow-up settings); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (lead rules); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) (tab Voice); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (tab AI key and spending); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (tab Theme); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (tab Data); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (tab Plan and billing); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (tab Vault); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md).
- **Built from:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-004/tests]]](C:/dev/project-library-global/shared-features/shared-f-004/tests.md).
- **Topics:** screens; access and roles; business; database.
