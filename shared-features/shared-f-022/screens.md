---
title: "shared-f-022-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-2055f38c"
type: feature
aliases: ["mb-2055f38c"]
---
# shared-f-022 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## AiTab

The key is held in the Vault. While AI is paused the tab says why (limit reached, or key problem). Saving a key is a Vault write, so it asks for the Vault code first.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.AiTab` |
| Purpose | The client's own AI key, model level, spending limit and usage |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `ai` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_key` | `Card` with `CardContentContainer` | Keeps everything about “Your AI key” together as one subject | — | — | — |
| `hdg_key` | `Heading` | Names the “Your AI key” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_privacy` | `Text` | The instruction to set before testing | body-medium | — | — |
| `txt_key` | `TextBox` (outlined) | `hide_text` keeps “OpenRouter key” unreadable on screen | — | — | `ai.key.tooltip` |
| `btn_test` | `Button` (outlined) | Outlined: “Test key” ranks below the main action | — | — | `ai.test.button.tooltip` |
| `dd_preset` | `DropdownMenu` (outlined) | “Level”: one of three presets, picked in one field without taking screen space | — | — | `ai.preset.tooltip` |
| `txt_ceiling` | `TextBox` (outlined) | One line for “Monthly limit, US dollars”, with the label and `error` state built in | — | — | `ai.ceiling.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `card_usage` | `Card` with `CardContentContainer` | Keeps everything about “Use this month” together as one subject | — | — | — |
| `hdg_usage` | `Heading` | Names the “Use this month” panel, as `Card` has no title of its own | title-medium | — | — |
| `li_spend` | `ListItem` | Estimated spend against the limit | — | — | — |
| `lpi_spend` | `LinearProgressIndicator` | Spend as part of the limit | — | — | — |
| `dd_month` | `DropdownMenu` (outlined) | “Month”: one of the months held, picked in one field without taking screen space | — | — | `ai.month.tooltip` |
| `dg_usage` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| level and limit | `config` | `key`, `value` (`ai_preset`, `ai_monthly_ceiling`, `ai_fallback`) |
| usage | `ai_usage` | `purpose`, `model`, `outcome`, `cost`, `created_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_ai_settings`, `get_ai_usage` | Settings and this month |
| Save | `btn_save_click` | `vault_save` for a new key, `save_ai_settings` | Saved |
| Test | `btn_test_click` | `test_ai_key` | Works, or the reason it does not |
| Choose month | `dd_month_change` | `get_ai_usage` | That month |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:auto_awesome` |
| Heading | `ai.empty.heading` |
| Body text | `ai.empty.body` |
| Primary action | `btn_test` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | none |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `ai.key.title` | Your AI key |
| `ai.zdr.body` | In your OpenRouter account, set privacy to "ZDR only", for Google and for other models, before you test the key. |
| `ai.key.tooltip` | Stored encrypted; never shown again. |
| `ai.key.label` | OpenRouter key |
| `ai.test.button.tooltip` | Send one small test request. |
| `ai.test.button` | Test key |
| `ai.preset.tooltip` | Faster and cheaper, or better. |
| `ai.preset.label` | Level |
| `ai.ceiling.tooltip` | AI stops at this amount. OpenRouter bills in US dollars. |
| `ai.ceiling.label` | Monthly limit, US dollars |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `ai.usage.title` | Use this month |
| `ai.month.tooltip` | Which month to show. |
| `ai.month.label` | Month |
| `ai.grid.purpose.column` | Used for |
| `ai.grid.model.column` | Model |
| `ai.grid.outcome.column` | Result |
| `ai.grid.cost.column` | Estimated cost, US$ |
| `ai.empty.heading` | No AI use yet |
| `ai.empty.body` | Add and test your key to start. |
| `ai.paused.ceiling.message` | AI is paused: this month's limit is reached. |
| `ai.paused.error.message` | AI is paused: check your key and test it. |
| `ai.key.error` | That key did not work. |
| `ai.saved.message` | Saved. |
| `ai.preset.fast` | Fast |
| `ai.preset.balanced` | Balanced |
| `ai.preset.premium` | Premium |
| `help.process.ai_key` | Add your AI key |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.ai_key` | `settings_ai_key` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The wizard's AI step sets the same |
| UF-04 | The AI tab |

