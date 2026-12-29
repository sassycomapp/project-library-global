---
title: "shared-f-009-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-571e1639"
type: feature
aliases: ["mb-571e1639"]
---
# shared-f-009 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## DataRequestsForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `privacy.DataRequestsForm` |
| Purpose | Record and answer people's requests about their data, with each deadline |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/data-requests` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_add` | `Button` (filled) | Filled: “Record request” is the main action | — | — | `privacy.add.button.tooltip` |
| `dd_status` | `DropdownMenu` (outlined) | “State”: one of three states, picked in one field without taking screen space | — | — | `privacy.status.tooltip` |
| `dg_requests` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `lnk_request` | `Link` | Opens the request | — | — | `privacy.open.tooltip` |
| `dlg_request` | `Dialog`, modal detail 640px | Keeps the list in place | — | — | — |
| `dd_kind` | `DropdownMenu` (outlined) | “Request”: one of six kinds, picked in one field without taking screen space | — | — | `privacy.kind.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Person's email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `privacy.email.tooltip` |
| `txt_name` | `TextBox` (outlined) | One line for “Person's name”, with the label and `error` state built in | — | — | `privacy.name.tooltip` |
| `dp_received` | `DatePicker` | “Received on” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `privacy.received.tooltip` |
| `dd_via` | `DropdownMenu` (outlined) | “How it came”: one of a fixed set, picked in one field without taking screen space | — | — | `privacy.via.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |
| `btn_find` | `Button` (outlined) | Outlined: “Find records” ranks below the main action | — | — | `privacy.find.button.tooltip` |
| `rp_rows` | `RepeatingPanel` (standard) of `ListItem` | The records found, by table | — | — | — |
| `btn_export` | `Button` (outlined) | Outlined: “Make copy” ranks below the main action (fresh sign-in check) | — | — | `privacy.export.button.tooltip` |
| `btn_erase` | `Button` (text) | Text button: “Erase” is a side action, kept quiet (destructive, fresh sign-in check) | — | — | `privacy.erase.button.tooltip` |
| `sw_restrict` | `Switch` beside a `Text` | An on or off setting; the `Text` names it, as `Switch` has no text of its own | — | — | `privacy.restrict.tooltip` |
| `btn_extend` | `Button` (text) | Text button: “Extend deadline” is a side action, kept quiet | — | — | `privacy.extend.button.tooltip` |
| `txt_outcome` | `TextArea` (outlined) | “What was done” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `privacy.outcome.tooltip` |
| `btn_close` | `Button` (outlined) | Outlined: “Close request” ranks below the main action | — | — | `privacy.close.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms erasure | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| rows and detail | `data_requests` | `kind`, `subject_email`, `subject_name`, `received_at`, `received_via`, `due_at`, `status`, `outcome`, `restricted`, `extension_reason`, `subject_rows` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, filter | `form_show`, `dd_status_change` | `list_data_requests` | Requests with deadlines |
| Record | `btn_save_click` | `record_data_request` | Added |
| Find | `btn_find_click` | `find_subject` | Records listed |
| Make copy | `btn_export_click` | `run_access_export` | A link |
| Erase | `btn_erase_click` | `run_erasure` | Erased after confirmation |
| Restrict | `sw_restrict_change` | `set_restriction` | Saved |
| Extend | `btn_extend_click` | `extend_data_request` | New deadline |
| Close | `btn_close_click` | `close_data_request` | Closed |
| Start a request | `btn_add_click` | none | The dialog opens empty |
| Open a request | `lnk_request_click` | none | The dialog opens with that request |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:privacy_tip` |
| Heading | `privacy.empty.heading` |
| Body text | `privacy.empty.body` |
| Primary action | `btn_add` |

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
| `privacy.title` | Data requests |
| `privacy.add.button.tooltip` | Note a new request. |
| `privacy.add.button` | Record request |
| `privacy.status.tooltip` | Filter by state. |
| `privacy.status.label` | State |
| `privacy.grid.who.column` | Person |
| `privacy.grid.kind.column` | Request |
| `privacy.grid.due.column` | Due |
| `privacy.grid.status.column` | State |
| `privacy.open.tooltip` | Work on this request. |
| `privacy.open` | Open |
| `privacy.detail.title` | Request |
| `privacy.kind.tooltip` | What the person asks for. |
| `privacy.kind.label` | Request |
| `privacy.email.tooltip` | Used to find their records. |
| `privacy.email.label` | Person's email |
| `privacy.name.tooltip` | Their name. |
| `privacy.name.label` | Person's name |
| `privacy.received.tooltip` | The day it arrived. |
| `privacy.received.label` | Received on |
| `privacy.via.tooltip` | Email, phone and so on. |
| `privacy.via.label` | How it came |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `privacy.find.button.tooltip` | Find the person's records. |
| `privacy.find.button` | Find records |
| `privacy.export.button.tooltip` | Make a copy of their data. |
| `privacy.export.button` | Make copy |
| `privacy.erase.button.tooltip` | Erase their data. |
| `privacy.erase.button` | Erase |
| `privacy.restrict.tooltip` | No marketing, automatic messages or AI. |
| `privacy.restrict.label` | Restrict use |
| `privacy.extend.button.tooltip` | Add one or two months. |
| `privacy.extend.button` | Extend deadline |
| `privacy.outcome.tooltip` | Or why it was refused. |
| `privacy.outcome.label` | What was done |
| `privacy.close.button.tooltip` | Mark it done or refused. |
| `privacy.close.button` | Close request |
| `privacy.empty.heading` | No requests |
| `privacy.empty.body` | Record a request as soon as it arrives. |
| `privacy.erase.body` | Erase this person's data? This cannot be undone. |
| `privacy.fresh.message` | Confirm your sign-in first. |
| `privacy.extend.error` | It is too late to extend. |
| `privacy.kind.access` | A copy of their data |
| `privacy.kind.rectification` | Correction |
| `privacy.kind.erasure` | Erasure |
| `privacy.kind.restriction` | Restriction |
| `privacy.kind.objection` | Objection |
| `privacy.kind.portability` | Data to take elsewhere |
| `help.process.data_request` | Answer a data request |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.data_request` | `privacy_request` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-30 | The whole of answering |
