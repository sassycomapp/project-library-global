---
title: "shared-f-004-schema"
updated: "2026-12-17"
doc-id: "mb-00dd8f89"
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
| `app_language` | string | `en` / `fr` / `pt` / `es` / `de` / `it`; default `en`; set in onboarding step 1 (f-006) |
| `trade` | string | The client's trade, chosen at registration; selects the sample data set |
| `entity_type` | string | `individual` / `business` |
| `social_facebook` | string | |
| `social_instagram` | string | |
| `social_x` | string | |
| `social_linkedin` | string | |
| `accreditations` | string | |
| `google_maps_embed_url` | string | Map on Contact and in the footer; empty hides the map |
| `home_video_url` | string | Homepage video; empty hides the section |
| `home_video_type` | string | `youtube` / `vimeo` / `dailymotion` / `direct`, detected on save |
| `services_video_url` | string | Services page video; empty hides the section |
| `services_video_type` | string | As `home_video_type` |
| `palette` | string | `default` / `professional_blue` / `warm_coral` / `calm_teal` / `sophisticated_purple` / `sky_blue` / `forest_green` / `desert_rose`; default `professional_blue` |
| `palette_updated_at` | datetime | |
| `homepage_template` | string | `classic` / `services` / `booking` / `minimalist` |
| `blog_list_view` | string | `tiled` / `list` |
| `enable_comments` | bool | Blog comments on or off |
| `tax_country` | string | ISO 3166-1 alpha-2; confirmed once at onboarding |
| `home_tax_registered` | string | `yes` / `no`; whether the business is tax-registered in `tax_country`; answered at onboarding (`stripe-config` section 7.4) |
| `rate_source` | string | `hmrc_monthly` / `boc_daily` / `ecb_daily`; from `tax_country`, fixed |
| `rate_timing` | string | From `tax_country`, fixed |
| `storefront_currency_mode` | string | `system` / `single` / `region` |
| `storefront_currency` | string | For `single`: the nominated currency |
| `storefront_rounding` | string | Commercial rounding rule |
| `storefront_margin_percent` | number | Commercial margin on conversion; default `0` |
| `tax_label` | string | e.g. `VAT`, `GST`, `Sales Tax` |
| `tax_registration_number` | string | Shown on invoices when set |
| `default_payment_terms_days` | number | Default for new invoices; `0` = due on receipt |
| `cancellation_window_hours` | number | How long before a booking a customer may cancel and have a package session returned |
| `onboarding_status` | string | `in_progress` / `completed` |
| `onboarding_completed` | bool | |
| `onboarding_completed_at` | datetime | |
| `legal_compliance_enabled` | bool | Legal Compliances switch; cannot be switched off once on |
| `referral_banner_in_emails` | bool | The referral kit's email banner is added to the client's campaign emails, sequences and broadcasts (f-013); default False |
| `referral_badge_on` | bool | The referral kit's badge shows in the public website's footer (f-013); default False |
| `referral_popup_on` | bool | The referral kit's pop-up shows on the public website (f-013); default False |
| `legal_compliance_enabled_at` | datetime | |
| `legal_ack_accepted` | bool | Recorded once, cannot be reversed |
| `legal_ack_accepted_at` | datetime | |
| `data_governance_ack_accepted` | bool | Recorded once, cannot be reversed |
| `data_governance_ack_accepted_at` | datetime | |
| `audience` | string | |
| `tone` | string | `warm` / `formal` / `concise` / `technical` |
| `signature` | string | |
| `prohibited_claims` | simpleObject | List of strings |
| `lead_rules` | simpleObject | Qualified, urgent and decline rules |
| `email_domain` | string | Verified sending domain, or empty |
| `email_from_address` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

## `config`
Key–value settings.

| Column | Type | Notes |
|---|---|---|
| `key` | string | Unique |
| `value` | simpleObject | |
| `category` | string | `features` / `content` / `sequence` / `integration` |
| `approval_mode` | string | `draft_only` / `approve_before_send` / `autonomous_low_risk` |
| `followup_delay_hours` | number | |
| `followup_max_attempts` | number | |
| `ai_preset` | string | `fast` / `balanced` / `premium` |
| `ai_monthly_ceiling` | number | In the currency of the client's OpenRouter account |
| `ai_month_spend` | number | Reset on the first day of each month |
| `ai_fallback_active` | bool | True when draft-only fallback is in force (f-032) |
| `natural_voice_name` | string | The Amazon Polly neural voice the client chose, from the voices of the application's language (decision 21) |
| `allowed_origins` | simpleObject | Website domains allowed to use the embeds |
| `whatsapp_available` | bool | Set by Mgmt for every instance at once (f-046, `mb-5-mgmt` f-077) |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | |
| `updated_by` | link → users | |

**Keys:**

| Key | Category | Value |
|---|---|---|
| `marketing_enabled` | features | bool |
| `blog_enabled` | features | bool |
| `home_config` | content | Homepage sections (UF-17) |
| `invoice_sequence` | sequence | Last invoice number used this year: `{"year": 2026, "last": 41}` |
| `quote_sequence` | sequence | As above, for `QT-` numbers |
| `booking_sequence` | sequence | As above, for `BK-` numbers |
| `order_sequence` | sequence | As above, for `ORD-` numbers |
| `r2_bucket` | integration | Bucket name and endpoint; the keys are in the Vault |
| `mgmt_endpoint` | integration | Mgmt's base address |
| `ses` | integration | SES region, tenant name, configuration set and the S3 prefix for received email; the keys are in the Vault |
| `demo_mode` | features | bool; True only in the demo apps (f-014) |
| `legal_versions` | content | The published version of each legal document: `{"privacy_policy": 3, "t_and_c": 2, "cookie_policy": 1}`; raised by one at each publish (f-026) |

Sequence keys are read and incremented inside a transaction, so that no number repeats or is skipped.