## AssistButton

Away from its own page an assist offers copy only. Only the assists the product's features register are offered.

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.AssistButton` |
| Purpose | One button that opens the AI helper over the page |
| Screen type and width | Modal detail, 640px |
| Layout | A component placed on pages that have an assist |
| Route | None: a component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `ibtn_assist` | `IconButton` | A small control beside the field or page title | — | — | `assist.open.tooltip` |
| `dlg_assist` | `Dialog` | A floating panel that keeps the page visible | — | — | — |
| `dd_assist` | `DropdownMenu` (outlined) | “Help with”: one of the assists the role allows, picked in one field without taking screen space | — | — | `assist.kind.tooltip` |
| `txt_hint` | `TextArea` (outlined) | “A few words from you” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `assist.hint.tooltip` |
| `btn_run` | `Button` (filled) | Filled: “Write” is the main action | — | — | `assist.run.button.tooltip` |
| `lpi_wait` | `LinearProgressIndicator` | Shows the request is working or waiting | — | — | — |
| `txt_result` | `TextArea` (outlined) | The draft must be editable | — | — | `assist.result.tooltip` |
| `btn_insert` | `Button` (outlined) | Outlined: “Insert” ranks below the main action | — | — | `assist.insert.button.tooltip` |
| `btn_replace` | `Button` (outlined) | Outlined: “Replace” ranks below the main action | — | — | `assist.replace.button.tooltip` |
| `btn_append` | `Button` (outlined) | Outlined: “Add to end” ranks below the main action | — | — | `assist.append.button.tooltip` |
| `ibtn_copy` | `IconButton` | Copies in one tap | — | — | `assist.copy.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Open | `ibtn_assist_click` | `list_assists` | The page's assist chosen |
| Write | `btn_run_click` | `run_assist` | A draft, or why not |
| Use the draft | `btn_insert_click`, `btn_replace_click`, `btn_append_click` | none | Raises the component's `x-` event for the page; nothing is saved until the page saves |
| Copy the draft | `ibtn_copy_click` | none | The draft is copied |
| Cancel | `btn_cancel_click` | none | The panel closes and the page is unchanged |

### 5. Empty State

No empty state: the form asks for input and lists no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `assist.open.tooltip` | Get help writing with AI. |
| `assist.open.button` | AI helper |
| `assist.title` | AI helper |
| `assist.kind.tooltip` | What the helper should do. |
| `assist.kind.label` | Help with |
| `assist.hint.tooltip` | Anything it should include. |
| `assist.hint.label` | A few words from you |
| `assist.run.button.tooltip` | Ask the AI for a draft. |
| `assist.run.button` | Write |
| `assist.result.tooltip` | Change it before you use it. |
| `assist.result.label` | Draft |
| `assist.insert.button.tooltip` | Put it where the cursor is. |
| `assist.insert.button` | Insert |
| `assist.replace.button.tooltip` | Replace the field's text. |
| `assist.replace.button` | Replace |
| `assist.append.button.tooltip` | Add after the field's text. |
| `assist.append.button` | Add to end |
| `assist.copy.tooltip` | Copy the draft. |
| `assist.copy.button` | Copy |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `assist.paused.message` | AI is paused. Everything else works as before. |
| `assist.waiting.message` | Waiting a moment… |
| `assist.failed.message` | The AI could not answer. Nothing was changed. |
| `assist.needs_record.message` | Choose the customer or record first. |
| `assist.not_enough.message` | There is not enough history yet. |
| `help.process.assist` | Use the AI helper |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.assist` | `ai_helper` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Drafting while working |
