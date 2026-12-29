---
title: "shared-f-002-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-0d670353"
type: feature
aliases: ["mb-0d670353"]
---
# shared-f-002 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## VaultForm

The icon of the "Set" state takes `theme:status-success` and that of "Not set" `theme:status-pending`.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.VaultForm` |
| Purpose | The Owner keeps the business's keys for outside services, behind a second code |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `vault` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `text_intro` | `Text` | Says what the Vault is | body-medium | — | — |
| `card_enrol` | `Card` with `CardContentContainer` | Keeps everything about “Set up your Vault code” together as one subject | — | — | — |
| `hdg_enrol` | `Heading` | Names the “Set up your Vault code” panel, as `Card` has no title of its own | title-medium | — | — |
| `img_qr` | `Image` (standard) | The theme has no picture component | — | — | — |
| `txt_code` | `TextBox` (outlined) | One line for “6-digit Vault code”, with the label and `error` state built in | — | — | `vault.code.tooltip` |
| `btn_confirm_enrol` | `Button` (filled) | Filled: “Confirm code” is the main action while setting up the code | — | — | `vault.enrol.confirm.button.tooltip` |
| `btn_open` | `Button` (filled) | Filled: “Open Vault” is the main action while the Vault is closed | — | — | `vault.open.button.tooltip` |
| `btn_reset` | `Button` (text) | Text button: “Lost your authenticator?” is a side action, kept quiet | — | — | `vault.reset.button.tooltip` |
| `btn_close` | `Button` (outlined) | Outlined: “Close Vault” ranks below the main action while open | — | — | `vault.close.button.tooltip` |
| `dg_entries` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `text_state` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
| `ibm_row` | `IconButtonMenu` | Row actions | — | — | `vault.row.menu.tooltip` |
| `mnu_set` | `MenuItem` | Menu row “Enter key” acts on its own row only | — | — | `vault.row.set.tooltip` |
| `mnu_delete` | `MenuItem` | Menu row “Delete” acts on its own row only | — | — | `vault.row.delete.tooltip` |
| `dlg_value` | `Dialog`, modal form 480px | Keeps the list in view | — | — | — |
| `txt_value` | `TextBox` (outlined) | `hide_text` hides the value | — | — | `vault.value.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms a deletion and names what stops working | — | — | — |
| `text_message` | `Text` | Error or state, with an icon | body-medium | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| entry rows | `vault` | `name`, `feature`, `updated_at`, `updated_by`, `entered_by`; never `value` |
| enrolled, locked, open | `vault_codes` | `enrolled_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `vault_status` | The set-up, closed or open view; a fresh sign-in is asked first where needed |
| Start setting up | `form_show` | `vault_start_enrolment` | The QR picture shows |
| Confirm code | `btn_confirm_enrol_click` | `vault_confirm_enrolment` | The Vault opens |
| Open | `btn_open_click` | `vault_open`, `vault_list` | Entries show, or the code is refused |
| Store a key | `btn_save_click` | `vault_save` | Stored; the field is cleared |
| Delete a key | `mnu_delete_click` | `vault_delete` | Removed after confirmation |
| Close | `btn_close_click`, `form_hide` | `vault_close` | Closed |
| Reset code | `btn_reset_click` | `vault_request_code_reset` | An email is sent |
| Open the reset link | `form_show` | `vault_complete_code_reset` | The code is cleared; set up again |
| Enter or replace a key | `mnu_set_click` | none | The dialog opens for that key |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:key` |
| Heading | `vault.empty.heading` |
| Body text | `vault.empty.body` |
| Primary action | `btn_close` |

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
| `vault.intro.body` | Keys for your outside services are kept here, encrypted. A saved key is never shown again. |
| `vault.enrol.title` | Set up your Vault code |
| `vault.enrol.qr.label` | Scan this with your authenticator app |
| `vault.code.tooltip` | The code your authenticator shows for the Vault. |
| `vault.code.label` | 6-digit Vault code |
| `vault.enrol.confirm.button.tooltip` | Finish setting up your code. |
| `vault.enrol.confirm.button` | Confirm code |
| `vault.open.button.tooltip` | Open for five minutes. |
| `vault.open.button` | Open Vault |
| `vault.reset.button.tooltip` | Get an email to set a new Vault code. |
| `vault.reset.button` | Lost your authenticator? |
| `vault.close.button.tooltip` | Close it now. |
| `vault.close.button` | Close Vault |
| `vault.grid.name.column` | Key |
| `vault.grid.state.column` | State |
| `vault.grid.feature.column` | Used for |
| `vault.grid.updated.column` | Last changed |
| `vault.grid.by.column` | Changed by |
| `vault.state.set` | Set |
| `vault.state.empty` | Not set |
| `vault.row.menu.tooltip` | Enter or delete this key. |
| `vault.row.menu` | Actions |
| `vault.row.set.tooltip` | Enter a new value. |
| `vault.row.set` | Enter key |
| `vault.row.replace` | Replace key |
| `vault.row.delete.tooltip` | Remove this key. |
| `vault.row.delete` | Delete |
| `vault.value.dialog.title` | Enter key |
| `vault.value.tooltip` | Paste the key. It is hidden. |
| `vault.value.label` | Value |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `vault.empty.heading` | No keys to enter |
| `vault.empty.body` | Nothing in your setup needs a key yet. |
| `vault.code.error` | That code was not accepted. |
| `vault.locked.message` | Locked for 15 minutes after five wrong codes. |
| `vault.closed.message` | The Vault closed. Open it again. |
| `vault.reset.sent.message` | Check your email. The link lasts 10 minutes. |
| `vault.reset.link.error` | This link has expired or was used. |
| `vault.value.refused.error` | This key was not accepted by the service. |
| `vault.delete.body` | Delete this key? {feature} stops working until you enter a new one. |
| `common.delete.button` | Delete |
| `help.process.vault_setup` | Set up and open the Vault |
| `help.process.vault_key` | Store a key |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.vault_setup` | `vault_open` |
| `help.process.vault_key` | `vault_store_key` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-05 | The whole of storing a key |
