---
title: "shared-f-049-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-055f6a17"
type: feature
aliases: ["mb-055f6a17"]
---
# shared-f-049 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## ActionQueueForm

Approve is offered only on reply items, and not in draft-only mode. Admin and Staff see replies, urgent and new questions assigned to them or to no one, and booking changes assigned to them. The one filled button rule leaves repeated item actions outlined.

### 1. Form

| Item | Value |
|---|---|
| Module path | `queue.ActionQueueForm` |
| Purpose | The things that need you today; the team's home screen |
| Screen type and width | Dashboard, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/home` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `dd_kind` | `DropdownMenu` (outlined) | “Show”: one of the item types, picked in one field without taking screen space | — | — | `queue.kind.tooltip` |
| `rp_items` | `RepeatingPanel` (standard) of `Card` | Each item has a title, a line of detail and its own actions | — | — | — |
| `chip_priority` | `Chip` (assist) with icon | High or normal, as a word and icon | — | — | — |
| `btn_approve` | `Button` (outlined) | Repeated on each reply item, so not filled | — | — | `queue.approve.button.tooltip` |
| `btn_edit` | `Button` (text) | Text button: “Edit” is a side action, kept quiet | — | — | `queue.edit.button.tooltip` |
| `btn_reject` | `Button` (text) | Text button: “Reject” is a side action, kept quiet (destructive) | — | — | `queue.reject.button.tooltip` |
| `btn_snooze` | `Button` (text) | Text button: “Later” is a side action, kept quiet | — | — | `queue.snooze.button.tooltip` |
| `btn_dismiss` | `Button` (text) | Text button: “Dismiss” is a side action, kept quiet | — | — | `queue.dismiss.button.tooltip` |
| `ibm_snooze` | `IconButtonMenu` | Three fixed choices | — | — | `queue.snooze.tooltip` |
| `mnu_snooze_hour` | `MenuItem` | Menu row “In 1 hour” | — | — | `queue.snooze.hour.tooltip` |
| `mnu_snooze_tomorrow` | `MenuItem` | Menu row “Tomorrow morning” | — | — | `queue.snooze.tomorrow.tooltip` |
| `mnu_snooze_choose` | `MenuItem` | Menu row “Choose a time” | — | — | `queue.snooze.choose.tooltip` |
| `dlg_note` | `Dialog`, modal form 480px | Asks for a note, a reason, or a day and time | — | — | — |
| `txt_note` | `TextBox` (outlined) | One line for “Note”, with the label and `error` state built in | — | — | `queue.note.tooltip` |
| `dp_until` | `DatePicker` | “Day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `queue.until.tooltip` |
| `tp_until` | `TimePicker` | “Time” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `queue.until_time.tooltip` |
| `btn_save_note` | `Button` (filled) | Filled: “Save” is the main action of the dialog | — | — | `queue.note.save.button.tooltip` |
| `btn_refresh` | `Button` (text) | The empty state's action | — | — | `queue.refresh.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| items | `action_queue` | `item_type`, `priority`, `title`, `detail`, `contact_id`, `message_id`, `assigned_to_id`, `status`, `snoozed_until`, `created_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, filter, refresh | `form_show`, `dd_kind_change`, `btn_refresh_click` | `list_items` | Open items by priority then age |
| Approve | `btn_approve_click` | `approve` | Sent once; item closed |
| Edit | `btn_edit_click` | none | `inbox.ThreadForm` opens |
| Reject | `btn_reject_click` | none | The dialog asks for the reason |
| Snooze for a set time | `mnu_snooze_hour_click`, `mnu_snooze_tomorrow_click` | `snooze_item` | Hidden until then |
| Choose when it returns | `btn_snooze_click`, `mnu_snooze_choose_click` | none | The dialog asks for the day and time |
| Dismiss | `btn_dismiss_click` | none | The dialog asks for an optional note |
| Save in the dialog | `btn_save_note_click` | `reject`, `dismiss_item` or `snooze_item` | Draft rejected with its reason, item closed with any note, or item hidden until then |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:task_alt` |
| Heading | `queue.empty.heading` |
| Body text | `queue.empty.body` |
| Primary action | `btn_refresh` |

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
| `queue.title` | Needs you today |
| `queue.kind.tooltip` | Show one kind of item. |
| `queue.kind.label` | Show |
| `queue.priority.high` | Urgent |
| `queue.priority.normal` | Normal |
| `queue.approve.button.tooltip` | Send the draft as it is. |
| `queue.approve.button` | Approve |
| `queue.edit.button.tooltip` | Read and change the reply. |
| `queue.edit.button` | Edit |
| `queue.reject.button.tooltip` | Do not send this draft. |
| `queue.reject.button` | Reject |
| `queue.snooze.button.tooltip` | Hide it for a while. |
| `queue.snooze.button` | Later |
| `queue.dismiss.button.tooltip` | Close it without acting. |
| `queue.dismiss.button` | Dismiss |
| `queue.snooze.tooltip` | Choose when it returns. |
| `queue.snooze.hour` | In 1 hour |
| `queue.snooze.hour.tooltip` | Bring it back in 1 hour. |
| `queue.snooze.tomorrow` | Tomorrow morning |
| `queue.snooze.tomorrow.tooltip` | Bring it back tomorrow morning. |
| `queue.snooze.choose` | Choose a time |
| `queue.snooze.choose.tooltip` | Pick the day and time it returns. |
| `queue.note.tooltip` | A reason, or a note for the record. |
| `queue.note.label` | Note |
| `queue.note.save.button.tooltip` | Finish with what you entered. |
| `queue.note.save.button` | Save |
| `queue.until.tooltip` | When it should return. |
| `queue.until.label` | Day |
| `queue.until_time.tooltip` | What time. |
| `queue.until_time.label` | Time |
| `queue.refresh.button.tooltip` | Look for new items. |
| `queue.refresh.button` | Refresh |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `queue.empty.heading` | Nothing needs you |
| `queue.empty.body` | New replies and warnings appear here. |
| `queue.handled.message` | This reply was already handled. |
| `queue.failed.error` | Not sent. It stays here. |
| `help.process.queue` | Work through your queue |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.queue` | `queue_overview` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-12 | Approve, edit, reject |
| UF-01 | The screen after sign-in |

## ApprovalTab

The pledge itself is given once, in the setup wizard. The Follow-ups panel (`card_follow`) and `save_follow_up_settings` are built with the f-021 ticket that builds that function; until then the panel is not shown and `btn_save` saves the other settings.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.ApprovalTab` |
| Purpose | How replies are approved, who is told about urgent enquiries and how follow-ups run |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `approval` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_mode` | `Card` with `CardContentContainer` | Keeps everything about “Sending replies” together as one subject | — | — | — |
| `hdg_mode` | `Heading` | Names the “Sending replies” panel, as `Card` has no title of its own | title-medium | — | — |
| `rg_mode` | `RadioGroupPanel` with `RadioButton` | One of three, all visible | — | — | `approval.mode.tooltip` |
| `text_pledge` | `Text` | Shows the recorded pledge and its date | body-medium | — | — |
| `card_front` | `Card` with `CardContentContainer` | Keeps everything about “Urgent enquiries” together as one subject | — | — | — |
| `hdg_front` | `Heading` | Names the “Urgent enquiries” panel, as `Card` has no title of its own | title-medium | — | — |
| `dd_assignee` | `DropdownMenu` (outlined) | “Tell this person”: one of the team, picked in one field without taking screen space | — | — | `approval.assignee.tooltip` |
| `txt_high` | `TextBox` (outlined) | One line for “High value from”, with the label and `error` state built in | — | — | `approval.high_value.tooltip` |
| `card_follow` | `Card` with `CardContentContainer` | Keeps everything about “Follow-ups” together as one subject | — | — | — |
| `hdg_follow` | `Heading` | Names the “Follow-ups” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_delay` | `TextBox` (outlined) | One line for “Wait, hours”, with the label and `error` state built in | — | — | `approval.delay.tooltip` |
| `txt_attempts` | `TextBox` (outlined) | One line for “Most follow-ups”, with the label and `error` state built in | — | — | `approval.attempts.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| mode, urgent and follow-up settings | `config` | `key`, `value` (`approval_mode`, `front_desk_assignee`, `front_desk_high_value`, `followup_delay_hours`, `followup_max_attempts`) |
| pledge | `business_profile` | `one_to_one_pledge_at`, `one_to_one_pledge_by` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_front_desk_settings`, `list_team_members` | Current values |
| Save urgent settings | `btn_save_click` | `save_front_desk_settings` | Mode and urgent settings saved and audited |
| Save follow-ups | `btn_save_click` | `save_follow_up_settings` | Saved and audited |

