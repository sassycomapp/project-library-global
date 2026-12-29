---
title: "shared-f-004-schema"
updated: "2026-12-28"
doc-id: "mb-00dd8f89"
type: feature
tags: ["database", "business", "screens"]
aliases: ["mb-00dd8f89"]
---
# shared-f-004 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `business_profile`
One row: the client's business.

| Column | Type | Notes |
|---|---|---|
| `business_name` | string | |
| `description` | string | |
| `tagline` | string | |
| `logo` | media | Admin area and invoices |
| `business_logo` | media | Public website |
| `contact_email` | string | |
| `phone` | string | |
| `website_url` | string | |
| `address_line_1` | string | |
| `address_line_2` | string | |
| `city` | string | |
| `country` | string | |
| `postal_code` | string | |
| `timezone` | string | IANA time zone, e.g. `Europe/London` |
| `system_currency` | string | ISO 4217; set at onboarding; fixed once confirmed (f-034) |
| `app_language` | string | `en` / `fr` / `de` / `es` / `it`; default `en`; set in the setup wizard's `language` step (f-006) |
| `trade` | string | The client's trade, chosen at registration; selects the sample data set (f-003, f-015) |
| `entity_type` | string | `individual` / `business` |
| `social_facebook` | string | |
| `social_instagram` | string | |
| `social_x` | string | |
| `social_linkedin` | string | |
| `accreditations` | string | |
| `google_maps_embed_url` | string | Map on Contact and in the footer; empty hides the map (f-027) |
| `services_video_url` | string | Services page video; empty hides the section (f-029) |
| `palette` | string | `default` / `professional_blue` / `warm_coral` / `calm_teal` / `sophisticated_purple` / `sky_blue` / `forest_green` / `desert_rose`; default `professional_blue` (f-010) |
| `palette_updated_at` | datetime | (f-010) |
| `homepage_template` | string | The homepage layout; its values are set by the product's layouts feature (`mb-3-cs` f-058, `mb-2-subs` f-053, `mb-4-ecom` f-069) (f-027) |
| `blog_list_view` | string | `tiled` / `list` (f-030) |
| `enable_comments` | bool | Blog comments on or off (f-030) |
| `tax_country` | string | ISO 3166-1 alpha-2; confirmed once at onboarding (f-034) |
| `home_tax_registered` | string | `yes` / `no`; whether the business is tax-registered in `tax_country`; answered at onboarding (`stripe-config` section 7.4) |
| `rate_source` | string | `hmrc_monthly` / `boc_daily` / `ecb_daily`; from `tax_country`, fixed (f-034) |
| `rate_timing` | string | From `tax_country`, fixed (f-034) |
| `storefront_currency_mode` | string | `system` / `single` / `region` (f-034) |
| `storefront_currency` | string | For `single`: the nominated currency (f-034) |
| `storefront_rounding` | string | Commercial rounding rule (f-034) |
| `storefront_margin_percent` | number | Commercial margin on conversion; default `0` (f-034) |
| `tax_label` | string | e.g. `VAT`, `GST`, `Sales Tax` (f-033) |
| `tax_registration_number` | string | Shown on invoices when set (f-033) |
| `default_payment_terms_days` | number | Default for new invoices; `0` = due on receipt (f-032) |
| `onboarding_status` | string | `in_progress` / `completed` (f-003) |
| `onboarding_completed_at` | datetime | (f-003) |
| `referral_banner_in_emails` | bool | The referral kit's email banner is added to the client's campaign emails, sequences and broadcasts (f-013); default False |
| `referral_badge_on` | bool | The referral kit's badge shows in the public website's footer (f-013); default False |
| `referral_popup_on` | bool | The referral kit's pop-up shows on the public website (f-013); default False |
| `legal_ack_accepted` | bool | Recorded once, cannot be reversed (f-026.2) |
| `legal_ack_accepted_at` | datetime | (f-026.2) |
| `one_to_one_pledge_at` | datetime | The Owner's one-to-one pledge (f-049) |
| `one_to_one_pledge_by` | link → users | (f-049) |
| `data_governance_ack_accepted` | bool | Recorded once, cannot be reversed (f-026.2) |
| `data_governance_ack_accepted_at` | datetime | (f-026.2) |
| `audience` | string | (f-043) |
| `tone` | string | `warm` / `formal` / `concise` / `technical` (f-043) |
| `signature` | string | (f-043) |
| `prohibited_claims` | simpleObject | List of strings (f-043) |
| `lead_rules` | simpleObject | Qualified, urgent and decline rules (f-048) |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `config`
Settings kept as keys (scope rules 11 to 13).

| Column | Type | Notes |
|---|---|---|
| `key` | string | Unique; a registered key (below) |
| `value` | simpleObject | |
| `category` | string | `features` / `content` / `sequence` / `integration` / `ai` / `channels` / `platform` |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `updated_by` | link → users | Empty when written by the instance or Mgmt |

