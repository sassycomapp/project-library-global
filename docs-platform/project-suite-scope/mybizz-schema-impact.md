---
title: "mybizz-schema-impact"
updated: "2026-12-28"
doc-id: "mb-d4a62dbc"
type: specification
tags: ["database"]
aliases: ["mb-d4a62dbc"]
---
# Mybizz Project Suite — Schema Impact

The changes the suite design made to `authoritative-schema.md`, and each product's selection. The schema itself is the single home of every table and column; this document records what changed and why.

## 1. Changes to `authoritative-schema.md`

| # | Change | Reason |
|---|---|---|
| 1 | Feature numbers rewritten to the register (`f-nnn`) | One numbering for the suite |
| 2 | `payments.method`: `stripe_reader` and `cheque` removed; `direct_debit` added | No card readers; no cheques; Direct Debit for Mybizz-Subs memberships (decisions 2 and 9) |
| 3 | `payment_config.stripe_terminal_location_ids` removed | No card readers |
| 4 | `sales_orders.stripe_tax_calculation_id` removed | It served card-reader sales only |
| 5 | Section 23 (`credit_applications`, `customer_accounts`), `selling_settings.credit_accounts_enabled` and `sales_orders.customer_account_id` removed | No credit facilities |
| 6 | `contacts.pay_on_invoice_allowed` and `contacts.payment_terms_days` added; `sales_orders.pay_on_invoice` now means the customer's invoice terms | Invoice terms are a common feature (f-032), set per customer |
| 7 | `courier_connections.platform`: `easyship` only; the table is the client's one Easyship account | One shipping aggregator (decision 10) |
| 8 | `team_calendars` and `appointments` removed; `calendar_connections` added (section 2.9); `bookings` gains `lead_id` and `google_event_id`; `payment_option` and `payment_status` gain `none` and `membership`; `services` gains `buffer_minutes` and loses its duplicate `team_members` and `active` columns | One booking engine for every product (f-031) |
| 9 | `leads`: duplicate `contact` removed (`converted_to_contact_id` stays); `service` and `assigned_to` renamed `service_id` and `assigned_to_id` | One naming rule; lead stages are f-016 |
| 10 | Mybizz-FDA tables (section 12): every link column named `{target}_id`; `messages.email_message_id` added | One naming rule; the email channel uses the common email tables (f-018) |
| 11 | `ai_usage` moved to the common tables (section 1.12), its columns as [[[default:shared-features/shared-f-022/shared-f-022-schema]]](C:/dev/project-library-global/shared-features/shared-f-022/shared-f-022-schema.md) sets out | One AI layer (f-022, decision 1) |
| 12 | Section 27 added: ten subscription tables for Mybizz-Subs | f-050 to f-052 |
| 13 | Table groups regrouped (selling settings, shipping, product feeds, subscriptions); total 132 tables | The register's homes; the previous total missed two policy tables |

| 14 | `activity_log`, `webhook_log`, `business_profile`, `config`, `contacts` and `daily_summary`: the duplicate columns Mybizz-FDA had beside the Mybizz-CS columns of the same meaning removed (`actor_user`, `action`, `summary`, `channel`, `external_id`, `signature_valid`, `payload`, `website`, `privacy_notice_url`, `palette` in `config`, `setup_complete`, `setup_step`, `full_name` in `contacts`, `day`); `activity_log` gains `actor`, `object_type` and `object_id` for every application | One feature, one design |

## 2. Each product's selection

| Application | Tables applied | Scope document |
|---|---|---|
| Mybizz-FDA | 36 | none: tables applied whole (suite design section 4.2); retired, last held at `0e84ff2` |
| Mybizz-Subs | 105 | none: tables applied whole (suite design section 4.2); retired, last held at `08d587f` |
| Mybizz-CS | 96 | none: tables applied whole (suite design section 4.2) |
| Mybizz-Ecom | 99 | none: tables applied whole (suite design section 4.2); retired, last held at `a81318d` |

Every one of the 132 tables is applied by at least one application.

## 3. App 1 state

- `mb-3-cs-app1` holds tables built to the earlier schema. Its `schema-migration-log.md` records the change (row of 2026-12-11), applied with the financial realignment when the Mybizz-CS build resumes. App 1 holds development data only.
- `mb-1-fda-app1` holds only the `files` and `users` tables; PDLF builds its schema from the `{folder}-schema.md` of each feature the register gives `mb-1-fda`.
- No application is live, so no client data is affected.

## Links

- **Uses:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (the single home of tables); [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (which features each product uses); [[[default:shared-features/shared-f-022/shared-f-022-schema]]](C:/dev/project-library-global/shared-features/shared-f-022/shared-f-022-schema.md) (AI tables).
- **Topics:** database.
