---
title: "shared-f-003-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-873de378"
type: feature
aliases: ["mb-873de378"]
---
# shared-f-003 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## WizardForm

Each step has its own help video and tooltip, taken from the feature it belongs to. A step that sets a Settings value has a button that opens that tab with "Return to setup". The legal step cannot be changed after it is confirmed.

### 1. Form

| Item | Value |
|---|---|
| Module path | `onboarding.WizardForm` |
| Purpose | Take the Owner through setup, one step at a time, until the business goes live |
| Screen type and width | Onboarding, 600px |
| Layout | `layouts.BlankLayout` |
| Route | `/setup` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `lpi_progress` | `LinearProgressIndicator` | Progress through the steps | — | — | — |
| `rp_steps` | `RepeatingPanel` (standard) of `ListItem` | Every step with its state; an earlier step can be opened | — | — | — |
| `li_step` | `ListItem`, `clickable` | One step with its state; a click opens an earlier step. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `wizard.step.tooltip` |
| `col_step` | `ColumnPanel` (standard) holding the step's own fields, or `btn_open_tab` | Each step belongs to its feature | — | mobile | — |
| `btn_open_tab` | `Button` (outlined) | Outlined: “Open settings” ranks below the main action (on a step that sets a Settings value) | — | — | `wizard.open_tab.button.tooltip` |
| `btn_next` | `Button` (filled) | Filled: “Save and continue” is the main action | — | — | `wizard.next.button.tooltip` |
| `btn_back` | `Button` (text) | Text button: “Back” is a side action, kept quiet | — | — | `wizard.back.button.tooltip` |
| `btn_skip` | `Button` (text) | On steps that may be skipped | — | — | `wizard.skip.button.tooltip` |
| `btn_test` | `Button` (outlined) | Outlined: “Run a test enquiry” ranks below the main action on the finish screen | — | — | `wizard.test.button.tooltip` |
| `rp_finish` | `RepeatingPanel` (standard) of `ListItem` | Channel status, booking link, first draft, contact and follow-up state | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| steps | `onboarding_steps` | `key`, `state`, `completed_at` |
| progress | `business_profile` | `onboarding_status`, `onboarding_completed_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_wizard` | Steps and the first not done |
| Continue | `btn_next_click` | `complete_step` | Saved, or what is missing |
| Skip | `btn_skip_click` | `skip_step` | Marked skipped |
| Test enquiry | `btn_test_click` | `submit_enquiry` | The path shown |
| Back | `btn_back_click` | none | The step before shows |
| Open an earlier step | `li_step_click` | none | That step shows |
| Open a Settings tab | `btn_open_tab_click` | none | `settings.SettingsForm` opens at the step's tab, with "Return to setup" |

### 5. Empty State

No empty state: the form asks for input and lists no data.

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
| `wizard.title` | Set up your business |
| `wizard.step.tooltip` | Go to this step. |
| `wizard.step.language` | Language |
| `wizard.step.business_profile` | Your business |
| `wizard.step.ai_line` | AI key and spending limit |
| `wizard.step.tone` | Tone and signature |
| `wizard.step.services` | Services |
| `wizard.step.lead_rules` | Lead rules |
| `wizard.step.team` | Team and calendars |
| `wizard.step.channels` | Channels |
| `wizard.step.storage` | Storage |
| `wizard.step.approval` | Approval |
| `wizard.step.follow_up` | Follow-ups |
| `wizard.step.legal` | Legal |
| `wizard.step.website_code` | Website line |
| `wizard.step.contact_import` | Import contacts |
| `wizard.done` | Done |
| `wizard.skipped` | Skipped |
| `wizard.open` | To do |
| `wizard.next.button.tooltip` | Save this step and go on. |
| `wizard.next.button` | Save and continue |
| `wizard.back.button.tooltip` | Go to the step before. |
| `wizard.back.button` | Back |
| `wizard.skip.button.tooltip` | Do this later. |
| `wizard.skip.button` | Skip for now |
| `wizard.open_tab.button.tooltip` | Set this up in Settings, then return here. |
| `wizard.open_tab.button` | Open settings |
| `wizard.test.button.tooltip` | Try your web form end to end. |
| `wizard.test.button` | Run a test enquiry |
| `wizard.failed.error` | This step is not complete yet. |
| `wizard.return.button` | Return to setup |
| `wizard.live.message` | Your business is live. |
| `help.process.setup` | Set up your business |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.setup` | `wizard_overview` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The whole wizard |

## HoldingForm

The footer links the published policies (D14).

### 1. Form

| Item | Value |
|---|---|
| Module path | `public_pages.HoldingForm` |
| Purpose | What the public sees before the business goes live |
| Screen type and width | Public page, 900px |
| Layout | `layouts.CustomerLayout` |
| Route | `/` until setup is complete |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `hdg_name` | `Heading` | The business name | headline-small | — | — |
| `text_body` | `Text` | The holding message | body-medium | — | — |
| `btn_sign_in` | `Button` (text) | For the team | — | — | `holding.sign_in.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| business name | `business_profile` | `business_name` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_public_header` | The name |
| Sign in | `btn_sign_in_click` | none | `auth.LoginForm` opens |

### 5. Empty State

No empty state: the form asks for input and lists no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | all |
| Customer | all |
| SignedOut | all |

### 7. Text

| Phrase key | English text |
|---|---|
| `holding.title` | Opening soon |
| `holding.body` | We are getting ready. Please come back soon. |
| `holding.sign_in.button.tooltip` | Sign in to finish setting up. |
| `holding.sign_in.button` | Team sign in |
| `help.process.holding` | Before your business opens |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.holding` | `public_holding` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | Before go-live |
