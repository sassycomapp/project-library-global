---
title: "authoritative-schema"
doc-id: "mb-8b83e940"
updated: "2026-12-13"
---
# Mybizz — Authoritative Database Schema

Every table and column of every Mybizz application: name, type and allowed values.

**Authority:** this document is the single home of the schema of every Mybizz application (Mybizz-FDA, Mybizz-Subs, Mybizz-CS and Mybizz-Ecom). Each application applies the tables and columns it needs and records them in its own schema scope file, `docs-local/{slug}-schema-scope.md` of its project library. A table or column that no application uses does not belong here. Feature numbers are those of `mybizz-feature-register.md`: global features `G-nn`, and each application's own features `FDA-nn`, `SUB-nn`, `CS-nn` and `SHOP-nn`. A table belongs to the feature that its section names. After go-live, a release only adds tables and optional columns (`spec-deployment.md`, section 5). The changes that bring each App 1's tables to this schema are in that application's `schema-migration-log.md`.

**Total tables:** 132
**Platform:** Anvil Data Tables. Every table has `client: none` and `server: full`: the browser never reads a table directly; server functions return rows and results.

---

## Rules

- **One instance, one client.** No table carries a client or instance column; isolation comes from the instance (reference section 3).
- **UTC.** Every `datetime` is stored in UTC and shown in `business_profile.timezone` (an IANA time zone).
- **Currencies (G-34).** One system currency (`business_profile.system_currency`), derived from `tax_country` at onboarding and fixed, for books, reports and tax returns. The client prices every service and package in the system currency, excluding tax. The storefront displays and charges in the system currency, one nominated currency, or the currency of the customer's region, converted daily at the official rate with the client's rounding and margin. Customer records (`bookings`, `service_orders`, `quotes`, `invoice`, `payments`) carry that currency in `currency`. Invoices and Credit Notes are valued in the system currency at the official rate on issue; payments at the amount actually received; the difference is a realised exchange gain or loss. Refunds are paid in the currency the customer paid in.
- **Money in minor units.** Every amount is stored as a whole number of minor units (ISO 4217) of the currency named on the record (the system currency where no currency is named), as [[[default:specifications-global/spec-anvil-platform-standards|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) requires: Anvil's `number` column is floating-point, so decimal amounts would round wrongly. Amounts are converted to the currency's units only for display. Exchange rates and tax rates are stored as exact strings.
- **Never deleted.** Rows of `bookings`, `service_orders`, `invoice`, `payments`, `quotes` and `expenses` are never deleted; their status changes. `credit_notes`, `credit_note_items`, `exchange_rates` and `financial_audit_log` are append-only.
- **One-way links.** No financial table links to a booking, order or package; those records link to the financial tables.
- **History outside the tables.** Backups, history, webhook payloads, audit entries older than 30 days, email bodies older than 90 days, email attachments and expense receipts are kept in the client's R2 bucket (G-08).
- **Credentials only in the Vault**, encrypted.
- **Names** follow [[[default:specifications-global/spec-nomenclature|Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md). A link column is named `{target}_id`, or in the plural for a multiple link. A link to a practitioner (a team member who delivers services) is always `practitioner_id`. A link to a bookable room or piece of equipment is always `resource_id`.
- **Allowed values** are lowercase strings, written in this document as `value1` / `value2`. Code compares against these exact strings.
- **Standard columns.** Every table has `created_at`. Every table whose rows are edited after creation has `updated_at`. Every core table (one holding a business record a client works with) has `metadata`, a simpleObject for client-level attributes; `bookings.metadata` holds the client-defined intake answers.

### Rules of Mybizz-FDA

- **One instance, one client.** No table carries a client or workspace column.
- **UTC.** Every `datetime` is stored in UTC and shown in `business_profile.timezone` (an IANA time zone).
- **Nothing overwritten.** Rows of `messages` are never edited after they are received, sent or approved, and never deleted while the contact exists; only their status columns change (Hard Rule 5).
- **A name on every action.** Every row that records an action carries the user who took it, or the actor `ai` or `system` (Hard Rule 6).
- **History outside the tables.** `activity_log` and `webhook_log` rows older than 30 days, backups and exports are kept in the client's R2 bucket (G-08).
- **Credentials only in the Vault**, encrypted ([[[default:specifications-global/spec-vault-system]]](C:/dev/project-library-global/specifications-global/spec-vault-system.md)).
- **Names** follow [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md). A link column is named `{target}_id`, or in the plural for a multiple link.
- **Allowed values** are lowercase strings, written here as `value1` / `value2`. Code compares against these exact strings.
- **Standard columns.** Every table has `created_at`. Every table whose rows are edited after creation has `updated_at`. Every core table has `metadata` (`simpleObject`).

### Rules of Mybizz-Ecom

- **The common rules apply.** One instance per client, UTC datetimes, money in whole cents of the currency named on the record, credentials only in the Vault, and the naming and standard columns of [[[default:specifications-global/spec-nomenclature|Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md).
- **One direction.** A shop table may link to a common table. No common table links to a shop table. Where a shop record needs a common record (a payment, an invoice, a contact), the shop table holds the link.
- **Currencies.** One system currency, derived from the tax country at onboarding and fixed, for books, reports and tax returns; the client prices every product once, in the system currency; the storefront shows and charges the system currency, one nominated currency, or the currency of the customer's region; refunds are paid in the currency the customer paid in.
- **Display prices.** Product prices, delivery charges, fixed-amount discounts and minimum order amounts are set in the system currency and converted for display at the official rate, with the client's rounding and margin.
- **The books.** Carts, orders, refunds and gift cards carry the customer's `currency`, and the amounts of those records are in that currency. Each order's `system_amount` is the sum of the `system_amount` of the order's payments less refunds, as Stripe reports the payments through the common `payments` table. Accounts, reports and performance figures use the system currency only.
- **Snapshots.** An order line stores the product title, variant title, SKU, unit price and tax rate as these were when the order was placed. Later changes to the product never change a placed order.
- **Never deleted.** Rows of `shop_orders`, `order_items`, `shipments`, `returns`, `stock_movements` and `discount_redemptions` are never deleted; the row's status changes. A product, variant or discount that has been sold or used is archived, never deleted.
- **Stock changes in transactions.** Every change to `stock_levels` runs inside one Anvil Data Tables transaction together with the `stock_movements` or `stock_reservations` row that explains the change, so stock can never be sold twice.
- **Customers are contacts.** A shop customer is one row of the common `contacts` table ([[[default:adr-global/adr-single-contacts-table|Single Contacts Table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md)), created or matched by email at checkout.

### Parties of Mybizz-Ecom

Every document of the shop names the parties by these terms only.

| Party | Who |
|---|---|
| Mybizz | The business that provides the shop application to clients |
| Client | The business that subscribes to Mybizz and runs the shop |
| Team member | A person who works for the client and signs in to the client's application; the Owner and the Managers are team members |
| Customer | A person or a business that buys from the client's shop. A private customer buys as a private person (a consumer, in law); a business customer buys for a business |
| Provider | An outside service the client connects with the client's own account: the payment provider Stripe, the tax provider Stripe Tax, and the shipping aggregator Easyship |

### Column types

| Type | Holds |
|---|---|
| `string` | Text |
| `number` | A number |
| `bool` | True or False |
| `date` | A date without time |
| `datetime` | A date and time, UTC |
| `media` | A file |
| `simpleObject` | A list or dictionary (JSON) |
| `link → table` | One row of `table` (`link_single`) |
| `links → table` | Several rows of `table` (`link_multiple`) |

---

## Table Groups

| Group | Tables | Count |
|---|---|---|
| Core and configuration | `activity_log`, `business_profile`, `config`, `email_config`, `files`, `payment_config`, `rate_limits`, `sample_rows`, `theme_config`, `users`, `vault`, `ai_usage` | 12 |
| Services and bookings | `services`, `resources`, `group_sessions`, `availability_rules`, `availability_exceptions`, `booking_metadata_schemas`, `bookings`, `recurring_series`, `calendar_connections` | 9 |
| Orders and packages | `service_orders`, `packages`, `customer_packages` | 3 |
| Finance | `invoice`, `invoice_items`, `credit_notes`, `credit_note_items`, `payments`, `exchange_rates`, `financial_audit_log`, `time_entries`, `expenses`, `expense_categories` | 10 |
| CRM and marketing | `contacts`, `contact_counter`, `contact_events`, `contact_submissions`, `segments`, `tasks`, `leads`, `lead_captures`, `email_campaigns`, `contact_campaigns`, `automation_rules`, `automation_runs` | 12 |
| Sales | `companies`, `deals`, `quotes`, `quote_items` | 4 |
| Email and webhooks | `email_templates`, `email_log`, `webhook_log`, `email_addresses`, `email_messages`, `email_suppressions` | 6 |
| Content and policy | `blog_categories`, `blog_posts`, `blog_comments`, `landing_pages`, `pages`, `privacy_policy`, `t_and_c`, `cookie_policy`, `consents` | 9 |
| Reviews | `reviews`, `testimonials` | 2 |
| Summary and health | `daily_summary`, `service_performance`, `practitioner_performance`, `campaign_metrics`, `health_log`, `error_log`, `plan_summary` | 7 |
| Notifications | `notifications`, `user_preferences`, `delivery_logs` | 3 |
| Conversations and knowledge (Mybizz-FDA) | `channel_status`, `faqs`, `saved_replies`, `notes`, `messages`, `pending_bursts`, `webchat_sessions`, `action_queue` | 8 |
| Selling: Settings (Mybizz-Subs, Mybizz-CS and Mybizz-Ecom) | `shop_settings`, `shop_counters` | 2 |
| Shipping (Mybizz-Subs and Mybizz-Ecom) | `courier_connections`, `shipments`, `shipment_items` | 3 |
| Ecom: Product feeds | `product_feeds` | 1 |
| Selling: Catalogue (Mybizz-Subs, Mybizz-CS and Mybizz-Ecom) | `products`, `product_options`, `product_option_values`, `product_variants`, `product_images`, `product_categories`, `product_collections` | 7 |
| Ecom: Pricing | `price_lists`, `price_list_prices` | 2 |
| Selling: Stock (Mybizz-Subs, Mybizz-CS and Mybizz-Ecom) | `stock_locations`, `stock_levels`, `stock_reservations`, `stock_movements` | 4 |
| Ecom: Zones, tax and delivery | `sales_zones`, `consumer_rule_sets`, `shipping_options` | 3 |
| Ecom: Cart | `carts`, `cart_items` | 2 |
| Selling: Orders (Mybizz-Subs, Mybizz-CS and Mybizz-Ecom) | `shop_orders`, `order_items`, `order_disputes` | 3 |
| Ecom: Returns | `returns`, `return_items` | 2 |
| Ecom: Discounts | `discounts`, `discount_redemptions` | 2 |
| Ecom: Gift cards | `gift_cards`, `gift_card_transactions` | 2 |
| Ecom: Reviews and performance | `product_reviews`, `product_performance` | 2 |
| Ecom: Shop policies | `returns_policy`, `delivery_policy` | 2 |
| Subscriptions (Mybizz-Subs) | `membership_plans`, `memberships`, `membership_events`, `membership_charges`, `box_contents`, `member_content`, `courses`, `course_lessons`, `lesson_progress`, `member_checkins` | 10 |
| **Total** | | **132** |

---

## 1. Core and Configuration

### 1.1 `activity_log`
The audit trail (G-01, G-08). The last 30 days stay here; older rows are moved to R2 nightly.

**Used by every Mybizz application.**

| Column | Type | Notes |
|---|---|---|
| `actor` | string | `user` / `ai` / `system` |
| `user_id` | link → users | Who acted, when `actor` is `user` |
| `action_type` | string | e.g. `login`, `role_changed`, `vault_opened`, `payment_recorded`, `booking_created`, `booking_cancelled`, `reply_approved`, `reply_sent`, `contact_opted_out`, `setting_changed` |
| `object_type` | string | The kind of record acted on, e.g. `contact` / `lead` / `message` / `booking` / `invoice` / `setting` / `channel` / `user` |
| `object_id` | string | |
| `description` | string | Readable description; redacted; never prompt or AI text |
| `metadata` | simpleObject | Row ids and context; never credentials or personal data beyond ids |
| `created_at` | datetime | |
| `ip_address` | string | |

### 1.2 `business_profile`
One row: the client's business.

**Also used by Mybizz-FDA.**
Columns that only one application uses are named in that application's schema scope file.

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
| `system_currency` | string | ISO 4217; set at onboarding; fixed once confirmed (G-34) |
| `app_language` | string | `en` / `fr` / `pt` / `es` / `de` / `it`; default `en`; set in onboarding step 1 (G-06) |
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
| `referral_banner_in_emails` | bool | The referral kit's email banner is added to the client's campaign emails, sequences and broadcasts (G-13); default False |
| `referral_badge_on` | bool | The referral kit's badge shows in the public website's footer (G-13); default False |
| `referral_popup_on` | bool | The referral kit's pop-up shows on the public website (G-13); default False |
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

### 1.3 `config`
Key–value settings.

**Also used by Mybizz-FDA.**
Columns that only one application uses are named in that application's schema scope file.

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
| `ai_fallback_active` | bool | True when draft-only fallback is in force (G-32) |
| `natural_voice_on` | bool | CS-05 |
| `natural_voice_name` | string | One of Groq's stock voices |
| `allowed_origins` | simpleObject | Website domains allowed to use the embeds |
| `whatsapp_available` | bool | Set by App 5 (G-28) |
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
| `mgmt_endpoint` | integration | App 5's base address |
| `ses` | integration | SES region, tenant name, configuration set and the S3 prefix for received email; the keys are in the Vault |
| `demo_mode` | features | bool; True only in the demo apps (G-14) |
| `legal_versions` | content | The published version of each legal document: `{"privacy_policy": 3, "t_and_c": 2, "cookie_policy": 1}`; raised by one at each publish (G-26) |

Sequence keys are read and incremented inside a transaction, so that no number repeats or is skipped.

### 1.4 `email_config`
One row: the email settings of the client's domain (G-18, `spec-team-inbox.md`).

| Column | Type | Notes |
|---|---|---|
| `domain` | string | The client's own domain, e.g. `abc.com` |
| `ses_tenant` | string | The client's SES tenant |
| `default_from_address_id` | link → email_addresses | Sender of confirmations, reminders, invoices and receipts |
| `dns_verified` | bool | Every record of the domain step is live |
| `dkim_verified` | bool | |
| `mail_from_verified` | bool | |
| `mx_verified` | bool | Receiving into the Team Inbox is on |
| `verified_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 1.5 `files`
Files held by the instance: the media library, order briefs and deliveries.

| Column | Type | Notes |
|---|---|---|
| `path` | string | |
| `file` | media | |
| `file_version` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 1.6 `payment_config`
One row: payment gateways (G-32). Secret keys are in the Vault.

| Column | Type | Notes |
|---|---|---|
| `test_mode` | bool | Test or live, for the card gateway |
| `stripe_publishable_key` | string | Public key |
| `stripe_connected` | bool | |
| `stripe_connected_at` | datetime | |
| `stripe_account_id` | string | `acct_…`; from Stripe |
| `stripe_account_country` | string | ISO 3166-1 alpha-2; from Stripe |
| `stripe_default_currency` | string | ISO 4217, lower case as Stripe returns it; from Stripe |
| `stripe_charges_enabled` | bool | From Stripe |
| `stripe_payouts_enabled` | bool | From Stripe |
| `stripe_requirements_due` | simpleObject | List of Stripe requirement codes; from Stripe |
| `stripe_tax_status` | string | `active` / `pending`; from Stripe Tax settings |
| `stripe_tax_registrations` | simpleObject | List of `{country, state, status, active_from, expires_at}`; from Stripe Tax |
| `stripe_webhook_endpoint_id` | string | Endpoint of the current mode |
| `card_payment_available` | bool | All availability conditions of `stripe-config` section 6 hold |
| `card_payment_failed_condition` | string | First failed condition, `A-1` to `A-7`; empty when available |
| `stripe_status_checked_at` | datetime | Last refresh from Stripe |
| `stripe_status_error` | string | Last Stripe API error |
| `configured_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 1.7 `rate_limits`
Counters for rate limiting, sign-in lockout and the Vault lock.

| Column | Type | Notes |
|---|---|---|
| `identifier` | string | e.g. `signin:{email}`, `ip:{address}`, `vault:{user row id}` |
| `count` | number | Attempts in the current window |
| `reset_time` | datetime | When the counter or lock ends; for `vault:` 15 minutes after the 5th wrong code |
| `last_request` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 1.8 `sample_rows`
Every row of sample data (`spec-ai-implementation.md`, Sample Data). Empty once the Owner clears the sample data.

| Column | Type | Notes |
|---|---|---|
| `table_name` | string | |
| `row_id` | string | The row's Anvil id |
| `created_at` | datetime | |

### 1.9 `theme_config`
One row: the public website's header style (Settings → Theme). Colours come from the palette.

| Column | Type | Notes |
|---|---|---|
| `header_style` | string | |
| `updated_at` | datetime | |
| `created_at` | datetime | When the row was created |

### 1.10 `users`
Every user: team members and customers. Extends the Anvil Users service.

**Also used by Mybizz-FDA.**
Columns that only one application uses are named in that application's schema scope file.

| Column | Type | Notes |
|---|---|---|
| `email` | string | Unique; Anvil-managed |
| `enabled` | bool | Anvil-managed |
| `password_hash` | string | Anvil-managed |
| `n_password_failures` | number | Anvil-managed |
| `confirmed_email` | bool | Anvil-managed |
| `email_confirmation_key` | string | Anvil-managed |
| `signed_up` | datetime | Anvil-managed |
| `last_login` | datetime | Anvil-managed |
| `remembered_logins` | simpleObject | Anvil-managed |
| `mfa` | simpleObject | Anvil-managed; the user's two-factor sign-in methods |
| `full_name` | string | |
| `phone` | string | |
| `role` | string | `owner` / `manager` / `admin` / `staff` / `customer` |
| `account_status` | string | `active` / `deactivated`; a deactivated user cannot sign in |
| `is_practitioner` | bool | Delivers services and has a calendar (Staff, and an Owner or Manager who also delivers) |
| `photo` | media | Practitioner photo, shown in the booking flow |
| `specialisations` | string | Practitioner specialisations, shown in the booking flow |
| `contact_id` | link → contacts | For a customer: the customer's contact record |
| `permissions` | simpleObject | Extra permission flags within the role |
| `preferences` | simpleObject | `{"tooltips": bool, "morning_briefing": bool}` |
| `is_demo_visitor` | bool | A demo app sign-in, removed at the nightly reset (G-14) |
| `language` | string | Screen language code, default `en` |
| `tooltips_on` | bool | G-18 |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 1.11 `vault`
Every credential, encrypted with `encryption_key` by `vault_service` (G-02).

**Also used by Mybizz-FDA.**
Columns that only one application uses are named in that application's schema scope file.

| Column | Type | Notes |
|---|---|---|
| `name` | string | Unique |
| `value` | string | Encrypted |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `updated_by` | link → users | |

**Names:** `stripe_secret_key_live`, `stripe_secret_key_test`, `stripe_webhook_secret_live`, `stripe_webhook_secret_test`, `aws_access_key_id`, `aws_secret_access_key`, `ses_smtp_password`, `r2_access_key_id`, `r2_secret_access_key`, `mgmt_bearer_token`, `vault_totp_secret`.

### 1.12 `ai_usage`
Every AI call (G-22). Platform applications report the totals to App 5; Mybizz-FDA shows them to the Owner against the monthly spending ceiling.

| Column | Type | Values / notes |
|---|---|---|
| `purpose` | string | The assist or task, e.g. `classify_draft` / `followup` / `webchat` / `transcribe` / `speech` / `blog_draft` |
| `practitioner` | string | `mybizz` (Mybizz's keys through App 5) / `openrouter` (the client's own key) / `groq` |
| `model` | string | |
| `input_tokens` | number | |
| `output_tokens` | number | |
| `cost` | number | Estimated, in minor units of USD as the practitioner prices it |
| `outcome` | string | `ok` / `invalid_output` / `practitioner_error` |
| `created_at` | datetime | |

---

## 2. Services and Bookings

### 2.1 `services`
The service catalogue (CS-01).

**Also used by Mybizz-FDA.**
Columns that only one application uses are named in that application's schema scope file.

| Column | Type | Notes |
|---|---|---|
| `service_id` | string | Unique id |
| `name` | string | |
| `slug` | string | Unique; public address `/services/{slug}` |
| `description` | string | |
| `category` | string | |
| `pricing_model` | string | `duration` (time slots) / `unit` (delivered work, ordered, no slot) |
| `price` | number | In the system currency, excluding tax |
| `duration_minutes` | number | For `duration` services |
| `hourly_rate` | number | Default rate for time entries, in the system currency |
| `practitioners` | links → users | Practitioners who deliver the service |
| `meeting_types` | simpleObject | List of `at_business` / `at_customer` / `video` / `phone` |
| `travel_buffer_minutes` | number | Before and after a booking at the customer's location |
| `buffer_minutes` | number | Kept free after every booking of the service |
| `is_group` | bool | Booked by places in a group session |
| `required_resources` | links → resources | A booking needs one of these free; empty = none needed |
| `payment_option` | string | `full` / `deposit` / `on_the_day` / `invoice` |
| `deposit_amount` | number | For `deposit`, in the system currency |
| `tax_code` | string | Stripe tax code |
| `free_cancel_hours` | number | Hours before start for free cancellation |
| `refund_percentage` | number | Refunded after that point |
| `no_show_forfeit_deposit` | bool | Default True |
| `payment_terms_days` | number | For `invoice`; empty = `business_profile.default_payment_terms_days` |
| `intake_schema_id` | link → booking_metadata_schemas | Intake form; empty = none |
| `images` | simpleObject | List of image addresses |
| `video_url` | string | Empty hides the video |
| `video_type` | string | `youtube` / `vimeo` / `dailymotion` / `direct` |
| `is_active` | bool | Only active services are public |
| `from_price` | string | Price text as the client approves it, e.g. "from £300" |
| `delivery_expectation` | string | |
| `ideal_client` | string | |
| `qualifying_questions` | simpleObject | List of strings |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 2.2 `resources`
Rooms and equipment that can be booked (G-31).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `resource_type` | string | `room` / `equipment` |
| `description` | string | |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 2.3 `group_sessions`
Sessions of a group service (G-31, UF-07).

| Column | Type | Notes |
|---|---|---|
| `service_id` | link → services | A service with `is_group` |
| `practitioner_id` | link → users | |
| `resource_id` | link → resources | Optional |
| `start_datetime` | datetime | |
| `end_datetime` | datetime | |
| `place_limit` | number | |
| `places_taken` | number | Updated in the same call as each booking and cancellation |
| `location` | string | For an in-person session |
| `call_link` | string | For an online session |
| `status` | string | `scheduled` / `completed` / `cancelled` |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 2.4 `availability_rules`
Weekly hours. A row with no practitioner is the business's opening hours.

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | Empty = the business |
| `day_of_week` | number | `0` Monday to `6` Sunday |
| `start_time` | string | `HH:MM`, business time zone |
| `end_time` | string | `HH:MM` |
| `is_active` | bool | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 2.5 `availability_exceptions`
Blocked dates and one-off changes. A row with no practitioner applies to the whole business.

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | Empty = the business |
| `exception_date` | date | |
| `start_time` | string | `HH:MM`; empty = the whole day |
| `end_time` | string | `HH:MM` |
| `is_available` | bool | False = blocked |
| `reason` | string | Shown on the calendar as the block's title |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 2.6 `booking_metadata_schemas`
Intake forms.

| Column | Type | Notes |
|---|---|---|
| `schema_name` | string | |
| `booking_type` | string | `appointment` / `order` |
| `field_definitions` | simpleObject | Fields, types, labels, required flags |
| `is_active` | bool | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 2.7 `bookings`
Appointments and group places (G-31).

| Column | Type | Notes |
|---|---|---|
| `booking_id` | string | Unique id |
| `booking_number` | string | `BK-{year}-{sequence}` |
| `contact_id` | link → contacts | |
| `service_id` | link → services | |
| `practitioner_id` | link → users | |
| `resource_id` | link → resources | The room or equipment reserved; empty = none |
| `group_session_id` | link → group_sessions | For a group booking |
| `places` | number | Places booked in a group session; `1` otherwise |
| `customer_package_id` | link → customer_packages | When a package session is used |
| `recurring_series_id` | link → recurring_series | When part of a recurring booking |
| `lead_id` | link → leads | Mybizz-FDA: the lead the meeting was booked for |
| `booking_type` | string | `appointment` / `group` |
| `meeting_type` | string | `at_business` / `at_customer` / `video` / `phone` |
| `customer_address` | simpleObject | For `at_customer` |
| `call_link` | string | For `video` |
| `status` | string | `pending` / `confirmed` / `completed` / `no_show` / `cancelled` |
| `start_datetime` | datetime | |
| `end_datetime` | datetime | |
| `travel_before_minutes` | number | For `at_customer` |
| `travel_after_minutes` | number | For `at_customer` |
| `currency` | string | The display currency the customer pays in |
| `total_price` | number | In `currency` |
| `payment_option` | string | `none` (no charge: Mybizz-FDA meetings and free consultations) / `full` / `deposit` / `on_the_day` / `invoice` / `package` / `membership` (Mybizz-Subs booking allowance) |
| `deposit_amount` | number | For `deposit`, in `currency` |
| `payment_status` | string | `none` / `unpaid` / `deposit_paid` / `paid` / `pay_on_day` / `invoiced` / `package` / `membership` / `refunded` |
| `hold_expires_at` | datetime | For `pending`: 15 minutes after creation |
| `special_requests` | string | |
| `metadata` | simpleObject | Intake form answers |
| `source` | string | Where the customer came from (blog, landing page, social, direct) |
| `reminder_24h_sent_at` | datetime | Set when sent, so it is sent once |
| `reminder_1h_sent_at` | datetime | Set when sent |
| `cancelled_at` | datetime | |
| `google_event_id` | string | The event written to the practitioner's Google Calendar, when connected |
| `invoice_ids` | links → invoice | Invoices issued for this record |
| `payment_ids` | links → payments | Payments, refunds and chargebacks |
| `credit_note_ids` | links → credit_notes | Credit Notes |
| `created_at` | datetime | |
| `updated_at` | datetime | |

Status lifecycle: `DESIGN.md`, Booking Status Lifecycle.

### 2.8 `recurring_series`
A recurring booking's pattern (G-31).

| Column | Type | Notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `service_id` | link → services | |
| `practitioner_id` | link → users | |
| `pattern` | string | `weekly` / `fortnightly` / `monthly` |
| `start_date` | date | |
| `end_date` | date | Empty = until cancelled |
| `status` | string | `active` / `ended` / `cancelled` |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 2.9 `calendar_connections`
A team member's Google Calendar (G-31). Busy times block the team member's availability; bookings are written to the calendar. Tokens are in the Vault.

| Column | Type | Notes |
|---|---|---|
| `user_id` | link → users | |
| `google_calendar_id` | string | |
| `connected` | bool | |
| `sync_token` | string | Google's incremental sync token |
| `watch_channel_id` | string | Google push-notification channel |
| `watch_expires_at` | datetime | Renewed before expiry by a scheduled task |
| `last_synced_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 3. Orders and Packages

### 3.1 `service_orders`
Orders for delivered work (CS-02).

| Column | Type | Notes |
|---|---|---|
| `order_number` | string | `ORD-{year}-{sequence}` |
| `contact_id` | link → contacts | |
| `service_id` | link → services | A `unit` service |
| `practitioner_id` | link → users | Who delivers; optional |
| `brief` | string | |
| `brief_files` | links → files | Customer's attachments |
| `status` | string | `ordered` / `in_progress` / `delivered` / `cancelled` |
| `currency` | string | The display currency the customer pays in |
| `total_price` | number | In `currency` |
| `payment_option` | string | `full` / `deposit` / `invoice` |
| `payment_status` | string | `unpaid` / `deposit_paid` / `paid` / `invoiced` / `refunded` |
| `delivery_message` | string | |
| `delivery_files` | links → files | |
| `ordered_at` | datetime | |
| `started_at` | datetime | |
| `delivered_at` | datetime | |
| `invoice_ids` | links → invoice | Invoices issued for this record |
| `payment_ids` | links → payments | Payments, refunds and chargebacks |
| `credit_note_ids` | links → credit_notes | Credit Notes |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 3.2 `packages`
Package definitions (CS-03).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `description` | string | |
| `service_id` | link → services | |
| `session_count` | number | |
| `price` | number | In the system currency, excluding tax |
| `tax_code` | string | Stripe tax code |
| `expiry_days` | number | Days from purchase |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 3.3 `customer_packages`
A customer's purchased package (CS-03).

| Column | Type | Notes |
|---|---|---|
| `package_id` | link → packages | |
| `contact_id` | link → contacts | |
| `sessions_total` | number | |
| `sessions_remaining` | number | Changed in the same call as each booking and cancellation |
| `purchased_at` | datetime | |
| `expires_at` | datetime | |
| `expiry_notice_sent_at` | datetime | |
| `status` | string | `active` / `used` / `expired` / `cancelled` |
| `invoice_ids` | links → invoice | Invoices issued for this record |
| `payment_ids` | links → payments | Payments, refunds and chargebacks |
| `credit_note_ids` | links → credit_notes | Credit Notes |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

---

## 4. Finance

### 4.1 `invoice`
Invoices (G-32).

| Column | Type | Notes |
|---|---|---|
| `invoice_id` | string | Unique id |
| `invoice_number` | string | `INV-{year}-{sequence}` |
| `contact_id` | link → contacts | |
| `invoice_date` | datetime | Issue date |
| `issued_at` | datetime | When the invoice was issued (UTC); empty while draft |
| `payment_terms_days` | number | `0` = due on receipt |
| `due_date` | datetime | `invoice_date` + `payment_terms_days` |
| `subtotal_amount` | number | Sum of line totals before tax |
| `discount_amount` | number |  |
| `tax_amount` | number | From Stripe Tax |
| `total_amount` | number | Total charged |
| `amount_paid` | number | Sum of succeeded payments less refunds, in `currency` |
| `currency` | string | The currency of every amount on the invoice |
| `system_amount` | number | Total in the system currency at `exchange_rate`; locked at issue |
| `exchange_rate` | string | Official rate at issue |
| `exchange_rate_source` | string | `rate_source` used |
| `tax_amount_system` | number | Tax total in the system currency; locked at issue |
| `tax_calculation_id` | string | Stripe Tax |
| `tax_transaction_id` | string | Stripe Tax |
| `customer_tax_id` | string | Validated by Stripe Tax |
| `reverse_charge` | bool |  |
| `supply_date` | date |  |
| `status` | string | `draft` / `sent` / `partially_paid` / `paid` / `overdue` / `cancelled` (drafts only); an issued invoice never changes except `status`, `amount_paid` and its timestamps |
| `sent_at` | datetime | |
| `paid_at` | datetime | |
| `overdue_reminder_sent_at` | datetime | |
| `pdf_r2_key` | string | Private R2 |
| `einvoice_xml_r2_key` | string | EN 16931 XML, when `customer_tax_id` is set |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

Status lifecycle: `DESIGN.md`, Invoice Status Lifecycle.

### 4.2 `invoice_items`
Invoice lines.

| Column | Type | Notes |
|---|---|---|
| `invoice_id` | link → invoice | |
| `line_type` | string | `service` / `goods` / `delivery` / `package` |
| `item_type` | string | `service` / `physical` / `digital`; sets the default Stripe tax code of the line (`adr-explicit-product-tax-code-per-catalog-item`) |
| `description` | string |  |
| `quantity` | number | |
| `unit_price` | number | |
| `discount_amount` | number |  |
| `tax_code` | string |  |
| `tax_rate` | string |  |
| `tax_amount` | number |  |
| `line_total` | number |  |
| `time_entry_id` | link → time_entries | When the line came from a time entry |
| `sort_order` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 4.2a `credit_notes`
Corrections to issued invoices. Append-only.

| Column | Type | Notes |
|---|---|---|
| `credit_note_number` | string | `CN-{year}-{sequence}` |
| `original_invoice_id` | link → invoice |  |
| `currency` | string | As the invoice |
| `subtotal_amount` | number |  |
| `tax_amount` | number |  |
| `total_amount` | number |  |
| `exchange_rate` | string | Copied from the invoice |
| `system_amount` | number |  |
| `tax_amount_system` | number |  |
| `tax_reversal_id` | string | Stripe Tax |
| `reason` | string |  |
| `issued_at` | datetime |  |
| `pdf_r2_key` | string | Private R2 |
| `created_at` | datetime |  |
| `metadata` | simpleObject |  |

### 4.2b `credit_note_items`
Credit Note lines. Append-only.

| Column | Type | Notes |
|---|---|---|
| `credit_note_id` | link → credit_notes |  |
| `original_invoice_item_id` | link → invoice_items |  |
| `line_type` | string |  |
| `description` | string |  |
| `quantity` | number |  |
| `unit_amount` | number |  |
| `tax_code` | string |  |
| `tax_rate` | string |  |
| `tax_amount` | number |  |
| `line_total` | number |  |
| `created_at` | datetime |  |

### 4.3 `payments`
Every payment, refund and chargeback (G-32).

| Column | Type | Notes |
|---|---|---|
| `kind` | string | `payment` / `refund` / `chargeback` |
| `invoice_id` | link → invoice | |
| `contact_id` | link → contacts | |
| `method` | string | `stripe` (Stripe Checkout by card, online or by QR code) / `direct_debit` (Stripe Direct Debit: Bacs, SEPA, ACH or pre-authorised debit; Mybizz-Subs memberships only) / `bank_transfer` / `cash` |
| `amount` | number | In `currency`: what the customer paid, or what the customer received back |
| `currency` | string | The customer's currency |
| `system_amount` | number | The amount actually received or paid out: Stripe balance transaction, or entered for a manual payment |
| `actual_rate` | string |  |
| `realised_fx_gain_loss` | number | Zero in the system currency |
| `status` | string | `pending` / `succeeded` / `awaiting_conversion` / `failed` |
| `gateway_reference` | string | The gateway's transaction id; empty for manual |
| `fee` | number | Stripe's fee, in the system currency; empty for manual |
| `balance_transaction_id` | string |  |
| `payout_id` | string |  |
| `original_payment_id` | link → payments | For a refund or chargeback |
| `recorded_by` | link → users | For a manual payment or refund |
| `settled_at` | datetime |  |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 4.3a `exchange_rates`
Published official rates. Append-only.

| Column | Type | Notes |
|---|---|---|
| `source` | string | `hmrc_monthly` / `boc_daily` / `ecb_daily` |
| `rate_date` | date |  |
| `currency` | string | ISO 4217 |
| `rate` | string | Exactly as published |
| `fetched_at` | datetime |  |
| `created_at` | datetime |  |

### 4.3b `financial_audit_log`
Append-only trail of financial actions.

| Column | Type | Notes |
|---|---|---|
| `actor_id` | link → users | Empty for the system |
| `role` | string |  |
| `entity` | string | Table name |
| `entity_id` | string |  |
| `action` | string |  |
| `before_state` | simpleObject |  |
| `after_state` | simpleObject |  |
| `created_at` | datetime |  |

### 4.4 `time_entries`
Time worked (CS-04).

| Column | Type | Notes |
|---|---|---|
| `entry_id` | string | Unique id |
| `contact_id` | link → contacts | |
| `practitioner_id` | link → users | |
| `service_id` | link → services | |
| `booking_id` | link → bookings | Optional |
| `start_time` | datetime | |
| `end_time` | datetime | Empty while the timer runs |
| `duration_hours` | number | Calculated on save |
| `hourly_rate` | number | From the service; changeable per entry |
| `total_amount` | number | `duration_hours` × `hourly_rate` |
| `description` | string | |
| `is_billable` | bool | |
| `is_invoiced` | bool | Set in the same call that creates the invoice line |
| `invoice_id` | link → invoice | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 4.5 `expenses`
Expenses of the business (G-35).

| Column | Type | Notes |
|---|---|---|
| `expense_id` | string | Unique id |
| `expense_date` | date | |
| `supplier` | string | |
| `category_id` | link → expense_categories | |
| `description` | string | |
| `amount` | number | Total paid, tax included |
| `tax_amount` | number | Tax included in `amount`; `0` when none |
| `currency` | string | The system currency |
| `payment_method` | string | `card` / `bank_transfer` / `cash` / `other` |
| `receipt_r2_key` | string | The receipt image in R2 (`expenses/receipts/`) |
| `status` | string | `recorded` / `void`; a void expense is left out of every report and export |
| `recorded_by` | link → users | |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 4.6 `expense_categories`
Expense categories, seeded with common categories and editable.

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `description` | string | |
| `is_active` | bool | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

---

## 5. CRM and Marketing

### 5.1 `contacts`
One record per person (G-16).

**Also used by Mybizz-FDA.**
Columns that only one application uses are named in that application's schema scope file.

| Column | Type | Notes |
|---|---|---|
| `contact_id` | string | `C-{number}` |
| `first_name` | string | |
| `last_name` | string | |
| `email` | string | Matching key for automatic creation; may be empty for walk-ins |
| `phone` | string | |
| `company_id` | link → companies | Optional (G-17) |
| `address` | simpleObject | Shown on invoices; keys `address_line_1`, `address_line_2`, `city`, `region`, `postal_code`, `country` |
| `status` | string | `lead` / `customer` / `inactive` |
| `lifecycle_stage` | string | `new` / `active` / `at_risk` / `lost`; recalculated nightly |
| `source` | string | `booking` / `order` / `enquiry` / `landing_page` / `social` / `email` / `import` / `manual` |
| `tags` | simpleObject | List of tags |
| `total_spent` | number | In the system currency, from `payments.system_amount`; updated with each payment |
| `total_transactions` | number | |
| `average_order_value` | number | |
| `last_contact_date` | datetime | |
| `email_opt_out` | bool | Unsubscribed from marketing email |
| `internal_notes` | string | |
| `pay_on_invoice_allowed` | bool | The client lets this customer pay on invoice, with invoice terms (G-32) |
| `payment_terms_days` | number | This customer's invoice terms; empty = `business_profile.default_payment_terms_days` |
| `preferences` | simpleObject | |
| `date_added` | datetime | |
| `company` | string | |
| `language` | string | Language of the customer's messages |
| `consent` | simpleObject | Consent given at import or capture, with date and source |
| `do_not_contact` | bool | Hard Rule 4 |
| `do_not_contact_at` | datetime | |
| `email_undeliverable` | bool | Set by SES bounces and complaints |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 5.2 `contact_counter`
One row: the next contact number.

| Column | Type | Notes |
|---|---|---|
| `value` | number | Read and incremented inside a transaction |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 5.3 `contact_events`
The contact timeline.

| Column | Type | Notes |
|---|---|---|
| `event_id` | string | Unique id |
| `contact_id` | link → contacts | |
| `event_type` | string | `booking` / `order` / `payment` / `email` / `enquiry` / `note` / `review` / `no_show` / `quote` / `deal` |
| `event_date` | datetime | |
| `event_data` | simpleObject | |
| `related_id` | string | Id of the related row |
| `user_visible` | bool | Shown on the timeline |
| `created_at` | datetime | When the row was created |

### 5.4 `contact_submissions`
Enquiries: messages sent through the contact form (G-27, UF-19).

| Column | Type | Notes |
|---|---|---|
| `submission_id` | string | Unique id |
| `name` | string | |
| `email` | string | |
| `phone` | string | |
| `message` | string | Up to 1,000 characters |
| `status` | string | `new` / `responded` / `archived` |
| `auto_reply_sent` | bool | |
| `submitted_date` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 5.5 `segments`
Contact segments (G-16).

| Column | Type | Notes |
|---|---|---|
| `segment_id` | string | Unique id |
| `segment_name` | string | |
| `segment_type` | string | `prebuilt` / `custom` |
| `filter_criteria` | simpleObject | Rules and `all` / `any` |
| `contact_count` | number | Recalculated nightly |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### 5.6 `tasks`
Tasks (G-21).

| Column | Type | Notes |
|---|---|---|
| `task_id` | string | Unique id |
| `contact_id` | link → contacts | |
| `assigned_to` | link → users | |
| `task_title` | string | |
| `task_type` | string | `manual` / `auto` |
| `source` | string | `manual` / `automation` / `voice` / `system` |
| `due_date` | datetime | |
| `completed` | bool | |
| `completed_date` | datetime | |
| `notes` | string | |
| `auto_generated` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 5.7 `leads`
Captured leads and the enquiry pipeline (G-16, G-20).

**Lead stages:** `stage` is the enquiry pipeline of every application; Mybizz-FDA moves it automatically, the other applications by team members. Columns that only one application uses are named in that application's schema scope file.

| Column | Type | Notes |
|---|---|---|
| `lead_id` | string | Unique id |
| `email` | string | |
| `name` | string | |
| `phone` | string | |
| `source` | string | |
| `landing_page_id` | link → landing_pages | |
| `capture_id` | link → lead_captures | |
| `converted_to_contact_id` | link → contacts | Set in the same call that creates the lead |
| `status` | string | `new` / `converted` / `archived` |
| `captured_at` | datetime | |
| `stage` | string | `new_enquiry` / `responded` / `meeting_booked` / `proposal_quote` / `won` / `lost_not_fit` / `stalled` |
| `service_id` | link → services | Service of interest |
| `urgency` | string | `normal` / `high` |
| `summary` | string | One sentence |
| `assigned_to_id` | link → users | |
| `next_action` | string | |
| `next_action_at` | datetime | |
| `followup_count` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 5.8 `lead_captures`
Lead capture forms.

| Column | Type | Notes |
|---|---|---|
| `capture_id` | string | Unique id |
| `capture_name` | string | |
| `capture_type` | string | `lead_form` / `event_registration` / `vsl` |
| `trigger_settings` | simpleObject | |
| `form_fields` | simpleObject | |
| `offer_text` | string | |
| `status` | string | `draft` / `active` / `inactive` |
| `captures_count` | number | |
| `conversions_count` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 5.9 `email_campaigns`
Sequences and broadcasts (G-18).

| Column | Type | Notes |
|---|---|---|
| `campaign_id` | string | Unique id |
| `campaign_name` | string | |
| `campaign_type` | string | `sequence` / `broadcast` |
| `status` | string | `draft` / `scheduled` / `active` / `paused` / `completed` |
| `segment_id` | link → segments | Recipients; empty = all contacts not opted out |
| `from_address_id` | link → email_addresses | Sender, e.g. `marketing@` |
| `campaign_settings` | simpleObject | Emails, delays, trigger |
| `emails_sent` | number | |
| `opens` | number | |
| `clicks` | number | |
| `conversions` | number | |
| `unsubscribes` | number | |
| `revenue_generated` | number | |
| `created_at` | datetime | |
| `last_run_date` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 5.10 `contact_campaigns`
Enrolment of a contact in a sequence.

| Column | Type | Notes |
|---|---|---|
| `id` | string | Unique id |
| `contact_id` | link → contacts | |
| `campaign_id` | link → email_campaigns | |
| `sequence_day` | number | |
| `status` | string | `enrolled` / `completed` / `paused` |
| `enrolled_date` | datetime | |
| `last_email_sent_date` | datetime | |
| `completed_date` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 5.11 `automation_rules`
Automations (G-21).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `trigger_event` | string | `booking_completed` / `enquiry_received` / `invoice_overdue` / `no_booking_90_days` / `lead_captured` |
| `conditions` | simpleObject | Service, segment, tag |
| `actions` | simpleObject | List of `create_task` / `send_email` / `enrol_sequence` / `add_tag`, with settings |
| `is_active` | bool | |
| `last_run_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 5.12 `automation_runs`
Each run of an automation.

| Column | Type | Notes |
|---|---|---|
| `automation_rule_id` | link → automation_rules | |
| `trigger_reference` | string | The triggering event, e.g. `booking:{row id}`; one run per rule and reference |
| `contact_id` | link → contacts | |
| `result` | string | `success` / `skipped` / `failed` |
| `detail` | simpleObject | |
| `ran_at` | datetime | |
| `created_at` | datetime | When the row was created |

---

## 6. Sales

### 6.1 `companies`
Business customers (G-17).

| Column | Type | Notes |
|---|---|---|
| `company_id` | string | Unique id |
| `name` | string | |
| `website` | string | |
| `phone` | string | |
| `email` | string | |
| `address` | simpleObject | |
| `tax_number` | string | |
| `industry` | string | |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 6.2 `deals`
The sales pipeline (G-17).

| Column | Type | Notes |
|---|---|---|
| `deal_id` | string | Unique id |
| `title` | string | |
| `contact_id` | link → contacts | |
| `company_id` | link → companies | Optional |
| `owner_id` | link → users | The salesperson; Staff see only their own deals |
| `stage` | string | `lead` / `qualified` / `proposal` / `negotiation` / `won` / `lost` |
| `value` | number | |
| `expected_close_date` | date | |
| `quote_id` | link → quotes | Optional |
| `lost_reason` | string | For `lost` |
| `won_at` | datetime | |
| `lost_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 6.3 `quotes`
Quotes (G-17).

| Column | Type | Notes |
|---|---|---|
| `quote_id` | string | Unique id |
| `quote_number` | string | `QT-{year}-{sequence}` |
| `contact_id` | link → contacts | |
| `company_id` | link → companies | Optional |
| `deal_id` | link → deals | Optional |
| `issue_date` | datetime | |
| `valid_until` | datetime | |
| `subtotal` | number | Sum of `quote_items.amount` |
| `tax_calculation_id` | string | Stripe Tax |
| `tax_amount` | number | |
| `total_amount` | number | |
| `currency` | string | The customer's currency; every amount of the quote is in this currency |
| `status` | string | `draft` / `sent` / `accepted` / `declined` / `expired` |
| `accept_token` | string | Unique; public address `/quote/{token}` |
| `accepted_at` | datetime | |
| `declined_at` | datetime | |
| `invoice_id` | link → invoice | Created on acceptance |
| `pdf_r2_key` | string | Private R2 |
| `notes` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 6.4 `quote_items`
Quote lines.

| Column | Type | Notes |
|---|---|---|
| `quote_id` | link → quotes | |
| `service_id` | link → services | Optional |
| `item_type` | string | `service` / `physical` / `digital`; copied to the invoice line when the quote is accepted |
| `description` | string | |
| `quantity` | number | |
| `unit_price` | number | |
| `amount` | number | `quantity` × `unit_price` |
| `sort_order` | number | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

---

## 7. Email and Webhooks

### 7.1 `email_templates`
Email templates: the ready-made emails of the client's business, one per language.

| Column | Type | Notes |
|---|---|---|
| `template_id` | string | Unique id |
| `name` | string | |
| `subject` | string | |
| `body_html` | string | |
| `body_text` | string | |
| `template_type` | string | `welcome` / `confirmation` / `reminder` / `invoice` / `receipt` / `order_update` / `review_request` / `auto_reply` / `quote` |
| `language` | string | `en` / `fr` / `pt` / `es` / `de` / `it`; one template per type and language |
| `is_active` | bool | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 7.2 `email_log`
Emails sent.

| Column | Type | Notes |
|---|---|---|
| `recipient` | string | |
| `subject` | string | |
| `template_id` | link → email_templates | |
| `ses_message_id` | string | |
| `sent_at` | datetime | |
| `status` | string | `sent` / `failed` / `opened` / `clicked` |
| `error_message` | string | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 7.3 `webhook_log`
Index of webhook events received. The payloads are in R2.

**Also used by Mybizz-FDA.**
Columns that only one application uses are named in that application's schema scope file.

| Column | Type | Notes |
|---|---|---|
| `gateway` | string | The sender: `stripe` / `ses` / `whatsapp` / `smsgate` / `google` / `easyship` / `management` |
| `event_id` | string | The sender's event id; an id already present is refused |
| `event_type` | string | |
| `payload_r2_key` | string | Where the payload is stored, private R2 |
| `signature_verified` | bool | Signature verified |
| `status` | string | Processing outcome: `received` / `processed` / `failed` |
| `error_message` | string | |
| `received_at` | datetime | |
| `processed_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 7.4 `email_addresses`
The client's email addresses (G-18, `spec-team-inbox.md`).

| Column | Type | Notes |
|---|---|---|
| `address` | string | Unique; the part before the `@` |
| `kind` | string | `personal` / `desk` |
| `display_name` | string | Sender name shown to recipients |
| `member_ids` | links → users | Team members who read and send from the address |
| `signature` | string | |
| `auto_reply_text` | string | Empty = no auto-reply |
| `auto_reply_from` | datetime | |
| `auto_reply_until` | datetime | |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 7.5 `email_messages`
Every email received and sent through the Team Inbox. Bodies older than 90 days move to R2; the row stays as an index.

| Column | Type | Notes |
|---|---|---|
| `address_id` | link → email_addresses | Empty = Unassigned |
| `folder` | string | `inbox` / `drafts` / `sent` / `archive` / `spam` / `trash` |
| `direction` | string | `incoming` / `outgoing` |
| `from_address` | string | |
| `from_name` | string | |
| `to_addresses` | simpleObject | List of addresses |
| `cc_addresses` | simpleObject | List of addresses |
| `subject` | string | |
| `body_text` | string | Empty once archived to R2 |
| `body_html` | string | Empty once archived to R2 |
| `attachments` | simpleObject | List of R2 keys, names and sizes |
| `message_id` | string | The `Message-ID` header |
| `in_reply_to` | string | The `In-Reply-To` header |
| `thread_id` | string | The conversation |
| `contact_id` | link → contacts | |
| `is_read` | bool | Shared per address |
| `is_starred` | bool | |
| `spam_verdict` | string | From SES |
| `virus_verdict` | string | From SES |
| `dmarc_verdict` | string | From SES |
| `r2_key` | string | Bodies in R2, once archived |
| `received_at` | datetime | |
| `sent_at` | datetime | |
| `deleted_at` | datetime | Moved to Trash; deleted for good 30 days later |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 7.6 `email_suppressions`
Addresses no email is sent to.

| Column | Type | Notes |
|---|---|---|
| `email` | string | |
| `reason` | string | `bounce` / `complaint` / `unsubscribe` |
| `scope` | string | `all` / `marketing` |
| `created_at` | datetime | |

---

## 8. Content and Policy

### 8.1 `blog_categories`

| Column | Type | Notes |
|---|---|---|
| `category_id` | string | Unique id |
| `name` | string | |
| `slug` | string | |
| `description` | string | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 8.2 `blog_posts`

| Column | Type | Notes |
|---|---|---|
| `post_id` | string | Unique id |
| `title` | string | |
| `slug` | string | Unique |
| `content` | string | |
| `excerpt` | string | |
| `featured_image` | media | |
| `author_id` | link → users | |
| `category_id` | link → blog_categories | |
| `tags` | simpleObject | List of tags |
| `template` | string | `classic` / `two_column` / `full_width` |
| `pullquote` | string | |
| `video_url` | string | Empty hides the video |
| `video_type` | string | `youtube` / `vimeo` / `dailymotion` / `direct` |
| `meta_title` | string | |
| `meta_description` | string | |
| `keywords` | string | |
| `status` | string | `draft` / `scheduled` / `published` / `archived` |
| `scheduled_at` | datetime | For `scheduled` |
| `published_at` | datetime | |
| `view_count` | number | |
| `share_captions` | simpleObject | One caption per platform: `facebook`, `linkedin`, `whatsapp`, `instagram` (`spec-sm-syndication.md`) |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 8.3 `blog_comments`

| Column | Type | Notes |
|---|---|---|
| `post_id` | link → blog_posts | |
| `commenter_name` | string | |
| `commenter_email` | string | |
| `comment_text` | string | |
| `status` | string | `pending` / `approved` / `spam` / `deleted`; only `approved` is public |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 8.4 `landing_pages`

| Column | Type | Notes |
|---|---|---|
| `page_id` | string | Unique id |
| `title` | string | |
| `slug` | string | Unique; public address `/landing/{slug}` |
| `template_type` | string | `lead_capture` / `event_registration` / `vsl` |
| `config` | simpleObject | Template content |
| `status` | string | `draft` / `published` |
| `views_count` | number | |
| `conversions_count` | number | |
| `published_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 8.5 `pages`
Website pages (About, Contact and the others managed under Content & Website → Pages).

| Column | Type | Notes |
|---|---|---|
| `name` | string | Internal name |
| `page_name` | string | Public name |
| `page_title` | string | SEO title |
| `slug` | string | |
| `components` | simpleObject | Page content, one entry per editable element, keyed by element id; written by edit mode (G-27) |
| `updated_by` | link → users | |
| `is_published` | bool | |
| `view_count` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 8.6 `privacy_policy`, 8.7 `t_and_c` and 8.8 `cookie_policy`
Clauses of the Privacy Policy, the Terms and Conditions and the Cookie Policy (G-26), as [[[default:specifications-global/spec-legal-documents-and-consent|Legal Documents and Consent]]](C:/dev/project-library-global/specifications-global/spec-legal-documents-and-consent.md) sets out. The three tables have the same columns; `cookie_policy` has one more, `feature_key`.

| Column | Type | Notes |
|---|---|---|
| `category` | string | |
| `title` | string | |
| `clause` | string | |
| `sort_order` | number | Order within the category |
| `is_seeded` | bool | Seeded clauses can be edited and switched off, not deleted |
| `is_active` | bool | Published |
| `feature_key` | string | `cookie_policy` only: `maps` / `video` / `payments`, the feature whose cookies the clause describes; empty for a general clause. The clause is active exactly while its feature is in use |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 8.9 `consents`
Every cookie choice, every acceptance of the Terms and Conditions or the Privacy Policy, and every Privacy Policy notice shown on a form (G-26, G-09). The last 30 days stay here; older rows are moved to R2 nightly.

| Column | Type | Notes |
|---|---|---|
| `consent_id` | string | A random record number; for a cookie record, the same as in the visitor's `mb_consent` cookie |
| `document` | string | `cookie_policy` / `privacy_policy` / `t_and_c` |
| `choice` | string | `accepted` / `refused` / `item:{service}` / `shown` |
| `policy_version` | number | The version of the document shown |
| `contact_id` | link → contacts | The contact who accepted or was shown the notice; empty for a cookie record |
| `created_at` | datetime | |

---

## 9. Reviews

### 9.1 `reviews`
Customer reviews (G-24).

| Column | Type | Notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `booking_id` | link → bookings | |
| `practitioner_id` | link → users | |
| `service_id` | link → services | |
| `request_token` | string | Unique; public address `/review/{token}` |
| `rating` | number | `1` to `5` |
| `comment` | string | |
| `status` | string | `requested` / `awaiting_approval` / `approved` / `declined`; only `approved` can be public |
| `show_on_homepage` | bool | |
| `requested_at` | datetime | |
| `submitted_at` | datetime | |
| `approved_at` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 9.2 `testimonials`
Testimonials typed in by the business (G-24).

| Column | Type | Notes |
|---|---|---|
| `author_name` | string | |
| `text` | string | |
| `rating` | number | `1` to `5`; optional |
| `photo` | media | Optional |
| `show_on_homepage` | bool | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

At most 10 reviews and testimonials together have `show_on_homepage` set.

---

## 10. Summary and Health

Written by background tasks only (`integration-architecture.md`, Background Tasks); dashboards read them and never aggregate source tables.

### 10.1 `daily_summary`


**Also used by Mybizz-FDA.**
Columns that only one application uses are named in that application's schema scope file.

| Column | Type | Notes |
|---|---|---|
| `date` | date | |
| `total_revenue` | number | |
| `revenue_by_service` | simpleObject | |
| `booking_count` | number | |
| `new_contacts` | number | |
| `enquiries_by_channel` | simpleObject | |
| `answered_within` | simpleObject | Counts within 5, 15 and 60 minutes |
| `meetings_booked` | number | |
| `meetings_attended` | number | |
| `followups_sent` | number | |
| `stage_moves` | simpleObject | |
| `approvals_unedited` | number | |
| `ai_outcomes` | simpleObject | |
| `activity_by_user` | simpleObject | Actions per team member |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### 10.2 `service_performance`

| Column | Type | Notes |
|---|---|---|
| `service_id` | link → services | |
| `date` | date | |
| `revenue` | number | |
| `booking_count` | number | |
| `completed_count` | number | For the completion rate |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### 10.3 `practitioner_performance`

| Column | Type | Notes |
|---|---|---|
| `practitioner_id` | link → users | |
| `date` | date | |
| `revenue` | number | |
| `booking_count` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### 10.4 `campaign_metrics`

| Column | Type | Notes |
|---|---|---|
| `campaign_id` | link → email_campaigns | |
| `date` | date | |
| `emails_sent` | number | |
| `opens` | number | |
| `clicks` | number | |
| `conversions` | number | |
| `unsubscribes` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### 10.5 `health_log`
Kept 30 days.

| Column | Type | Notes |
|---|---|---|
| `timestamp` | datetime | |
| `status` | string | `healthy` / `degraded` / `unhealthy` |
| `metrics` | simpleObject | Release version, schema fingerprint, background task status, queued retries, error count |
| `created_at` | datetime | |

### 10.6 `error_log`
Kept 90 days.

| Column | Type | Notes |
|---|---|---|
| `timestamp` | datetime | |
| `function_name` | string | |
| `error_type` | string | |
| `error_message` | string | |
| `severity` | string | `error` / `critical` |
| `user_id` | link → users | |
| `resolved` | bool | |
| `resolved_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

### 10.7 `plan_summary`
One row, written only by App 5 through `/management/plan-summary` (`spec-api-specification`), daily and after every change; read by the Owner's Plan and billing page (G-13). Its amounts are display text in the subscription's currency, as Paddle states them, and are not money records of the client's business.

| Column | Type | Notes |
|---|---|---|
| `plan` | string | `monthly` / `annual` |
| `renews_on` | date | The next renewal date |
| `currency` | string | The subscription's currency, such as `GBP` |
| `lines` | simpleObject | The mock-up invoice's lines: label and amount text, in order |
| `total` | string | The next renewal total, before tax, as Paddle previews it |
| `pending` | simpleObject | The business names of pending referrals |
| `reserve` | number | Confirmed referral credits in reserve |
| `referral_link` | string | `https://mybizz.live/r/{code}`; empty on the monthly plan |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

---

## 11. Notifications

The notification engine (`spec-mastertemplate-notification-system`): in-app notifications, each user's notification preferences, and the delivery record of every send.

### 11.1 `notifications`

| Column | Type | Notes |
|---|---|---|
| `user_id` | link → users | The recipient |
| `source` | string | `client` / `platform` |
| `type` | string | e.g. `booking.confirmed`, `account.alert`, `platform.announcement` |
| `priority` | string | `transactional` / `social` / `marketing` |
| `title` | string | |
| `body` | string | |
| `data` | simpleObject | Structured payload, e.g. a row id and a url |
| `is_read` | bool | Default False |
| `created_at` | datetime | |
| `expires_at` | datetime | Empty when it never expires |
| `idempotency_key` | string | Checked before every insert, so the same event is never notified twice |
| `updated_at` | datetime | When the row was last changed |

### 11.2 `user_preferences`

One row per user, channel and type; the server keeps the combination unique.

| Column | Type | Notes |
|---|---|---|
| `user_id` | link → users | |
| `channel` | string | `inapp` / `email` |
| `type` | string | `transactional` / `social` / `marketing` |
| `enabled` | bool | Default True |
| `quiet_from` | string | `HH:MM`; empty for no quiet hours |
| `quiet_to` | string | `HH:MM`; empty for no quiet hours |
| `freq_cap` | number | Most sends a day for this channel and type; empty for no limit |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |

### 11.3 `delivery_logs`

| Column | Type | Notes |
|---|---|---|
| `notification_id` | link → notifications | |
| `channel` | string | `inapp` / `email` |
| `status` | string | `pending` / `sent` / `delivered` / `failed` |
| `attempts` | number | Default 0 |
| `error` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | When the row was last changed |

---

## 12. Conversations and Knowledge (Mybizz-FDA)

Tables that only Mybizz-FDA uses.

### 12.1 `channel_status` (G-18, FDA-04, FDA-05)

| Column | Type | Values / notes |
|---|---|---|
| `channel` | string | `email` / `webform` / `webchat` / `whatsapp` / `sms` |
| `status` | string | `unconfigured` / `connected` / `disconnected` |
| `detail` | simpleObject | Channel identifiers (phone number id, SMSGate device id, inbound address) |
| `last_checked_at` | datetime | |
| `created_at`, `updated_at` | datetime | |

---

### 12.2 `faqs` (FDA-01)

| Column | Type | Values / notes |
|---|---|---|
| `question` | string | |
| `answer` | string | |
| `approved_by_id` | link → users | |
| `active` | bool | |
| `created_at`, `updated_at` | datetime | |

### 12.3 `saved_replies` (FDA-01)

| Column | Type | Values / notes |
|---|---|---|
| `title` | string | |
| `body` | string | |
| `approved_by_id` | link → users | |
| `active` | bool | |
| `created_at`, `updated_at` | datetime | |

---

### 12.4 `notes` (G-16)

| Column | Type | Values / notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `body` | string | |
| `author_id` | link → users | |
| `created_at` | datetime | |

---

### 12.5 `messages` (FDA-06, FDA-07, G-16)

| Column | Type | Values / notes |
|---|---|---|
| `contact_id` | link → contacts | |
| `lead_id` | link → leads | |
| `channel` | string | `email` / `webform` / `webchat` / `whatsapp` / `sms` |
| `direction` | string | `inbound` / `outbound` |
| `subject` | string | Email only |
| `body` | string | |
| `language` | string | |
| `external_id` | string | Practitioner message id; duplicates ignored |
| `thread_ref` | string | Email thread or chat session reference |
| `email_message_id` | link → email_messages | Email channel: the email as received or sent (G-18, forwarding mode) |
| `status` | string | `received` / `draft` / `superseded` / `approved` / `rejected` / `sent` / `delivered` / `failed` |
| `ai_generated` | bool | |
| `replaces_id` | link → messages | The draft this edited message replaces |
| `actor` | string | `user` / `ai` / `system` |
| `actor_user_id` | link → users | When `actor` is `user` |
| `approved_by_id` | link → users | |
| `approved_at` | datetime | |
| `rejection_reason` | string | |
| `created_at`, `updated_at` | datetime | `updated_at` changes only with a status change |
| `metadata` | simpleObject | |

### 12.6 `pending_bursts` (FDA-06)

| Column | Type | Values / notes |
|---|---|---|
| `channel` | string | `webchat` / `whatsapp` / `sms` |
| `sender` | string | Phone number or chat session token |
| `message_ids` | links → messages | Messages in the burst |
| `last_arrival_at` | datetime | |
| `created_at`, `updated_at` | datetime | |

### 12.7 `webchat_sessions` (FDA-02, FDA-03)

| Column | Type | Values / notes |
|---|---|---|
| `session_token` | string | |
| `contact_id` | link → contacts | Once the customer leaves contact details |
| `origin` | string | Website the chat ran on |
| `voice_used` | bool | |
| `last_activity_at` | datetime | |
| `created_at`, `updated_at` | datetime | |

### 12.8 `action_queue` (FDA-07)

| Column | Type | Values / notes |
|---|---|---|
| `item_type` | string | `approve_reply` / `urgent_enquiry` / `new_question` / `channel_disconnected` / `ai_error` / `ai_ceiling_reached` / `send_failed` / `booking_changed` / `backup_failed` |
| `priority` | string | `high` / `normal` |
| `title` | string | |
| `contact_id` | link → contacts | |
| `lead_id` | link → leads | |
| `message_id` | link → messages | |
| `assigned_to_id` | link → users | |
| `status` | string | `open` / `snoozed` / `done` / `dismissed` |
| `snoozed_until` | datetime | |
| `closed_by_id` | link → users | |
| `closed_at` | datetime | |
| `created_at`, `updated_at` | datetime | |

---

---

# Mybizz-Ecom tables

Mybizz-Ecom applies the common tables above and the trade tables below. Every table below is a trade table; no common table links to one.

**Selling module.** Sections 14 (catalogue), 16 (stock) and 19 (orders), with `shop_settings`, `shop_counters`, `sales_zones`, `consumer_rule_sets` and `shipping_options`, are the selling module (G-38 to G-41) that Mybizz-Subs, Mybizz-CS and Mybizz-Ecom apply (`adr-shared-selling-module`). **Shipping** (G-42: `courier_connections`, section 20 and the shipping columns) is applied by Mybizz-Subs and Mybizz-Ecom. Mybizz-CS applies the selling tables without their shipping-only columns, as `mb-3-cs-schema-scope.md` lists.

## 13. Shop Settings

### 13.1 `shop_settings`
One row: how the client's shop works (G-38, G-39, ECOM-02, ECOM-03, G-41, G-42, ECOM-06, G-33, G-37). Set in onboarding and changed in Settings.

| Column | Type | Notes |
|---|---|---|
| `shop_open` | bool | When False, the storefront shows the catalogue but checkout is closed |
| `sells_to` | string | `consumers` / `businesses` / `both` |
| `governing_law_country` | string | ISO 3166-1 alpha-2; the law of the Terms; set to `business_profile.country` at onboarding |
| `guest_checkout` | bool | True: customers may buy without creating an account |
| `default_stock_location_id` | link → stock_locations | Where stock is taken from when a variant has stock in several locations and no other rule applies |
| `low_stock_threshold` | number | Default threshold for the low-stock alert; a variant may set a threshold of the variant's own |
| `cart_hold_minutes` | number | How long stock stays reserved for a cart at payment; default `30` |
| `abandoned_cart_hours` | number | Hours after the last change to a cart with an email before the abandoned-cart email is sent; default `4`; `0` turns the abandoned-cart email off |
| `return_window_days` | number | Days after delivery within which a customer may request a return; default `30`; never below the `min_cancellation_days` of any active zone's consumer rule set |
| `return_shipping_paid_by` | string | `customer` / `business` |
| `digital_download_limit` | number | Downloads allowed per purchased digital item; default `5` |
| `digital_link_days` | number | Days a download link stays valid; default `30` |
| `order_confirmation_note` | string | Text added to the order confirmation email |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 13.2 `shop_counters`
Sequence numbers for order and return numbers. One row per counter and year.

| Column | Type | Notes |
|---|---|---|
| `name` | string | `order` / `return` |
| `year` | number | |
| `last_value` | number | Raised by one, inside a transaction, for each new number |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 13.3 `product_feeds`
A product feed: the list of the shop's products that a sales channel reads on a schedule (ECOM-09). One row per channel and target country.

| Column | Type | Notes |
|---|---|---|
| `channel` | string | `google` (Google Merchant Center: Google Shopping and free listings) / `meta` (Facebook and Instagram shops) / `tiktok` (TikTok catalogue) |
| `country_code` | string | ISO 3166-1 alpha-2; the target country, whose currency, prices, tax and delivery the feed shows |
| `feed_token` | string | Random, unguessable part of the feed's web address |
| `enabled` | bool | |
| `file_id` | link → files | The latest feed file, rebuilt every hour |
| `built_at` | datetime | |
| `last_read_at` | datetime | When the channel last fetched the feed |
| `item_count` | number | Products in the latest feed |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 13.4 `courier_connections`
The client's own Easyship account (G-42). One row. The API token is in the Vault.

| Column | Type | Notes |
|---|---|---|
| `platform` | string | `easyship` |
| `test_mode` | bool | |
| `connected` | bool | |
| `default_parcel_weight_grams` | number | Used when a variant has no weight |
| `label_format` | string | `a4_pdf` / `a6_pdf` / `4x6_pdf` |
| `connected_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 14. Catalogue

### 14.1 `products`
What the shop sells (G-38). A product has one or more variants; the variant is what is priced, stocked and bought.

| Column | Type | Notes |
|---|---|---|
| `title` | string | |
| `handle` | string | Unique; the web address of the product page (`/shop/{handle}`) |
| `subtitle` | string | |
| `description` | string | Rich text |
| `kind` | string | `physical` / `digital` / `gift_card` |
| `status` | string | `draft` / `published` / `archived` |
| `brand` | string | Shown in product feeds |
| `condition` | string | `new` / `used` / `refurbished`; shown in product feeds |
| `google_product_category` | string | Google's product category, for product feeds |
| `in_product_feeds` | bool | True: the product is listed in every enabled product feed |
| `category_ids` | links → product_categories | |
| `collection_id` | link → product_collections | Optional |
| `tags` | simpleObject | List of tags, used for search and discount rules |
| `thumbnail_id` | link → product_images | The image shown in listings |
| `tax_code` | string | The Stripe tax code of the product; required |
| `discountable` | bool | False: no discount applies to this product |
| `seo_title` | string | |
| `seo_description` | string | |
| `featured` | bool | Shown in the storefront's featured section |
| `sort_order` | number | Order in listings where no other sort is chosen |
| `published_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 14.2 `product_options`
The choices a product offers, such as Size or Colour (G-38).

| Column | Type | Notes |
|---|---|---|
| `product_id` | link → products | |
| `title` | string | e.g. `Size` |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 14.3 `product_option_values`
The values of one option, such as Small, Medium and Large (G-38).

| Column | Type | Notes |
|---|---|---|
| `option_id` | link → product_options | |
| `value` | string | e.g. `Medium` |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 14.4 `product_variants`
One buyable version of a product: one value for each of the product's options (G-38, ECOM-01, G-39).

| Column | Type | Notes |
|---|---|---|
| `product_id` | link → products | |
| `title` | string | e.g. `Medium / Blue`; for a product with no options, the product title |
| `option_value_ids` | links → product_option_values | One value per option of the product |
| `sku` | string | Unique when set |
| `barcode` | string | EAN, UPC or other; unique when set |
| `price` | number | The base price, in cents of the system currency; excluding tax; the storefront display follows the statutory tax display rule |
| `compare_at_price` | number | Optional; shown struck through when higher than the price |
| `manage_stock` | bool | True: stock is counted. False: always available (made to order, services, digital) |
| `allow_backorder` | bool | True: may be sold when no stock is available |
| `low_stock_threshold` | number | Optional; overrides `shop_settings.low_stock_threshold` |
| `requires_shipping` | bool | False for a digital variant |
| `weight_grams` | number | Used by weight-based shipping options |
| `length_mm` | number | |
| `width_mm` | number | |
| `height_mm` | number | |
| `download_file_id` | link → files | For a digital variant: the file delivered |
| `image_ids` | links → product_images | Images shown when this variant is chosen |
| `status` | string | `active` / `archived` |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 14.5 `product_images`
Images of a product (G-38).

| Column | Type | Notes |
|---|---|---|
| `product_id` | link → products | |
| `file_id` | link → files | The image, held in the client's R2 bucket |
| `alt_text` | string | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 14.6 `product_categories`
The shop's category tree, such as Clothing > Women > Dresses (G-38).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `handle` | string | Unique; the web address of the category page (`/shop/c/{handle}`) |
| `description` | string | |
| `parent_id` | link → product_categories | Empty for a top-level category |
| `image_id` | link → files | |
| `is_active` | bool | Inactive categories are hidden from the storefront |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 14.7 `product_collections`
A hand-picked group of products shown together, such as Summer Edit or Gift Ideas (G-38).

| Column | Type | Notes |
|---|---|---|
| `title` | string | |
| `handle` | string | Unique; the web address of the collection page (`/shop/collection/{handle}`) |
| `description` | string | |
| `image_id` | link → files | |
| `is_active` | bool | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

---

## 15. Pricing

### 15.1 `price_lists`
A set of prices that replaces variant base prices: a timed sale, or prices for one customer segment such as wholesale business customers (ECOM-01).

| Column | Type | Notes |
|---|---|---|
| `title` | string | |
| `description` | string | |
| `type` | string | `sale` (prices shown as reductions, with the base price struck through) / `override` (prices shown as the normal price) |
| `status` | string | `draft` / `active` / `ended` |
| `starts_at` | datetime | Empty: from activation |
| `ends_at` | datetime | Empty: until ended |
| `segment_id` | link → segments | Optional; empty: every customer |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 15.2 `price_list_prices`
One price for one variant in one price list (ECOM-01).

| Column | Type | Notes |
|---|---|---|
| `price_list_id` | link → price_lists | |
| `variant_id` | link → product_variants | |
| `price` | number | In cents of the system currency |
| `min_quantity` | number | Optional; the price applies from this quantity in the cart (bulk pricing) |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 16. Stock

### 16.1 `stock_locations`
Places stock is kept: the shop, a store room, a warehouse (G-39).

| Column | Type | Notes |
|---|---|---|
| `name` | string | |
| `address` | simpleObject | Keys `address_line_1`, `address_line_2`, `city`, `region`, `postal_code`, `country` |
| `is_pickup_point` | bool | Customers may collect orders here |
| `is_active` | bool | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 16.2 `stock_levels`
Stock of one variant at one location (G-39). Available stock is `on_hand` − `reserved`.

| Column | Type | Notes |
|---|---|---|
| `variant_id` | link → product_variants | |
| `location_id` | link → stock_locations | One row per variant and location |
| `on_hand` | number | Units physically held |
| `reserved` | number | Units held for carts at payment and for placed orders not yet shipped |
| `incoming` | number | Units on order from suppliers, entered by the client |
| `low_stock_alerted_at` | datetime | When the last low-stock alert was sent; cleared when stock rises above the threshold |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 16.3 `stock_reservations`
Units held for one cart line or order line (G-39, ECOM-03).

| Column | Type | Notes |
|---|---|---|
| `variant_id` | link → product_variants | |
| `location_id` | link → stock_locations | |
| `quantity` | number | |
| `cart_item_id` | link → cart_items | While the cart is at payment |
| `order_item_id` | link → order_items | Once the order is placed |
| `status` | string | `held` / `committed` / `released` |
| `expires_at` | datetime | For a `held` reservation: when the reservation is released if payment has not succeeded |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 16.4 `stock_movements`
Every change to `on_hand`, with the reason for the change (G-39). The stock history of a variant.

| Column | Type | Notes |
|---|---|---|
| `variant_id` | link → product_variants | |
| `location_id` | link → stock_locations | |
| `change` | number | Positive adds stock, negative removes stock |
| `reason` | string | `received` / `shipped` / `handed_over` (taken by the customer at the counter or on collection) / `returned` / `written_off` (damaged, lost or expired stock) / `count_correction` / `transfer_in` / `transfer_out` |
| `order_item_id` | link → order_items | For `handed_over` |
| `shipment_id` | link → shipments | For `shipped` |
| `return_id` | link → returns | For `returned` |
| `note` | string | |
| `user_id` | link → users | Who made the change; empty for automatic changes |
| `created_at` | datetime | |

---

## 17. Zones, Tax and Delivery

### 17.1 `sales_zones`
A group of countries the shop sells to, with the zone's own delivery options (G-41, G-42, G-33, ECOM-08). Every country the shop sells to belongs to exactly one zone.

| Column | Type | Notes |
|---|---|---|
| `name` | string | e.g. `United Kingdom`, `European Union`, `Rest of World` |
| `country_codes` | simpleObject | List of ISO 3166-1 alpha-2 codes |
| `is_home` | bool | True for exactly one zone: the zone of `business_profile.country` |
| `consumer_rule_set_id` | link → consumer_rule_sets | The consumer protection rules applied to private customers in this zone |
| `is_active` | bool | Inactive: checkout is closed to addresses in the zone |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 17.2 `consumer_rule_sets`
The minimum consumer protections of a group of countries, applied to private customers in every zone that uses the set (G-37). Mybizz supplies the sets; the client may make any value more generous, never less.

| Column | Type | Notes |
|---|---|---|
| `name` | string | e.g. `United Kingdom`, `European Union`, `No statutory cancellation right` |
| `supplied_by_mybizz` | bool | True for the sets Mybizz supplies and keeps current with each release |
| `min_cancellation_days` | number | Days after delivery within which a consumer may cancel without reason, e.g. `14` |
| `refund_deadline_days` | number | Days within which a refund is made after the goods come back or proof of posting is given, e.g. `14` |
| `refund_basic_delivery` | bool | True: a cancellation refund includes the original standard delivery charge |
| `digital_waiver_required` | bool | True: a digital item is released before the cancellation period ends only after the customer's waiver |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 17.3 `shipping_options`
A delivery choice offered at checkout in one zone (G-41, G-42).

| Column | Type | Notes |
|---|---|---|
| `zone_id` | link → sales_zones | |
| `name` | string | Shown at checkout, e.g. `Standard delivery (2–4 days)` |
| `kind` | string | `flat` / `weight_band` / `live_rate` (the courier practitioner's price for the parcel) / `collection` |
| `price` | number | In cents of the system currency, converted for display; `0` for free; for `live_rate`, an amount added to the courier's price |
| `free_over_amount` | number | Optional, in the system currency; the option is free when the cart's items total reaches this amount |
| `min_weight_grams` | number | For `weight_band` |
| `max_weight_grams` | number | For `weight_band` |
| `pickup_location_id` | link → stock_locations | For `collection` |
| `courier_connection_id` | link → courier_connections | For a courier-practitioner option: the courier practitioner that buys the label |
| `courier_service_code` | string | The courier practitioner's code for the courier service, e.g. Royal Mail Tracked 48 |
| `carrier_name` | string | e.g. `Royal Mail`; shown with tracking |
| `tracking_url_template` | string | e.g. `https://track.example.com/{tracking_number}` |
| `is_active` | bool | |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 18. Cart

### 18.1 `carts`
A shopping cart (ECOM-02, ECOM-03). A cart becomes an order when the cart's payment succeeds.

| Column | Type | Notes |
|---|---|---|
| `cart_token` | string | Random, unguessable id held in the customer's browser |
| `contact_id` | link → contacts | When the customer is signed in or has given an email |
| `email` | string | |
| `status` | string | `active` / `at_payment` / `completed` / `abandoned` / `expired` |
| `shipping_address` | simpleObject | Keys as `stock_locations.address`, plus `first_name`, `last_name`, `phone` |
| `billing_address` | simpleObject | As `shipping_address`; empty: same as shipping |
| `zone_id` | link → sales_zones | Set from the shipping country; decides delivery |
| `shipping_option_id` | link → shipping_options | |
| `currency` | string | The storefront display currency |
| `discount_codes` | simpleObject | List of codes entered |
| `gift_card_ids` | links → gift_cards | Gift cards applied to the cart |
| `items_subtotal` | number | Recomputed on every change; all totals in cents of the cart's currency |
| `discount_total` | number | |
| `shipping_total` | number | |
| `tax_total` | number | |
| `total` | number | |
| `gateway_session_ref` | string | The payment provider's checkout or payment intent id while `at_payment` |
| `abandoned_email_sent_at` | datetime | |
| `order_id` | link → shop_orders | Set when the cart is completed |
| `last_activity_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4); extra checkout fields |

### 18.2 `cart_items`
One line of a cart (ECOM-02).

| Column | Type | Notes |
|---|---|---|
| `cart_id` | link → carts | |
| `variant_id` | link → product_variants | |
| `quantity` | number | |
| `unit_price` | number | The price that applies now, in the cart's currency, recomputed on every cart change |
| `price_list_id` | link → price_lists | When a price list set the price |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 19. Orders

### 19.1 `shop_orders`
A customer's order (G-40). Placed when the order's payment succeeds, or created by a team member.

| Column | Type | Notes |
|---|---|---|
| `order_number` | string | `ORD-{year}-{sequence}` |
| `contact_id` | link → contacts | |
| `email` | string | |
| `channel` | string | `online` / `team` |
| `buyer_type` | string | `consumer` / `business` |
| `status` | string | `draft` / `placed` / `completed` / `cancelled` |
| `payment_status` | string | `unpaid` / `paid` / `partially_refunded` / `refunded` |
| `fulfilment_status` | string | `not_shipped` / `partially_shipped` / `shipped` / `delivered` / `handed_over` (every physical line taken by the customer at the counter or on collection) |
| `shipping_address` | simpleObject | Snapshot at placing |
| `billing_address` | simpleObject | Snapshot at placing |
| `zone_id` | link → sales_zones | |
| `currency` | string | The customer's currency at placing |
| `shipping_option_id` | link → shipping_options | |
| `shipping_name` | string | Snapshot of the option's name |
| `prices_include_tax` | bool | True when the order's prices were shown including tax |
| `items_subtotal` | number | All amounts in cents of the order's currency, fixed at placing |
| `discount_total` | number | |
| `shipping_total` | number | |
| `tax_total` | number | |
| `total` | number | |
| `gift_card_total` | number | Amount paid by gift cards |
| `refunded_total` | number | Sum of succeeded refunds |
| `system_amount` | number | In the system currency: the sum of the `system_amount` of the order's payments less refunds, from the common `payments` table |
| `pay_on_invoice` | bool | True: paid against the order's invoice, on the customer's invoice terms (`contacts.pay_on_invoice_allowed`) |
| `tax_reference` | string | The Stripe Tax transaction id, when `stripe_tax` |
| `consumer_rule_set_id` | link → consumer_rule_sets | Snapshot at placing; empty for a business customer |
| `digital_waiver_accepted_at` | datetime | When the customer waived the cancellation right for digital items |
| `discount_ids` | links → discounts | |
| `payment_ids` | links → payments | Every payment and refund of the order |
| `invoice_ids` | links → invoice | The invoices issued for the order |
| `credit_note_ids` | links → credit_notes | The order's Credit Notes |
| `customer_note` | string | Note from the customer at checkout |
| `internal_note` | string | |
| `created_by` | link → users | For a `team` order |
| `placed_at` | datetime | |
| `completed_at` | datetime | |
| `cancelled_at` | datetime | |
| `cancel_reason` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4); extra checkout fields |

### 19.2 `order_items`
One line of an order, with the line's snapshot (G-40).

| Column | Type | Notes |
|---|---|---|
| `order_id` | link → shop_orders | |
| `variant_id` | link → product_variants | |
| `product_title` | string | Snapshot |
| `variant_title` | string | Snapshot |
| `sku` | string | Snapshot |
| `kind` | string | `physical` / `digital`; snapshot |
| `quantity` | number | |
| `unit_price` | number | Snapshot, in cents of the order's currency |
| `discount_amount` | number | This line's share of discounts |
| `tax_code` | string | Snapshot |
| `tax_rate` | number | Snapshot |
| `tax_amount` | number | |
| `line_total` | number | |
| `shipped_quantity` | number | |
| `returned_quantity` | number | |
| `download_count` | number | For a digital line |
| `download_expires_at` | datetime | For a digital line |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 19.3 `order_disputes`
A dispute or chargeback opened against an order's payment (G-37).

| Column | Type | Notes |
|---|---|---|
| `order_id` | link → shop_orders | |
| `payment_id` | link → payments | The disputed payment |
| `gateway` | string | `stripe` |
| `gateway_dispute_ref` | string | The payment provider's dispute id |
| `reason` | string | `not_received` / `not_as_described` / `unauthorised` / `duplicate` / `other` |
| `amount` | number | In cents of the order's currency |
| `status` | string | `open` / `evidence_submitted` / `won` / `lost` / `accepted` |
| `evidence_due_at` | datetime | The payment provider's deadline for evidence |
| `evidence_note` | string | |
| `handled_by` | link → users | |
| `opened_at` | datetime | |
| `closed_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 20. Shipments

### 20.1 `shipments`
One parcel sent, or one collection handed over (G-41, G-42). An order may have several.

| Column | Type | Notes |
|---|---|---|
| `order_id` | link → shop_orders | |
| `location_id` | link → stock_locations | Where the parcel left from |
| `status` | string | `preparing` / `shipped` / `delivered` / `cancelled` |
| `courier_connection_id` | link → courier_connections | When the label was bought through a courier practitioner |
| `courier_shipment_ref` | string | The courier practitioner's shipment id |
| `label_file_id` | link → files | The shipping label |
| `label_cost` | number | In cents of the system currency; what the courier provider charged the client |
| `carrier_name` | string | |
| `tracking_number` | string | |
| `tracking_url` | string | Built from the option's template, or typed |
| `packed_by` | link → users | |
| `shipped_at` | datetime | |
| `delivered_at` | datetime | |
| `cancelled_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 20.2 `shipment_items`
The order lines and quantities in one shipment (G-41, G-42).

| Column | Type | Notes |
|---|---|---|
| `shipment_id` | link → shipments | |
| `order_item_id` | link → order_items | |
| `quantity` | number | |
| `created_at` | datetime | |

---

## 21. Returns

### 21.1 `returns`
A return of items from one order (ECOM-06).

| Column | Type | Notes |
|---|---|---|
| `return_number` | string | `RET-{year}-{sequence}` |
| `order_id` | link → shop_orders | |
| `contact_id` | link → contacts | |
| `status` | string | `requested` / `approved` / `received` / `closed` / `rejected` / `cancelled` |
| `requested_by` | string | `customer` / `team` |
| `resolution` | string | `refund` / `replacement` |
| `return_location_id` | link → stock_locations | Where the items are sent back to |
| `return_tracking_number` | string | |
| `refund_amount` | number | In cents of the order's currency; set at approval, confirmed at receipt |
| `refund_shipping` | bool | True: the original delivery charge is refunded too |
| `is_cancellation` | bool | True: a consumer's cancellation within the statutory period of the order's consumer rule set |
| `return_label_file_id` | link → files | A prepaid return label bought through the courier practitioner |
| `proof_of_posting_at` | datetime | When the customer gave proof of sending the goods back |
| `refund_due_by` | datetime | For a cancellation: the earlier of received date and proof of posting, plus `refund_deadline_days` |
| `refund_payment_id` | link → payments | The refund, once made |
| `replacement_order_id` | link → shop_orders | For `replacement` |
| `customer_note` | string | |
| `internal_note` | string | |
| `handled_by` | link → users | |
| `requested_at` | datetime | |
| `approved_at` | datetime | |
| `received_at` | datetime | |
| `closed_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 21.2 `return_items`
The order lines and quantities in one return (ECOM-06).

| Column | Type | Notes |
|---|---|---|
| `return_id` | link → returns | |
| `order_item_id` | link → order_items | |
| `quantity` | number | Requested |
| `received_quantity` | number | |
| `reason` | string | `wrong_size` / `not_as_described` / `damaged` / `faulty` / `changed_mind` / `other` |
| `condition` | string | Set at receipt: `restock` / `damaged` |
| `note` | string | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 22. Discounts

### 22.1 `discounts`
A discount code or an automatic discount (ECOM-07).

| Column | Type | Notes |
|---|---|---|
| `code` | string | Unique, upper case; empty for an automatic discount |
| `title` | string | Shown to the customer |
| `is_automatic` | bool | True: applied without a code when the discount's conditions are met |
| `type` | string | `percentage` / `fixed_amount` / `free_shipping` / `buy_x_get_y` |
| `value` | number | Percentage, or amount in cents of the system currency, converted for display |
| `applies_to` | string | `order` / `products` / `categories` / `collections` |
| `product_ids` | links → products | For `products` |
| `category_ids` | links → product_categories | For `categories` |
| `collection_ids` | links → product_collections | For `collections` |
| `buy_quantity` | number | For `buy_x_get_y`: units to buy |
| `get_quantity` | number | For `buy_x_get_y`: units given at the `value` percentage off (100 = free) |
| `min_order_amount` | number | Optional, in the system currency; the items total needed, converted for display |
| `segment_id` | link → segments | Optional; only customers in this CRM segment |
| `first_order_only` | bool | Only a customer's first order |
| `usage_limit` | number | Optional; total uses allowed |
| `usage_limit_per_customer` | number | Optional |
| `used_count` | number | |
| `combinable` | bool | True: may be used with other discounts |
| `status` | string | `draft` / `active` / `ended` |
| `starts_at` | datetime | |
| `ends_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 22.2 `discount_redemptions`
Each use of a discount by an order (ECOM-07).

| Column | Type | Notes |
|---|---|---|
| `discount_id` | link → discounts | |
| `order_id` | link → shop_orders | |
| `contact_id` | link → contacts | |
| `amount` | number | In cents of the order's currency |
| `status` | string | `applied` / `reversed` (the order was cancelled) |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 24. Gift Cards

### 24.1 `gift_cards`
A gift card sold by the shop or issued by a team member (ECOM-10).

| Column | Type | Notes |
|---|---|---|
| `code` | string | Unique, random, 16 characters; shown in full only to the purchaser and the recipient |
| `currency` | string | The currency of the order that bought the gift card; the gift card is spent only in carts in this currency |
| `initial_amount` | number | In cents of the gift card's currency |
| `balance` | number | In cents of the gift card's currency |
| `status` | string | `active` / `used` / `expired` / `disabled` |
| `expires_at` | datetime | Optional; empty: no expiry |
| `order_item_id` | link → order_items | The purchase; empty when issued by a team member |
| `purchaser_contact_id` | link → contacts | |
| `recipient_email` | string | |
| `recipient_message` | string | |
| `issued_by` | link → users | For a gift card issued by a team member |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 24.2 `gift_card_transactions`
Every change to a gift card's balance (ECOM-10).

| Column | Type | Notes |
|---|---|---|
| `gift_card_id` | link → gift_cards | |
| `change` | number | In cents; negative when spent, positive when issued or refunded |
| `reason` | string | `issued` / `spent` / `refunded` / `adjusted` / `expired` |
| `order_id` | link → shop_orders | For `spent` and `refunded` |
| `user_id` | link → users | For `adjusted` |
| `created_at` | datetime | |

---

## 25. Reviews and Performance

### 25.1 `product_reviews`
Attaches a common review to the product the review is about (ECOM-04).

| Column | Type | Notes |
|---|---|---|
| `review_id` | link → reviews | The review, with the review's rating, text and approval |
| `product_id` | link → products | |
| `order_item_id` | link → order_items | The purchase reviewed; marks the review as a verified purchase |
| `created_at` | datetime | |

### 25.2 `product_performance`
Daily sales figures per product, written by a nightly task for the dashboard and reports (G-40).

| Column | Type | Notes |
|---|---|---|
| `date` | date | |
| `product_id` | link → products | |
| `units_sold` | number | |
| `revenue` | number | In cents of the system currency, from the `system_amount` of the orders' payments, net of discounts, excluding tax |
| `units_returned` | number | |
| `refunded` | number | In cents of the system currency |
| `views` | number | Product page views |
| `add_to_cart_count` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

## 26. Shop Policies

Two Clause Builder documents added by the shop, built, versioned, published and kept exactly as the Clause Builder's standard documents ([[[default:specifications-global/spec-legal-documents-and-consent|Legal Documents and Consent]]](C:/dev/project-library-global/specifications-global/spec-legal-documents-and-consent.md)). Both are linked at checkout, beside the acceptance box, and in the Stripe checkout settings (G-37).

### 26.1 `returns_policy`
The shop's Returns Policy: the cancellation period, how a return is started, return delivery costs, the refund deadline and the refund currency.

| Column | Type | Notes |
|---|---|---|
| `category` | string | |
| `title` | string | |
| `clause` | string | |
| `sort_order` | number | Order within the category |
| `is_seeded` | bool | Seeded clauses can be edited, not deleted |
| `is_active` | bool | Published |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 26.2 `delivery_policy`
The shop's Delivery Policy: the countries delivered to, delivery options and times, delivery charges, and what happens to a lost or damaged parcel.

| Column | Type | Notes |
|---|---|---|
| `category` | string | |
| `title` | string | |
| `clause` | string | |
| `sort_order` | number | Order within the category |
| `is_seeded` | bool | Seeded clauses can be edited, not deleted |
| `is_active` | bool | Published |
| `created_at` | datetime | |
| `updated_at` | datetime | |

---

# Mybizz-Subs tables

Mybizz-Subs applies the common tables, the selling module, shipping, and the subscription tables below. Every table below is a trade table; no common table links to one. Money follows the common rules: whole minor units, in the system currency unless the row names a currency.

## 27. Subscriptions

### 27.1 `membership_plans`
The plans the client sells (SUB-01).

| Column | Type | Notes |
|---|---|---|
| `plan_id` | string | Unique id |
| `name` | string | |
| `slug` | string | Unique; public address `/join/{slug}` |
| `description` | string | |
| `kind` | string | `membership` / `box` / `retainer` |
| `price` | number | Per billing interval, in the system currency, excluding tax |
| `billing_interval` | string | `week` / `month` / `quarter` / `year` |
| `joining_fee` | number | Charged once at joining; `0` = none |
| `intro_price` | number | Reduced price of the first periods; empty = none; `0` = free |
| `intro_periods` | number | Number of periods at `intro_price` |
| `minimum_term_periods` | number | `0` = none |
| `notice_days` | number | Notice before a cancellation takes effect; never longer than the member's country's rule set allows (G-37) |
| `booking_allowance` | number | Bookings per period (G-31); empty = unlimited; `0` = none |
| `one_to_one_allowance` | number | One-to-one sessions per period; `0` = none |
| `product_discount_percent` | number | Discount on selling-module products for members |
| `direct_debit_allowed` | bool | Members may pay by Direct Debit |
| `tax_code` | string | Stripe tax code |
| `stripe_product_id` | string | |
| `stripe_price_id` | string | The current Stripe price; a price change creates a new Stripe price |
| `status` | string | `draft` / `on_sale` / `retired` |
| `sort_order` | number | On the pricing page |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 27.2 `memberships`
One member on one plan (SUB-02). Never deleted; the status changes.

| Column | Type | Notes |
|---|---|---|
| `membership_number` | string | `MB-{year}-{sequence}` |
| `contact_id` | link → contacts | The member |
| `plan_id` | link → membership_plans | |
| `status` | string | `pending` / `active` / `past_due` / `paused` / `cancelling` (notice running) / `ended` |
| `payment_route` | string | `stripe` (card or Direct Debit by Stripe Billing) / `manual` (bank transfer or cash against Mybizz invoices) |
| `stripe_customer_id` | string | |
| `stripe_subscription_id` | string | |
| `currency` | string | The currency the member pays in |
| `current_period_start` | date | |
| `current_period_end` | date | |
| `started_at` | datetime | |
| `minimum_term_ends_on` | date | |
| `cancel_requested_at` | datetime | |
| `ends_on` | date | When the notice runs out; empty while active |
| `paused_from` | date | |
| `paused_until` | date | Empty = until resumed |
| `card_token` | string | Random token behind the membership card's QR code |
| `delivery_address` | simpleObject | `box` plans: where each box is sent |
| `created_at` | datetime | |
| `updated_at` | datetime | |
| `metadata` | simpleObject | Client-level attributes (common aspect 4) |

### 27.3 `membership_events`
The history of every membership (SUB-02). Append-only.

| Column | Type | Notes |
|---|---|---|
| `membership_id` | link → memberships | |
| `event` | string | `joined` / `renewed` / `payment_failed` / `payment_recovered` / `paused` / `resumed` / `plan_changed` / `cancel_requested` / `cancel_withdrawn` / `ended` |
| `detail` | simpleObject | For example the old and new plan |
| `actor` | string | `user` / `member` / `system` / `stripe` |
| `actor_user_id` | link → users | When `actor` is `user` |
| `stripe_event_id` | string | When the event came from Stripe; duplicates ignored |
| `created_at` | datetime | |

### 27.4 `membership_charges`
Each period's charge (SUB-02), linking the membership to the common financial records.

| Column | Type | Notes |
|---|---|---|
| `membership_id` | link → memberships | |
| `period_start` | date | |
| `period_end` | date | |
| `stripe_invoice_id` | string | `stripe` route: the invoice Stripe Billing issued |
| `stripe_invoice_number` | string | The number the books record |
| `invoice_id` | link → invoice | `manual` route: the Mybizz invoice for the period |
| `payment_ids` | links → payments | |
| `order_id` | link → shop_orders | `box` plans: the period's box order |
| `status` | string | `open` / `paid` / `failed` / `void` |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 27.5 `box_contents`
What each period's box holds (SUB-01, G-42). One row per plan, period and variant.

| Column | Type | Notes |
|---|---|---|
| `plan_id` | link → membership_plans | A `box` plan |
| `period_start` | date | |
| `variant_id` | link → product_variants | |
| `quantity` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 27.6 `member_content`
Content shown only to members of named plans (SUB-03).

| Column | Type | Notes |
|---|---|---|
| `content_type` | string | `page` / `blog_post` / `file` / `course` |
| `page_id` | link → pages | |
| `blog_post_id` | link → blog_posts | |
| `file_id` | link → files | |
| `course_id` | link → courses | |
| `plan_ids` | links → membership_plans | Plans whose members may see it |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 27.7 `courses`
An ordered series of members-only lessons (SUB-03).

| Column | Type | Notes |
|---|---|---|
| `title` | string | |
| `slug` | string | Unique |
| `description` | string | |
| `status` | string | `draft` / `published` / `archived` |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 27.8 `course_lessons`

| Column | Type | Notes |
|---|---|---|
| `course_id` | link → courses | |
| `page_id` | link → pages | The lesson's page, with its text and video |
| `sort_order` | number | |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### 27.9 `lesson_progress`

| Column | Type | Notes |
|---|---|---|
| `lesson_id` | link → course_lessons | |
| `contact_id` | link → contacts | |
| `completed_at` | datetime | |
| `created_at` | datetime | |

### 27.10 `member_checkins`
Attendance (SUB-03). Append-only.

| Column | Type | Notes |
|---|---|---|
| `membership_id` | link → memberships | |
| `method` | string | `qr` / `manual` |
| `booking_id` | link → bookings | When the check-in is for a booked class |
| `checked_in_by_id` | link → users | |
| `checked_in_at` | datetime | |
| `created_at` | datetime | |

---

*End of `authoritative-schema`*
