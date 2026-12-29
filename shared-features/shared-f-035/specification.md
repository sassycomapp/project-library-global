---
title: "shared-f-035-specification"
updated: "2026-12-28"
doc-id: "mb-47a6848f"
type: feature
tags: ["payments", "reports"]
aliases: ["mb-47a6848f"]
---
# shared-f-035 — Specification

Rule numbers are those of `scope.md`. The valuation rules are in [[[default:shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md) and [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md); the accounting layer's general rules are in [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md).

## 1. Behaviour

### 1.1 Expenses

1. Finance & Reports → Expenses lists expenses by date. `save_expense` records date, supplier, category, description, amount paid (tax included), tax amount, payment method and notes; the receipt is a photo taken on a phone or an uploaded image or PDF of at most 10 MB, stored by f-008 in `expenses/receipts/` and linked by `receipt_r2_key`.
2. `void_expense` sets `void`; a void expense is left out of every report and export.
3. Categories are seeded with common ones (advertising, bank and card charges, equipment, insurance, motor and travel, office and phone, premises, professional fees, software and subscriptions, stock and materials, training, other) in the business language and are editable; a category in use is made inactive, not deleted.

### 1.2 Reports

Finance & Reports → Accounts holds these, each for a chosen period and computed by the server from the source records. While sample data exists the screens show it (f-015 rule 11); every export, downloaded file and emailed statement leaves sample rows out (f-015 `is_sample`):

1. **Profit and loss by month:** income is succeeded payments less refunds and chargebacks, plus chargeback reversals (f-036), each at its `system_amount` less its tax share in the system currency, less the part that paid for prepaid vouchers (invoice lines of `item_type` `gift_card`), which is held for the customer, not earned, until a `voucher` payment spends it, which counts as income when made; costs are expenses less their tax, by category, and Stripe fees; then realised exchange gains and losses; then the result.
2. **Outstanding invoices:** each `sent`, `partially_paid` or `overdue` invoice with its amount due and its age band (rule 5), with totals per band.
3. **Tax:** tax collected from issued invoices less credit notes, by month of tax point, at `tax_amount_system`, with reverse-charge sales listed apart; tax paid from expenses.
4. **Customer statements:** `customer_statement(contact, from, to)` builds the PDF (opening balance, each document and payment, running and closing balance) in the customer's language and currency; it is downloaded or emailed through f-018.
5. Sales documents of product features (for example Mybizz-Subs membership charges under Stripe's invoice number) enter the reports and exports through `register_sales_documents(source, fn)`, where `fn(from, to)` returns them in the same shape as invoices.

### 1.3 Settlement entries

1. Accounts → Awaiting conversion lists `payments` with status `awaiting_conversion`. `enter_conversion(payment, system_amount)` stores the amount received in the system currency, computes `realised_fx_gain_loss` by [[[default:shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md), and sets `succeeded`.
2. A payment's realised gain or loss is that of [[[default:shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md): for a payment, settled `system_amount` less the invoice's `system_amount` × payment `amount` ÷ invoice `total_amount`; for a refund or chargeback, the original payment's `system_amount` × refunded `amount` ÷ original `amount`, less the refund's `system_amount`; zero when the currency is the system currency. All in `Decimal`, half-up to minor units.

### 1.4 Accounting exports

1. Accounts → Export has one period (From and To, the last calendar month by default) and four buttons: Download for Xero, Download for QuickBooks, Download for Wave and Download ledger CSV. Each runs the background task `build_accounting_export(package, from, to)`, which writes `exports/accounting-{package}-{from}-{to}.zip` through f-008 and offers it for download; the ZIP holds the files of the package and a `README.txt` naming, in order, the screen of the package where each file is imported.
2. The period holds: customers with an exported invoice or payment; invoices issued in the period that are not draft or cancelled, and credit notes issued in the period with negative amounts, one row per line; succeeded payments, refunds, chargebacks and chargeback reversals settled in the period; their Stripe fees; recorded expenses dated in the period; registered sales documents (1.2 step 5).
3. Every file is UTF-8 CSV with a header row copied exactly from the package's current import template (read at build time), filling only the columns of the tables below. Amounts are plain decimals with the currency's decimal places and a dot, with no separator or symbol. Dates are `MM/DD/YYYY` when `business_profile.country` is `US`, else `DD/MM/YYYY`. Invoice lines are written excluding tax; an invoice's own fields repeat on each line. A file over a package's row limit is split into numbered files.
4. No package imports payments against invoices from a file, so money that moved is written as a bank statement in the system currency, for the account that received it (for example a Stripe clearing account):

| Money | Amount | Payee | Description | Reference |
|---|---|---|---|---|
| Payment | `system_amount`, positive | Contact's full name | `Payment {invoice_number} ({method})` | `gateway_reference`, else the payment's id |
| Refund | `system_amount`, negative | Contact's full name | `Refund {invoice_number} ({method})` | `gateway_reference`, else the refund's id |
| Chargeback; chargeback reversal | `system_amount`, negative; positive | Contact's full name | `Chargeback {invoice_number}`; `Chargeback reversed {invoice_number}` | `gateway_reference`, else the row's id |
| Stripe fee | `fee`, negative | `Stripe` | `Stripe fee {invoice_number}` | The payment's `gateway_reference` |
| Expense | `amount`, negative | `supplier` | `{category}: {description}` | `expense_id` |

The date is `settled_at` for a payment, refund and fee, `expense_date` for an expense.

A `voucher` payment and its refund move no money and are not written to a statement: the invoice (or credit note) it settles carries an extra line "Gift card ····{last 4}" for the voucher amount, negative on an invoice, coded to the gift-card account; a line of `item_type` `gift_card` is coded to that account too. The account is the code the client sets in Mybizz-Ecom (`gift_card_account_code`, f-067); `README.txt` tells the accountant to make it a liability account with no tax, and the ledger CSV has it as a fixed account "Gift cards".

5. **Xero:**

| File | Imported at | Columns filled |
|---|---|---|
| `contacts.csv` | Contacts → Import | `ContactName`, `EmailAddress`, `FirstName`, `LastName`, `PhoneNumber`, `POAddressLine1`, `POAddressLine2`, `POCity`, `PORegion`, `POPostalCode`, `POCountry` |
| `sales-invoices.csv` | Sales → Invoices → Import, "Tax exclusive" | `ContactName`, `EmailAddress`, `InvoiceNumber`, `InvoiceDate`, `DueDate`, `Description`, `Quantity`, `UnitAmount`, `AccountCode` (`200`), `Currency` |
| `bank-statement.csv` | Bank accounts → the account → Import a statement | `Date`, `Amount`, `Payee`, `Description`, `Reference` |

`TaxType` is left empty, so Xero applies the Sales account's rate; Xero imports the invoices as drafts for the accountant to approve, and `README.txt` tells the accountant to check reverse-charge and foreign sales against the Tax report (1.2 step 3).

6. **QuickBooks Online:**

| File | Imported at | Columns filled |
|---|---|---|
| `customers.csv` | Customers → Import customers | `Name`, `Email`, `Phone`, `Street`, `City`, `State`, `ZIP`, `Country` |
| `invoices.csv` | Settings → Import data → Invoices | `InvoiceNo`, `Customer`, `InvoiceDate`, `DueDate`, `Memo`, `Item(Product/Service)` (`Services`), `ItemDescription`, `ItemQuantity`, `ItemRate`, `ItemAmount` |
| `bank-statement.csv` | Transactions → Bank transactions → Upload from file | `Date`, `Description` (Payee and Description joined with " — "), `Amount` |

`invoices.csv` is split at 100 invoices or 1,000 rows, whichever comes first. A US QuickBooks company with automated sales tax cannot import invoices from a file; `README.txt` tells that client to skip `invoices.csv`.

7. **Wave:**

| File | Imported at | Columns filled |
|---|---|---|
| `customers.csv` | Sales & Payments → Customers → Import from CSV | Company name, first name, last name, email, phone, address lines 1 and 2, city, province or state, postal or zip code, country |
| `invoices.csv` | Wave Connect (Google Sheets add-on), Upload → Invoices | Customer, invoice number, invoice date, due date, item description, quantity, price |
| `transactions.csv` | Accounting → Transactions → Upload a bank statement | `Date`, `Description` (Payee and Description joined with " — "), `Amount` |

`invoices.csv` has a blank row between invoices, as Wave Connect requires; `README.txt` tells the client to paste it into the Wave Connect invoice sheet.

8. **Ledger CSV:** one row per journal line derived from the source records, with columns `date`, `journal`, `reference`, `account`, `description`, `debit`, `credit`, `currency`, `amount_document`, `exchange_rate`, all in the system currency except `amount_document`. The fixed accounts are Sales, Tax payable, Receivables, Stripe clearing, Bank and cash, Stripe fees, Expenses by category, Tax reclaimable and Realised exchange gains and losses. Each issued invoice, credit note, payment, refund, chargeback, fee and expense makes a balanced journal; the invoice row carries its `exchange_rate` and the payment row its `actual_rate`.

### 1.5 Financial audit trail

1. `log_financial_action(entity, entity_id, action, before, after)` appends a `financial_audit_log` row with the acting user and role, inside the transaction of the action. f-032, f-034 and f-035 call it for every action of rule 10.
2. f-035 registers with f-008 `register_archive("financial_audit_log", 30, "financial-audit/", "move")`; the rows are never deleted while the instance exists (Baseline). Accounts → Audit trail lists rows for the Owner, filtered by date, entity and user: the last 30 days from the table, older rows through f-008 `list_history("financial_audit", …)`, so the whole trail shows in one view.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `save_expense`, `void_expense` | Owner, Manager, Admin | Fields, receipt | Expense | `invalid`, `file_too_large` |
| `save_expense_category` | Owner, Manager | Name, description, active | Category | `invalid` |
| `get_profit_and_loss`, `get_outstanding`, `get_tax_report` | Owner, Manager | Period | Report | `invalid` |
| `customer_statement` | Owner, Manager | Contact, period, send or download | PDF | `invalid` |
| `enter_conversion` | Owner, Manager | Payment, system amount | Payment | `invalid`, `not_awaiting` |
| `build_accounting_export` | Owner, Manager | Package, period | Export file | `invalid`, `busy` |
| `get_financial_audit` | Owner | Filters | Rows | — |

Server-only: `register_sales_documents`, `log_financial_action`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `invoice`, `credit_notes`, `payments` (f-032) | Reports, exports | `enter_conversion` (payment settlement fields only) |
| `expenses`, `expense_categories` | Reports, exports | Expense forms |
| `financial_audit_log` | Audit trail | Every financial action |
| `exports/`, `expenses/receipts/` (f-008) | Downloads | Exports, receipts |

## 4. Integrations

No outside service. Exports are files the client imports; receipts and exports are in the client's own bucket (f-008).

## 5. Security

- Accounts, exports and statements are server-built after the role check; a receipt or export is served only to the Owner and Managers.
- Money arithmetic is in `Decimal` on the server; no form computes money.
- The audit trail is append-only; no function edits or deletes a row.
- Expenses, receipts and financial records are kept 10 years and are business records (f-009 `keep`).

## 6. Text and languages

Reports, statements, category names and `README.txt` are in the business language; a customer statement is in the customer's language (decision 26). Export column headers are the packages' own and are never translated.

## Links

- **Governs:** [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md) (the accounting layer's rules); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md) (chargeback reversals in reports); [[[default:shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md) (realised gain or loss); [[[default:shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) (valuation rates); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (building accounting exports); [[[default:anvil-docs/other-concepts/creating-pdf-files/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/creating-pdf-files/quickstart.md) (customer statements); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md).
- **Built from:** [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md); [[[default:shared-features/shared-f-035/shared-f-035-schema]]](C:/dev/project-library-global/shared-features/shared-f-035/shared-f-035-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-035/tests]]](C:/dev/project-library-global/shared-features/shared-f-035/tests.md).
- **Topics:** payments; reports.