### 5. Empty State

No empty state: the form asks for input and lists no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | none |
| Staff | none |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `approval.mode.title` | Sending replies |
| `approval.mode.tooltip` | Choose how replies are sent. |
| `approval.mode.draft` | Draft only: you write or change every reply |
| `approval.mode.approve` | Approve before sending |
| `approval.mode.auto` | Send fixed, safe messages on their own |
| `approval.pledge.body` | The front desk is used only for one-to-one replies, never for bulk or unwanted messages. |
| `approval.front.title` | Urgent enquiries |
| `approval.assignee.tooltip` | Who hears about urgent enquiries. |
| `approval.assignee.label` | Tell this person |
| `approval.high_value.tooltip` | Enquiries worth this much are urgent. |
| `approval.high_value.label` | High value from |
| `approval.follow.title` | Follow-ups |
| `approval.delay.tooltip` | How long before a follow-up. |
| `approval.delay.label` | Wait, hours |
| `approval.attempts.tooltip` | Stop after this many. |
| `approval.attempts.label` | Most follow-ups |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `approval.saved.message` | Saved. |
| `common.invalid.error` | Check this field. |
| `help.process.approval` | Choose how replies are sent |
| `help.process.follow_up` | Set follow-ups |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.approval` | `settings_approval` |
| `help.process.follow_up` | `settings_follow_up` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-02 | The wizard's approval and follow-up steps |
| UF-15 | The timetable |
