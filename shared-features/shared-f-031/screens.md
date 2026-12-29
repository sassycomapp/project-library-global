---
title: "shared-f-031-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-e6d62dec"
type: feature
aliases: ["mb-e6d62dec"]
---
# shared-f-031 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## ServicesForm

Where the product takes payments, payment option, deposit and refund fields are added; group services, rooms and images only where the product has them.

### 1. Form

| Item | Value |
|---|---|
| Module path | `services.ServicesForm` |
| Purpose | The services that can be booked, and each one's settings |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/services` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_add` | `Button` (filled) | Filled: “Add service” is the main action | — | — | `services.add.button.tooltip` |
| `dg_services` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `lnk_name` | `Link` | Opens the service from its name | — | — | `services.open.tooltip` |
| `dlg_service` | `Dialog`, `full_screen` on a narrow window | A long editor that keeps the list in place | — | — | — |
| `txt_name` | `TextBox` (outlined) | One line for “Name”, with the label and `error` state built in | — | — | `service.name.tooltip` |
| `txt_description` | `TextArea` (outlined) | “Description” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `service.description.tooltip` |
| `assist_description` | `components.AssistButton` | Writes the description with AI | — | — | — |
| `txt_category` | `TextBox` (outlined) | One line for “Category”, with the label and `error` state built in | — | — | `service.category.tooltip` |
| `txt_duration` | `TextBox` (outlined) | One line for “Length in minutes”, with the label and `error` state built in | — | — | `service.duration.tooltip` |
| `txt_price` | `TextBox` (outlined) | One line for “Price”, with the label and `error` state built in | — | — | `service.price.tooltip` |
| `cb_meeting` | `Checkbox`, one for each meeting type | Several may be chosen | — | — | `service.meeting.tooltip` |
| `cb_practitioners` | `Checkbox`, one for each team member who takes bookings | Several may be chosen | — | — | `service.people.tooltip` |
| `txt_buffer` | `TextBox` (outlined) | One line for “Gap after, minutes”, with the label and `error` state built in | — | — | `service.buffer.tooltip` |
| `txt_travel` | `TextBox` (outlined) | One line for “Travel time, minutes”, with the label and `error` state built in | — | — | `service.travel.tooltip` |
| `txt_notice` | `TextBox` (outlined) | One line for “Shortest notice, hours”, with the label and `error` state built in | — | — | `service.notice.tooltip` |
| `txt_window` | `TextBox` (outlined) | One line for “Book ahead, days”, with the label and `error` state built in | — | — | `service.window.tooltip` |
| `txt_cancel` | `TextBox` (outlined) | One line for “Free cancellation, hours before”, with the label and `error` state built in | — | — | `service.free_cancel.tooltip` |
| `dd_intake` | `DropdownMenu` (outlined) | “Questions form”: one saved form, picked in one field without taking screen space | — | — | `service.intake.tooltip` |
| `sw_active` | `Switch` beside a `Text` | An on or off setting; the `Text` names it, as `Switch` has no text of its own | — | — | `service.active.tooltip` |
| `card_intake` | `Card` with `CardContentContainer` | Keeps everything about “Questions form” together as one subject | — | — | — |
| `hdg_intake` | `Heading` | Names the “Questions form” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_form_name` | `TextBox` (outlined) | One line for “Form name”, with the label and `error` state built in | — | — | `intake.name.tooltip` |
| `rp_fields` | `RepeatingPanel` (standard) of `TextBox` and `DropdownMenu` rows | “Question”: one row per question, picked in one field without taking screen space | — | — | `intake.field.tooltip` |
| `btn_add_field` | `Button` (text) | Text button: “Add question” is a side action, kept quiet | — | — | `intake.add.button.tooltip` |
| `btn_save_intake` | `Button` (outlined) | Outlined: “Save questions” ranks below the main action | — | — | `intake.save.button.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| grid and editor | `services` | `name`, `description`, `category`, `duration_minutes`, `price`, `meeting_types`, `practitioners`, `buffer_minutes`, `travel_buffer_minutes`, `min_notice_hours`, `max_days_ahead`, `free_cancel_hours`, `intake_schema_id`, `is_active` |
| questions form | `booking_metadata_schemas` | `schema_name`, `booking_type`, `field_definitions`, `is_active` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_services` | The services, their forms and who can deliver them |
| Add or open | `btn_add_click`, `lnk_name_click` | none | The editor opens |
| Save | `btn_save_click` | `save_service` | Saved, or the refused fields |
| Save questions | `btn_save_intake_click` | `save_intake_form` | Saved and selectable |
| Add a question | `btn_add_field_click` | none | An empty question row is added |
| Cancel | `btn_cancel_click` | none | The editor closes and nothing is saved |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:design_services` |
| Heading | `services.empty.heading` |
| Body text | `services.empty.body` |
| Primary action | `btn_add` |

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
| `services.title` | Services |
| `services.add.button.tooltip` | Make a new bookable service. |
| `services.add.button` | Add service |
| `services.grid.name.column` | Service |
| `services.grid.duration.column` | Length |
| `services.grid.price.column` | Price |
| `services.grid.active.column` | Offered |
| `services.open.tooltip` | Change this service. |
| `services.editor.title` | Service |
| `service.name.tooltip` | What customers see. |
| `service.name.label` | Name |
| `service.description.tooltip` | What the service is. |
| `service.description.label` | Description |
| `service.category.tooltip` | Groups services on your booking page. |
| `service.category.label` | Category |
| `service.duration.tooltip` | How long one booking lasts. |
| `service.duration.label` | Length in minutes |
| `service.price.tooltip` | Shown to customers as text; nothing is charged. |
| `service.price.label` | Price |
| `service.meeting.tooltip` | How this service happens. |
| `meeting.at_business` | At our place |
| `meeting.at_customer` | At your address |
| `meeting.video` | Video call |
| `meeting.phone` | Phone call |
| `service.people.tooltip` | Who can take this booking. |
| `service.people` | Who takes bookings |
| `service.buffer.tooltip` | Free time kept after a booking. |
| `service.buffer.label` | Gap after, minutes |
| `service.travel.tooltip` | Kept free before and after visits. |
| `service.travel.label` | Travel time, minutes |
| `service.notice.tooltip` | How soon a booking can be made. |
| `service.notice.label` | Shortest notice, hours |
| `service.window.tooltip` | How far ahead people can book. |
| `service.window.label` | Book ahead, days |
| `service.free_cancel.tooltip` | Until when customers can cancel themselves. |
| `service.free_cancel.label` | Free cancellation, hours before |
| `service.intake.tooltip` | Questions asked when booking. |
| `service.intake.label` | Questions form |
| `service.active.tooltip` | Turn off to stop new bookings. |
| `service.active.label` | Offered to customers |
| `service.intake.title` | Questions form |
| `intake.name.tooltip` | A name for this set of questions. |
| `intake.name.label` | Form name |
| `intake.field.tooltip` | A question and its kind of answer. |
| `intake.question` | Question |
| `intake.kind` | Answer type |
| `intake.kind.text` | Short text |
| `intake.kind.long` | Long text |
| `intake.kind.choice` | Choice |
| `intake.add.button.tooltip` | Add another question. |
| `intake.add.button` | Add question |
| `intake.save.button.tooltip` | Save this set of questions. |
| `intake.save.button` | Save questions |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `services.empty.heading` | No services yet |
| `services.empty.body` | Add what customers can book. |
| `services.saved.message` | Service saved. |
| `service.video.error` | A video call needs a connected calendar or a meeting link for each person. |
| `common.invalid.error` | Check this field. |
| `help.process.service_add` | Set up a service |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.service_add` | `services_add` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Setting services |
| UF-02 | The wizard's services step |

## AvailabilityForm

Admin and Staff see and change only their own hours.

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.AvailabilityForm` |
| Purpose | A team member's weekly hours and dates that differ |
| Screen type and width | Editor, 900px |
| Layout | `layouts.AdminLayout` |
| Route | `/availability` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `dd_person` | `DropdownMenu` (outlined) | “Team member”: one of the team; Owner and Manager only, picked in one field without taking screen space | — | — | `availability.person.tooltip` |
| `rp_week` | `RepeatingPanel` (standard) of weekday rows | Seven repeated rows | — | — | — |
| `sw_day` | `Switch` | Open or closed that day | — | — | `availability.day.tooltip` |
| `tp_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.start.tooltip` |
| `tp_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.end.tooltip` |
| `btn_save_hours` | `Button` (filled) | Filled: “Save hours” is the main action | — | — | `availability.save.button.tooltip` |
| `card_exceptions` | `Card` with `CardContentContainer` | Keeps everything about “Days that differ” together as one subject | — | — | — |
| `hdg_exceptions` | `Heading` | Names the “Days that differ” panel, as `Card` has no title of its own | title-medium | — | — |
| `dp_date` | `DatePicker` | “Date” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.date.tooltip` |
| `sw_available` | `Switch` beside a `Text` | An on or off setting; the `Text` names it, as `Switch` has no text of its own | — | — | `availability.exception.available.tooltip` |
| `tp_ex_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.start.tooltip` |
| `tp_ex_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `availability.exception.end.tooltip` |
| `txt_reason` | `TextBox` (outlined) | One line for “Reason”, with the label and `error` state built in | — | — | `availability.exception.reason.tooltip` |
| `btn_add_exception` | `Button` (outlined) | Outlined: “Add date” ranks below the main action | — | — | `availability.exception.add.button.tooltip` |
| `rp_exceptions` | `RepeatingPanel` (standard) of `ListItem` | One row for each date | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| weekly rows | `availability_rules` | `practitioner_id`, `day_of_week`, `start_time`, `end_time`, `is_active` |
| dates | `availability_exceptions` | `practitioner_id`, `exception_date`, `start_time`, `end_time`, `is_available`, `reason` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_availability` | Hours and dates |
| Save hours | `btn_save_hours_click` | `save_availability` | Saved |
| Add a date | `btn_add_exception_click` | `save_exception` | Listed and left out of slots |
| Choose a person | `dd_person_change` | `get_availability` | That person's hours |
| List the team | `form_show` | `list_team_members` | The choices |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:schedule` |
| Heading | `availability.empty.heading` |
| Body text | `availability.empty.body` |
| Primary action | `btn_save_hours` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | own |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `availability.title` | Availability |
| `availability.person.tooltip` | Whose hours to change. |
| `availability.person.label` | Team member |
| `weekday.mon` | Monday |
| `weekday.tue` | Tuesday |
| `weekday.wed` | Wednesday |
| `weekday.thu` | Thursday |
| `weekday.fri` | Friday |
| `weekday.sat` | Saturday |
| `weekday.sun` | Sunday |
| `availability.day.tooltip` | Turn this day on or off. |
| `availability.start.tooltip` | When the day starts. |
| `availability.start.label` | From |
| `availability.end.tooltip` | When the day ends. |
| `availability.end.label` | To |
| `availability.save.button.tooltip` | Save the weekly hours. |
| `availability.save.button` | Save hours |
| `availability.exceptions.title` | Days that differ |
| `availability.exception.date.tooltip` | The day that differs. |
| `availability.exception.date.label` | Date |
| `availability.exception.available.tooltip` | Off blocks the time. |
| `availability.exception.available.label` | Open on this day |
| `availability.exception.start.tooltip` | Leave empty for the whole day. |
| `availability.exception.start.label` | From |
| `availability.exception.end.tooltip` | Leave empty for the whole day. |
| `availability.exception.end.label` | To |
| `availability.exception.reason.tooltip` | A note for your team. |
| `availability.exception.reason.label` | Reason |
| `availability.exception.add.button.tooltip` | Save this date. |
| `availability.exception.add.button` | Add date |
| `availability.empty.heading` | No hours set |
| `availability.empty.body` | Switch on your working days so people can book. |
| `help.process.availability` | Set your working hours |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.availability` | `availability_set` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Setting hours |
| UF-02 | The wizard's team and calendars step |

## BookingTab

These rows have no practitioner: they limit every practitioner's slots.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.BookingTab` |
| Purpose | The business's opening hours and closures |
| Screen type and width | Settings, 1000px (a tab of `settings.SettingsForm`) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `hours` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `rp_week` | `RepeatingPanel` (standard) of weekday rows | Seven repeated rows | — | — | — |
| `sw_day` | `Switch` | Open or closed that day | — | — | `hours.day.tooltip` |
| `tp_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.start.tooltip` |
| `tp_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.end.tooltip` |
| `btn_save_hours` | `Button` (filled) | Filled: “Save hours” is the main action | — | — | `hours.save.button.tooltip` |
| `card_exceptions` | `Card` with `CardContentContainer` | Keeps everything about “Days that differ” together as one subject | — | — | — |
| `hdg_exceptions` | `Heading` | Names the “Days that differ” panel, as `Card` has no title of its own | title-medium | — | — |
| `dp_date` | `DatePicker` | “Date” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.date.tooltip` |
| `sw_available` | `Switch` beside a `Text` | An on or off setting; the `Text` names it, as `Switch` has no text of its own | — | — | `hours.exception.available.tooltip` |
| `tp_ex_start` | `TimePicker` | “From” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.start.tooltip` |
| `tp_ex_end` | `TimePicker` | “To” is one time of day, typed or set on a dial. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `hours.exception.end.tooltip` |
| `txt_reason` | `TextBox` (outlined) | One line for “Reason”, with the label and `error` state built in | — | — | `hours.exception.reason.tooltip` |
| `btn_add_exception` | `Button` (outlined) | Outlined: “Add date” ranks below the main action | — | — | `hours.exception.add.button.tooltip` |
| `rp_exceptions` | `RepeatingPanel` (standard) of `ListItem` | One row for each date | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| weekly rows | `availability_rules` | `practitioner_id`, `day_of_week`, `start_time`, `end_time`, `is_active` |
| dates | `availability_exceptions` | `practitioner_id`, `exception_date`, `start_time`, `end_time`, `is_available`, `reason` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_availability` | Hours and dates |
| Save hours | `btn_save_hours_click` | `save_availability` | Saved |
| Add a date | `btn_add_exception_click` | `save_exception` | Listed and left out of slots |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:store` |
| Heading | `hours.empty.heading` |
| Body text | `hours.empty.body` |
| Primary action | `btn_save_hours` |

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
| `weekday.mon` | Monday |
| `weekday.tue` | Tuesday |
| `weekday.wed` | Wednesday |
| `weekday.thu` | Thursday |
| `weekday.fri` | Friday |
| `weekday.sat` | Saturday |
| `weekday.sun` | Sunday |
| `hours.day.tooltip` | Turn this day on or off. |
| `hours.start.tooltip` | When the day starts. |
| `hours.start.label` | From |
| `hours.end.tooltip` | When the day ends. |
| `hours.end.label` | To |
| `hours.save.button.tooltip` | Save the weekly hours. |
| `hours.save.button` | Save hours |
| `hours.exceptions.title` | Days that differ |
| `hours.exception.date.tooltip` | The day that differs. |
| `hours.exception.date.label` | Date |
| `hours.exception.available.tooltip` | Off blocks the time. |
| `hours.exception.available.label` | Open on this day |
| `hours.exception.start.tooltip` | Leave empty for the whole day. |
| `hours.exception.start.label` | From |
| `hours.exception.end.tooltip` | Leave empty for the whole day. |
| `hours.exception.end.label` | To |
| `hours.exception.reason.tooltip` | A note for your team. |
| `hours.exception.reason.label` | Reason |
| `hours.exception.add.button.tooltip` | Save this date. |
| `hours.exception.add.button` | Add date |
| `hours.empty.heading` | No hours set |
| `hours.empty.body` | Switch on the days you are open. |
| `help.process.opening_hours` | Set opening hours |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.opening_hours` | `settings_hours` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The Hours tab |

## CalendarForm

Staff see only their own bookings and no team member choice. The status icon takes `theme:status-pending` for a pending booking and `theme:status-success` for a confirmed or completed one; the status word and icon are always shown.

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.CalendarForm` |
| Purpose | See the bookings by month, week or day |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/calendar` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `btn_new` | `Button` (filled) | Filled: “New booking” is the main action (Owner, Manager and Admin) | — | — | `calendar.new.button.tooltip` |
| `bgrp_view` | `ButtonGroup` (single choice) | One of three views. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `calendar.view.tooltip` |
| `ibtn_prev` | `IconButton` | Moves back | — | — | `common.previous.tooltip` |
| `btn_today` | `Button` (text) | Jumps to today | — | — | `calendar.today.tooltip` |
| `ibtn_next` | `IconButton` | Moves on | — | — | `common.next.tooltip` |
| `dd_person` | `DropdownMenu` (outlined) | “Team member”: one of the team, picked in one field without taking screen space | — | — | `calendar.person.tooltip` |
| `cb_cancelled` | `Checkbox` | Shows cancelled bookings | — | — | `calendar.cancelled.tooltip` |
| `grid_days` | `GridPanel` (standard) with a `RepeatingPanel` per day | The theme has no calendar or grid container | — | — | — |
| `chip_item` | `Chip` (assist) with icon | One booking or blocked time, small enough for a day cell | — | — | `calendar.item.tooltip` |
| `text_item_status` | `Text` with icon | The status icon beside the item; `icon_color` carries the status colour, which `Chip` has no property for | body-small | — | — |
| `tmr_refresh` | `Timer` (standard) | Refreshes every 60 seconds; the theme has none | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| items | `bookings` | `start_datetime`, `end_datetime`, `status`, `service_id`, `contact_id`, `practitioner_id` |
| blocked times | `availability_exceptions` | `exception_date`, `start_time`, `end_time` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| List the team | `form_show` | `list_team_members` | The person filter |
| Page load, view, move, filter, timer | `form_show`, `bgrp_view_change`, `ibtn_prev_click`, `ibtn_next_click`, `btn_today_click`, `dd_person_change`, `cb_cancelled_change`, `tmr_refresh_tick` | `get_calendar_items` | The period's items |
| Open a booking | `chip_item_click` | none | `bookings.BookingForm` opens |
| New booking | `btn_new_click` | none | `bookings.BookingForm` opens empty, or with the chosen slot |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:event` |
| Heading | `calendar.empty.heading` |
| Body text | `calendar.empty.body` |
| Primary action | `btn_new` |

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `calendar.title` | Calendar |
| `calendar.new.button.tooltip` | Make a booking. |
| `calendar.new.button` | New booking |
| `calendar.view.tooltip` | Choose month, week or day. |
| `calendar.view.month` | Month |
| `calendar.view.week` | Week |
| `calendar.view.day` | Day |
| `common.previous.tooltip` | Earlier page. |
| `common.previous.button` | Previous |
| `calendar.today.tooltip` | Go to today. |
| `calendar.today.button` | Today |
| `common.next.tooltip` | Next page. |
| `common.next.button` | Next |
| `calendar.person.tooltip` | Show one person's bookings. |
| `calendar.person.label` | Team member |
| `calendar.cancelled.tooltip` | Show cancelled bookings too. |
| `calendar.cancelled` | Show cancelled |
| `weekday.mon` | Monday |
| `weekday.tue` | Tuesday |
| `weekday.wed` | Wednesday |
| `weekday.thu` | Thursday |
| `weekday.fri` | Friday |
| `weekday.sat` | Saturday |
| `weekday.sun` | Sunday |
| `calendar.item.tooltip` | Open this booking. |
| `booking.status.pending` | Pending |
| `booking.status.confirmed` | Confirmed |
| `booking.status.completed` | Completed |
| `booking.status.no_show` | Did not attend |
| `booking.status.cancelled` | Cancelled |
| `calendar.empty.heading` | Nothing booked |
| `calendar.empty.body` | Bookings for these days appear here. |
| `help.process.calendar` | Read and use the calendar |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.calendar` | `calendar_overview` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | The calendar |

## BookingForm

Only the actions the status allows are shown. The status icon takes `theme:status-pending` for a pending booking and `theme:status-success` for a confirmed or completed one; the status word and icon are always shown.

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.BookingForm` |
| Purpose | Make a booking for a customer, or act on one |
| Screen type and width | Editor, 900px; a new booking runs in the layout's sidesheet |
| Layout | `layouts.AdminLayout` |
| Route | `/bookings/{booking_id}`; `/bookings/new` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `side_new` | The layout's sidesheet with `SidesheetContent` | A guided multi-step task (UI Standards section 8) | — | — | — |
| `dd_service` | `DropdownMenu` (outlined) | “Service”: one of the services, picked in one field without taking screen space | — | — | `booking.service.tooltip` |
| `dd_person` | `DropdownMenu` (outlined) | “Team member”: one of the team, or any available, picked in one field without taking screen space | — | — | `booking.person.tooltip` |
| `dp_day` | `DatePicker` | “Day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `booking.day.tooltip` |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | The free slots as quick choices | — | — | — |
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `booking.slot.tooltip` |
| `dd_meeting` | `DropdownMenu` (outlined) | “Meeting type”: the service's types, picked in one field without taking screen space | — | — | `booking.meeting.tooltip` |
| `txt_address` | `TextArea` (outlined) | “Customer's address” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `booking.address.tooltip` |
| `txt_first` | `TextBox` (outlined) | One line for “First name”, with the label and `error` state built in | — | — | `booking.first_name.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `booking.email.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `booking.phone.tooltip` |
| `rp_intake` | `RepeatingPanel` (standard) of `TextBox` | The service's questions | — | — | — |
| `txt_notes` | `TextArea` (outlined) | “Notes” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `booking.notes.tooltip` |
| `btn_create` | `Button` (filled) | Filled: “Book” is the main action of a new booking | — | — | `booking.create.button.tooltip` |
| `li_facts` | `ListItem` rows | Shows the facts of an existing booking | — | — | — |
| `text_status` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
| `btn_confirm` | `Button` (filled) | Filled: “Confirm” is the main action of a pending booking | — | — | `booking.confirm.button.tooltip` |
| `btn_complete` | `Button` (filled) | Filled: “Mark completed” is the main action of a confirmed booking | — | — | `booking.complete.button.tooltip` |
| `btn_no_show` | `Button` (outlined) | Outlined: “Did not attend” ranks below the main action | — | — | `booking.no_show.button.tooltip` |
| `btn_move` | `Button` (outlined) | Outlined: “Change time” ranks below the main action | — | — | `booking.move.button.tooltip` |
| `btn_repeat` | `Button` (outlined) | Outlined: “Repeat” ranks below the main action | — | — | `booking.repeat.button.tooltip` |
| `btn_cancel_booking` | `Button` (text) | Text button: “Cancel booking” is a side action, kept quiet (destructive) | — | — | `booking.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms a cancellation and asks who wanted it | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| facts | `bookings` | `booking_number`, `status`, `start_datetime`, `service_id`, `practitioner_id`, `contact_id`, `meeting_type`, `customer_address`, `call_link`, `special_requests`, `source` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking`, `list_services`, `list_team_members` | The booking, or the choices for a new one |
| Choose service, person, day | `dd_service_change`, `dd_person_change`, `dp_day_change` | `get_free_times` | Free slots |
| Book | `btn_create_click` | `create_booking` | Booked and confirmed by email, or the nearest free times |
| Confirm | `btn_confirm_click` | `confirm_booking` | Confirmed |
| Completed | `btn_complete_click` | `complete_booking` | Completed |
| No show | `btn_no_show_click` | `mark_no_show` | Recorded |
| Change time | `btn_move_click` | `get_free_times`, `reschedule_booking` | Moved; new invite sent |
| Cancel | `btn_cancel_booking_click` | `cancel_booking` | Cancelled after confirmation |
| Repeat | `btn_repeat_click` | none | `bookings.RecurringForm` opens |
| Choose a time | `chip_slot_click` | none | The time is chosen for the booking |

