---
title: "shared-f-047-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-96e6006c"
type: feature
aliases: ["mb-96e6006c"]
---
# shared-f-047 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## SmsTab

Shown inside `settings.ChannelsTab`. The four details go to the Vault, which needs a fresh sign-in; they are never shown again.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.SmsTab` |
| Purpose | Connect the business's own Android phone for text messages |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `channels` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_sms` | `Card` with `CardContentContainer` | Keeps everything about “Text messages” together as one subject | — | — | — |
| `hdg_sms` | `Heading` | Names the “Text messages” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_steps` | `Text` | The set-up steps for the phone app | body-medium | — | — |
| `text_notice` | `Text` | The cost and carrier notice (rule 7) | body-medium | — | — |
| `cb_understand` | `Checkbox` | Must be ticked before connecting | — | — | `sms.understand.tooltip` |
| `txt_user` | `TextBox` (outlined) | One line for “SMSGate username”, with the label and `error` state built in | — | — | `sms.username.tooltip` |
| `txt_password` | `TextBox` (outlined) | `hide_text` keeps “SMSGate password” unreadable on screen | — | — | `sms.password.tooltip` |
| `txt_signing` | `TextBox` (outlined) | `hide_text` keeps “Signing key” unreadable on screen | — | — | `sms.signing.tooltip` |
| `txt_passphrase` | `TextBox` (outlined) | `hide_text` keeps “Encryption passphrase” unreadable on screen | — | — | `sms.passphrase.tooltip` |
| `btn_connect` | `Button` (outlined) | Outlined: “Connect phone” ranks below the one main action of the Channels tab that holds this form (while not connected) | — | — | `sms.connect.button.tooltip` |
| `li_phone` | `ListItem` | The phone, its state and when last seen | — | — | — |
| `btn_test` | `Button` (outlined) | Outlined: “Send test” ranks below the main action | — | — | `sms.test.button.tooltip` |
| `btn_disconnect` | `Button` (text) | Text button: “Disconnect” is a side action, kept quiet (destructive) | — | — | `sms.disconnect.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms disconnecting | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| state | `channel_status` | `channel`, `status`, `detail`, `last_checked_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_channel_settings` | State |
| Connect | `btn_connect_click` | `vault_save`, then `connect_sms` | Connected, or the reason |
| Test | `btn_test_click` | `send_sms_test` | Sent |
| Disconnect | `btn_disconnect_click` | `disconnect_sms` | Removed after confirmation |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:sms` |
| Heading | `sms.empty.heading` |
| Body text | `sms.empty.body` |
| Primary action | `btn_connect` |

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
| `sms.title` | Text messages |
| `sms.steps.body` | Install SMSGate on your Android phone from its maker's GitHub page, switch on cloud server mode, set the ping interval to 10 minutes and copy its details. |
| `sms.notice.body` | Texts use your phone plan and your carrier's terms. Some carriers, especially in the United States and Canada, restrict business texting. The app is not from an app store. |
| `sms.understand.tooltip` | Confirm you have read this. |
| `sms.understand` | I understand |
| `sms.username.tooltip` | From the app. |
| `sms.username.label` | SMSGate username |
| `sms.password.tooltip` | Stored encrypted. |
| `sms.password.label` | SMSGate password |
| `sms.signing.tooltip` | Stored encrypted. |
| `sms.signing.label` | Signing key |
| `sms.passphrase.tooltip` | Stored encrypted. |
| `sms.passphrase.label` | Encryption passphrase |
| `sms.connect.button.tooltip` | Connect your phone. |
| `sms.connect.button` | Connect phone |
| `channel.state.unconfigured` | Not set up |
| `channel.state.connected` | Connected |
| `channel.state.disconnected` | Disconnected |
| `sms.test.button.tooltip` | Send a test text to you. |
| `sms.test.button` | Send test |
| `sms.disconnect.button.tooltip` | Stop using this phone. |
| `sms.disconnect.button` | Disconnect |
| `sms.empty.heading` | No phone connected |
| `sms.empty.body` | Follow the steps to connect your phone. |
| `sms.device.error` | Phone not found. Check the app is running. |
| `sms.auth.error` | The details were not accepted. |
| `sms.send.error` | The test text was not sent. |
| `sms.disconnect.body` | Disconnect this phone? No more texts are sent. |
| `sms.sent.message` | Test sent. |
| `help.process.sms` | Connect text messages |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.sms` | `settings_sms` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The wizard's channels step |
| UF-04 | The Channels tab |