**Registered keys.** Each feature that keeps a setting here adds its keys, marked with its number:

| Key | Category | Value | Feature |
|---|---|---|---|
| `marketing_enabled` | features | bool | f-004, f-019 |
| `blog_enabled` | features | bool | f-004, f-030 |
| `demo_mode` | features | bool; True only in the demo apps | f-014 |
| `lifecycle_last_run` | features | date; the local date `update_lifecycle_stages` last ran | f-016 |
| `sample_set` | features | `{"trade": ..., "loaded_at": ...}`; set once, when the sample business is loaded | f-015 |
| `dashboard_last_runs` | platform | The local date of the last alert run and the last report run: `{"alerts": "2026-12-17", "reports": "2026-12-17"}` | f-005 |
| `account_state` | platform | Mgmt only: `{"state": "active"}` or `{"state": "suspended", "reason": ..., "since": ..., "public": "open" / "closed"}` | f-012, f-013 |
| `usage_last_sent` | platform | The local date the heartbeat last carried the usage figures | f-012 |
| `invoice_sequence` | sequence | Last invoice number used this year: `{"year": 2026, "last": 41}` | f-032 |
| `credit_note_sequence` | sequence | As above, for `CN-` numbers | f-032 |
| `quote_sequence` | sequence | As above, for `QT-` numbers | f-017 |
| `overdue_last_run` | platform | The local date `mark_overdue_invoices` last ran | f-032 |
| `tax_display_last_run` | platform | The local date the tax display figures were last refreshed | f-033 |
| `storefront_prices_last_run` | platform | The local date `refresh_storefront_prices` last ran | f-034 |
| `quote_valid_days` | features | number; default 30; a new quote's validity | f-017 |
| `review_requests_on` | features | bool; default true; review requests after the product's events | f-024 |
| `booking_sequence` | sequence | As above, for `BK-` numbers | f-031 |
| `order_sequence` | sequence | As above, for `ORD-` numbers | f-040 |
| `r2_bucket` | integration | Bucket name and endpoint; the keys are platform credentials (f-002); Mgmt only | f-008 |
| `ses` | integration | SES region, tenant name (`ses_tenant`), configuration set, the S3 prefix for received email and the dead-letter queue's address; the keys are platform credentials (f-002); Mgmt only | f-018 |
| `email_pause` | integration | `none` / `marketing` / `all`; set by Mgmt under the fair-use limits | f-018 |
| `import_pause` | integration | bool; set by Mgmt under the fair-use limits | f-012 |
| `mgmt_endpoint` | platform | Mgmt's base address; Mgmt only | f-004, f-012 |
| `whatsapp_available` | platform | bool; Mgmt only | f-046, `mb-5-mgmt` f-077 |
| `front_desk_assignee` | channels | The user notified of urgent enquiries without a lead assignee | f-048 |
| `front_desk_high_value` | channels | number, in the business currency where the product has one, otherwise a plain number compared with the budget figure as written; empty for none | f-048 |
| `approval_mode` | channels | `draft_only` / `approve_before_send` / `autonomous_low_risk` | f-049 |
| `followup_delay_hours` | channels | number | f-021.1 |
| `followup_max_attempts` | channels | number | f-021.1 |
| `allowed_origins` | channels | Website domains allowed to use the embeds | f-020.1, f-044 |
| `webchat_enabled` | channels | bool | f-044 |
| `webchat_position` | channels | `right` / `left` | f-044 |
| `webchat_greeting` | channels | Business language, at most 200 characters | f-044 |
| `webchat_anonymous_days` | channels | number, 30 to 365, default 90 | f-044 |
| `webchat_voice_enabled` | channels | bool, default off | f-045 |
| `natural_voice_name` | channels | The Amazon Polly neural voice the client chose, from the neural voices of the business language (decision 21) | f-023, f-045 |
| `ai_preset` | ai | `fast` / `balanced` / `premium` | f-022.2 |
| `ai_monthly_ceiling` | ai | number, in US dollars, as OpenRouter bills | f-022.2 |
| `ai_fallback` | ai | `none` / `ceiling` / `error`; the AI fallback in force (f-022 specification 1.3 step 3) | f-022.2 |

Keys of category `sequence` are read and raised inside one transaction, so that no number repeats or is skipped.

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code); [[[default:anvil-docs/other-concepts/working-with-files/media/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/working-with-files/media/quickstart.md) (logo media columns); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (the tax registration answer); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (currency and tax columns); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (public website columns); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (the palette columns); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-040/scope]]](C:/dev/project-library-global/shared-features/shared-f-040/scope.md); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md).
- **Built from:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md).
- **Topics:** database; business; screens.