### 5. Empty State

No empty state: the form asks for input and lists no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `booking.title` | Booking |
| `booking.new.title` | New booking |
| `booking.service.tooltip` | What is being booked. |
| `booking.service.label` | Service |
| `booking.person.tooltip` | Who will take it. |
| `booking.person.label` | Team member |
| `booking.day.tooltip` | The day of the booking. |
| `booking.day.label` | Day |
| `booking.slot.tooltip` | Choose a start time. |
| `booking.slot` | Time |
| `booking.meeting.tooltip` | How the meeting happens. |
| `booking.meeting.label` | Meeting type |
| `booking.address.tooltip` | Needed for a visit. |
| `booking.address.label` | Customer's address |
| `booking.first_name.tooltip` | The customer's first name. |
| `booking.first_name.label` | First name |
| `booking.email.tooltip` | Where the confirmation goes. |
| `booking.email.label` | Email |
| `booking.phone.tooltip` | With country code. |
| `booking.phone.label` | Phone |
| `booking.notes.tooltip` | Anything to know beforehand. |
| `booking.notes.label` | Notes |
| `booking.create.button.tooltip` | Make the booking and send the confirmation. |
| `booking.create.button` | Book |
| `booking.status.pending` | Pending |
| `booking.status.confirmed` | Confirmed |
| `booking.status.completed` | Completed |
| `booking.status.no_show` | Did not attend |
| `booking.status.cancelled` | Cancelled |
| `booking.confirm.button.tooltip` | Confirm this booking. |
| `booking.confirm.button` | Confirm |
| `booking.complete.button.tooltip` | The meeting took place. |
| `booking.complete.button` | Mark completed |
| `booking.no_show.button.tooltip` | The customer did not come. |
| `booking.no_show.button` | Did not attend |
| `booking.move.button.tooltip` | Choose another time. |
| `booking.move.button` | Change time |
| `booking.repeat.button.tooltip` | Make this booking repeat. |
| `booking.repeat.button` | Repeat |
| `booking.cancel.button.tooltip` | Cancel and tell the customer. |
| `booking.cancel.button` | Cancel booking |
| `booking.cancel.by_business` | We are cancelling |
| `booking.cancel.by_customer` | The customer asked |
| `booking.slot_taken` | That time was just taken. Choose another. |
| `booking.person.any` | Any available |
| `booking.saved.message` | Booking saved. |
| `booking.cancel.body` | Cancel this booking and email the customer? |
| `help.process.booking_new` | Book for a customer |
| `help.process.booking_manage` | Change or finish a booking |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.booking_new` | `booking_new` |
| `help.process.booking_manage` | `booking_manage` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Book, complete and mark no-show |

## PublicBookingForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.PublicBookingForm` |
| Purpose | A visitor books a service at a free time |
| Screen type and width | Public page, 900px |
| Layout | `layouts.CustomerLayout` |
| Route | `/book`, `/book/{team member}`; a signed link may carry lead and channel |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `rp_services` | `RepeatingPanel` (standard) of `InteractiveCard` | The whole card chooses the service | — | — | — |
| `icard_service` | `InteractiveCard` | One service; the whole card is the choice | — | — | `book.service.tooltip` |
| `side_steps` | The layout's sidesheet with `SidesheetContent` | The guided steps (UI Standards section 8) | — | — | — |
| `dd_person` | `DropdownMenu` (outlined) | “With”: a practitioner, or any available, picked in one field without taking screen space | — | — | `book.person.tooltip` |
| `dp_day` | `DatePicker` | “Day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `book.day.tooltip` |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | The free slots | — | — | — |
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `book.slot.tooltip` |
| `text_zone` | `Text` | Names the time zone of the shown times | body-small | — | — |
| `sw_zone` | `Switch` beside a `Text` | Shows the business's time zone; the `Text` names it, as `Switch` has no text of its own | — | — | `book.zone.tooltip` |
| `dd_meeting` | `DropdownMenu` (outlined) | “How to meet”: the service's types, picked in one field without taking screen space | — | — | `book.meeting.tooltip` |
| `txt_address` | `TextArea` (outlined) | “Your address” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `book.address.tooltip` |
| `txt_name` | `TextBox` (outlined) | One line for “Your name”, with the label and `error` state built in | — | — | `book.name.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `book.email.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `book.phone.tooltip` |
| `rp_intake` | `RepeatingPanel` (standard) of `TextBox` | The service's questions | — | — | — |
| `txt_notes` | `TextArea` (outlined) | “Notes” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `book.notes.tooltip` |
| `cb_accept` | `Checkbox` | Never ticked in advance (f-026 rule 9) | — | — | `book.accept.tooltip` |
| `lnk_policies` | `Link` | Opens the published policies | — | — | `book.policy.tooltip` |
| `btn_book` | `Button` (filled) | Filled: “Confirm booking” is the main action | — | — | `book.confirm.button.tooltip` |
| `hdg_done` | `Heading` | Confirms the booking on screen | headline-small | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| service cards | `services` | `name`, `description`, `duration_minutes`, `price`, `meeting_types` |
| questions | `booking_metadata_schemas` | `field_definitions` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking_page`, `acceptance_box` | Services; the acceptance text where policies are published |
| Choose person, day, zone | `dd_person_change`, `dp_day_change`, `sw_zone_change` | `get_free_times` | Free slots |
| Confirm | `btn_book_click` | `create_booking` | Booked, shown on screen and emailed; or the nearest free times |
| Choose a time | `chip_slot_click` | none | The time is chosen for the booking |
| Choose a service | `icard_service_click` | none | The guided steps open for that service |
| Read the policies | `lnk_policies_click` | none | `public_pages.PolicyForm` opens |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:event_busy` |
| Heading | `book.empty.heading` |
| Body text | `book.empty.body` |
| Primary action | `btn_book` |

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
| `book.title` | Book a time |
| `book.service.tooltip` | Choose this service. |
| `book.person.tooltip` | Who you would like to see. |
| `book.person.label` | With |
| `book.day.tooltip` | Choose a day. |
| `book.day.label` | Day |
| `book.slot.tooltip` | Choose a start time. |
| `book.zone.tooltip` | Show times in the business time zone. |
| `book.zone.label` | Business time zone |
| `book.meeting.tooltip` | Choose how to meet. |
| `book.meeting.label` | How to meet |
| `book.address.tooltip` | Needed for a visit. |
| `book.address.label` | Your address |
| `book.name.tooltip` | Your full name. |
| `book.name.label` | Your name |
| `book.email.tooltip` | Your confirmation goes here. |
| `book.email.label` | Email |
| `book.phone.tooltip` | With country code. |
| `book.phone.label` | Phone |
| `book.notes.tooltip` | Anything we should know. |
| `book.notes.label` | Notes |
| `book.accept.tooltip` | Needed before you can book. |
| `book.policy.tooltip` | Read the document. |
| `book.privacy.link` | See our Privacy Policy |
| `book.confirm.button.tooltip` | Book this time. |
| `book.confirm.button` | Confirm booking |
| `book.empty.heading` | Nothing to book just now |
| `book.empty.body` | Please contact us to arrange a time. |
| `book.done.message` | You are booked. We have emailed the details. |
| `booking.slot_taken` | That time was just taken. Choose another. |
| `book.accept.error` | Tick the box to book. |
| `book.person.any` | Any available |
| `meeting.at_business` | At our place |
| `meeting.at_customer` | At your address |
| `meeting.video` | Video call |
| `meeting.phone` | Phone call |
| `help.process.book` | Book a time |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.book` | `public_booking` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-13 | The whole of booking |

## ManageBookingForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.ManageBookingForm` |
| Purpose | A customer changes or cancels their booking from the emailed link |
| Screen type and width | Public page, 900px |
| Layout | `layouts.CustomerLayout` |
| Route | `/booking/{token}` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `li_facts` | `ListItem` rows | Service, date, time and status | — | — | — |
| `btn_reschedule` | `Button` (filled) | Filled: “Change time” is the main action | — | — | `manage.move.button.tooltip` |
| `dp_day` | `DatePicker` | “New day” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `manage.day.tooltip` |
| `rp_slots` | `RepeatingPanel` (standard) of `Chip` (filter) | The free slots | — | — | — |
| `chip_slot` | `Chip` (filter) | One free time; a click chooses it | — | — | `manage.slot.tooltip` |
| `btn_cancel_booking` | `Button` (outlined) | Outlined: “Cancel booking” ranks below the main action | — | — | `manage.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms the cancellation | — | — | — |
| `text_contact` | `Text` | How to reach the business after the free-cancellation time | body-medium | — | — |
| `btn_book_again` | `Button` (outlined) | The empty state's action | — | — | `manage.book.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| facts | `bookings` | `start_datetime`, `status`, `service_id` |
| contact details | `business_profile` | `contact_email`, `phone` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking_by_token` | The booking |
| Choose a day | `dp_day_change` | `get_free_times` | Free slots |
| Move | `btn_reschedule_click` | `reschedule_by_token` | Moved; new invite sent |
| Cancel | `btn_cancel_booking_click` | `cancel_by_token` | Cancelled after confirmation |
| Choose a time | `chip_slot_click` | none | The time is chosen; “Change time” moves the booking to it |
| Book again | `btn_book_again_click` | none | `bookings.PublicBookingForm` opens |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:event_busy` |
| Heading | `manage.empty.heading` |
| Body text | `manage.empty.body` |
| Primary action | `btn_book_again` |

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
| `manage.title` | Your booking |
| `manage.move.button.tooltip` | Choose another time. |
| `manage.move.button` | Change time |
| `manage.day.tooltip` | Choose a day. |
| `manage.day.label` | New day |
| `manage.slot.tooltip` | Move to this time. |
| `manage.cancel.button.tooltip` | Cancel your booking. |
| `manage.cancel.button` | Cancel booking |
| `manage.book.button.tooltip` | Go to the booking page. |
| `manage.book.button` | Book a time |
| `manage.empty.heading` | This link no longer works |
| `manage.empty.body` | The booking may have passed. You can book again or contact us. |
| `manage.window.message` | It is too late to change this online. Please contact us. |
| `manage.cancel.body` | Cancel your booking? |
| `manage.rate.error` | Too many tries. Wait an hour. |
| `help.process.manage_booking` | Change or cancel your booking |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.manage_booking` | `public_manage_booking` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-14 | The whole of changing a booking |

## RecurringForm

Staff repeat, and stop, only their own bookings.

### 1. Form

| Item | Value |
|---|---|
| Module path | `bookings.RecurringForm` |
| Purpose | Repeat a confirmed booking, or stop a series |
| Screen type and width | Modal form, 480px |
| Layout | A dialog over `bookings.BookingForm` |
| Route | None: a dialog |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `dlg_repeat` | `Dialog` | A short form over the booking | — | — | — |
| `dd_pattern` | `DropdownMenu` (outlined) | “How often”: one of three fixed values, picked in one field without taking screen space | — | — | `repeat.pattern.tooltip` |
| `dp_end` | `DatePicker` | “Until” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `repeat.end.tooltip` |
| `btn_create` | `Button` (filled) | Filled: “Make series” is the main action | — | — | `repeat.create.button.tooltip` |
| `rp_clashes` | `RepeatingPanel` (standard) of `ListItem` | Lists times that could not be booked | — | — | — |
| `btn_stop` | `Button` (text) | Text button: “Stop series” is a side action, kept quiet (destructive, shown for an existing series) | — | — | `repeat.stop.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| pattern and end | `recurring_series` | `pattern`, `start_date`, `end_date`, `status` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_booking` | The booking and any series |
| Make series | `btn_create_click` | `create_recurring_series` | Bookings made; clashes listed |
| Stop series | `btn_stop_click` | `cancel_recurring_series` | Future bookings cancelled after confirmation |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

### 5. Empty State

No empty state: the form asks for input and lists no data.

### 6. Access

| Role | Scope |
|---|---|
| Owner | all |
| Manager | all |
| Admin | all |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `repeat.title` | Repeat booking |
| `repeat.pattern.tooltip` | How often it repeats. |
| `repeat.pattern.label` | How often |
| `repeat.end.tooltip` | At most 12 months ahead. |
| `repeat.end.label` | Until |
| `repeat.create.button.tooltip` | Book the repeats. |
| `repeat.create.button` | Make series |
| `repeat.clashes.title` | These times are taken and need moving |
| `repeat.stop.button.tooltip` | Cancel the future bookings of this series. |
| `repeat.stop.button` | Stop series |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `repeat.weekly` | Weekly |
| `repeat.fortnightly` | Every two weeks |
| `repeat.monthly` | Monthly |
| `repeat.end.error` | Choose a date within 12 months. |
| `repeat.stop.body` | Cancel every future booking in this series? |
| `help.process.repeat` | Repeat a booking |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.repeat` | `booking_repeat` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-21 | Repeating bookings |
