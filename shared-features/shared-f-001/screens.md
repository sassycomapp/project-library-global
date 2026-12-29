---
title: "shared-f-001-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-2090755f"
type: feature
aliases: ["mb-2090755f"]
---
# shared-f-001 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## LoginForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `auth.LoginForm` |
| Purpose | Sign in with email and password, then the second factor; ask for a new password |
| Screen type and width | Sign-in, 400px, centred card |
| Layout | `layouts.BlankLayout` |
| Route | `/sign-in` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_signin` | `Card` with `CardContentContainer` | One centred card (UI Standards section 7) | — | — | — |
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `auth.signin.email.tooltip` |
| `txt_password` | `TextBox` (outlined) | `hide_text` hides the password (UI Standards section 8) | — | — | `auth.signin.password.tooltip` |
| `btn_signin` | `Button` (filled) | Filled: “Sign in” is the main action | — | — | `auth.signin.submit.button.tooltip` |
| `btn_forgot` | `Button` (text) | Text button: “Forgot password?” is a side action, kept quiet | — | — | `auth.signin.forgot.button.tooltip` |
| `txt_code` | `TextBox` (outlined) | One line for “6-digit code”, with the label and `error` state built in | — | — | `auth.signin.code.tooltip` |
| `btn_verify` | `Button` (filled) | Filled: “Verify” is the main action of the second step (shown in place of `btn_signin`) | — | — | `auth.signin.verify.button.tooltip` |
| `btn_passkey` | `Button` (outlined) | The other kind of second factor | — | — | `auth.signin.passkey.button.tooltip` |
| `btn_reset_factor` | `Button` (text) | Text button: “Lost your second factor?” is a side action, kept quiet | — | — | `auth.signin.reset_factor.button.tooltip` |
| `load_wait` | `LoadingIndicator` | A short wait of unknown length | — | — | — |
| `text_message` | `Text` | Error or result, with an icon so that colour is not the only signal | body-medium | — | — |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Sign in | `btn_signin_click` | `sign_in` | The second-factor step shows, or one message for a wrong or locked sign-in |
| Verify code | `btn_verify_click` | `sign_in` with the code as the second factor | Signed in; the home screen of the role opens, or the page the user was on |
| Use passkey | `btn_passkey_click` | `sign_in` with the passkey as the second factor | Signed in; the home screen of the role opens, or the page the user was on |
| Forgot password | `btn_forgot_click` | none (`anvil.users.send_password_reset_email`) | The same message whether or not the address exists |
| Lost second factor | `btn_reset_factor_click` | none (`anvil.users.send_mfa_reset_email`) | An email with a link valid for 10 minutes |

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
| `auth.signin.title` | Sign in |
| `auth.signin.email.tooltip` | The email address of your account. |
| `auth.signin.email.label` | Email |
| `auth.signin.password.tooltip` | Your password. It is hidden as you type. |
| `auth.signin.password.label` | Password |
| `auth.signin.submit.button.tooltip` | Sign in to your account. |
| `auth.signin.submit.button` | Sign in |
| `auth.signin.forgot.button.tooltip` | Get an email to set a new password. |
| `auth.signin.forgot.button` | Forgot password? |
| `auth.signin.code.tooltip` | The code your authenticator app shows now. |
| `auth.signin.code.label` | 6-digit code |
| `auth.signin.verify.button.tooltip` | Check the code and sign in. |
| `auth.signin.verify.button` | Verify |
| `auth.signin.passkey.button.tooltip` | Sign in with your device's passkey or a security key. |
| `auth.signin.passkey.button` | Use passkey or security key |
| `auth.signin.reset_factor.button.tooltip` | Get an email to set up a new one. |
| `auth.signin.reset_factor.button` | Lost your second factor? |
| `auth.signin.failed.error` | Email or password not accepted. Check both, or wait 15 minutes after several tries. |
| `auth.signin.code.error` | That code was not accepted. Enter the code your app shows now. |
| `auth.signin.email_sent.message` | If the address has an account, an email is on its way. |
| `auth.signin.idle.message` | You were signed out after 30 minutes without activity. Sign in again. |
| `auth.signin.fresh.message` | For your safety, sign in again to do this. |
| `help.process.signin` | Sign in |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.signin` | `account_sign_in` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-01 | The whole sign-in |

## SetPasswordForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `auth.SetPasswordForm` |
| Purpose | Set a password from an emailed link and enrol the second factor |
| Screen type and width | Sign-in, 400px, centred card |
| Layout | `layouts.BlankLayout` |
| Route | `/set-password`, opened from the emailed link |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `card_setpw` | `Card` with `CardContentContainer` | One centred card | — | — | — |
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `txt_password` | `TextBox` (outlined) | `hide_text`; `supporting_text` states the rule | — | — | `auth.setpw.password.tooltip` |
| `txt_repeat` | `TextBox` (outlined) | `hide_text` keeps “Repeat password” unreadable on screen | — | — | `auth.setpw.repeat.tooltip` |
| `btn_save_password` | `Button` (filled) | Filled: “Set password” is the main action of the first step | — | — | `auth.setpw.submit.button.tooltip` |
| `text_factor` | `Text` | Explains the second step | body-medium | — | — |
| `btn_use_passkey` | `Button` (outlined) | One of the two kinds of second factor | — | — | `auth.setpw.passkey.button.tooltip` |
| `btn_use_app` | `Button` (outlined) | The other kind; hidden for an Owner | — | — | `auth.setpw.app.button.tooltip` |
| `img_qr` | `Image` (standard) | The theme has no component that shows a picture | — | — | — |
| `txt_code` | `TextBox` (outlined) | One line for “6-digit code”, with the label and `error` state built in | — | — | `auth.setpw.code.tooltip` |
| `btn_confirm_code` | `Button` (filled) | Filled: “Confirm” is the main action of the authenticator step | — | — | `auth.setpw.confirm.button.tooltip` |
| `text_message` | `Text` | Error or result, with an icon | body-medium | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| role that decides the factor choice | `users` | `role` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_my_account` | The role decides which second factors are offered |
| Set password | `btn_save_password_click` | `set_password` | Saved and the second step shows, or the reason on the field |
| Use passkey | `btn_use_passkey_click` | none (Anvil Users MFA) | The passkey is enrolled and the home screen opens |
| Use authenticator app | `btn_use_app_click` | none (Anvil Users MFA) | The QR picture and code field show |
| Confirm code | `btn_confirm_code_click` | none (Anvil Users MFA) | The factor is enrolled and the home screen opens |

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
| `auth.setpw.title` | Set your password |
| `auth.setpw.password.tooltip` | At least 8 characters. |
| `auth.setpw.password.label` | New password |
| `auth.setpw.repeat.tooltip` | Type the same password again. |
| `auth.setpw.repeat.label` | Repeat password |
| `auth.setpw.submit.button.tooltip` | Save your password and go on. |
| `auth.setpw.submit.button` | Set password |
| `auth.setpw.factor.body` | Add a second step to your sign-in. Owners use a passkey or security key. |
| `auth.setpw.passkey.button.tooltip` | Add this device's passkey or a security key. |
| `auth.setpw.passkey.button` | Use passkey or security key |
| `auth.setpw.app.button.tooltip` | Add a code from an authenticator app. |
| `auth.setpw.app.button` | Use authenticator app |
| `auth.setpw.qr.label` | Scan this with your authenticator app |
| `auth.setpw.code.tooltip` | The code your app shows after scanning. |
| `auth.setpw.code.label` | 6-digit code |
| `auth.setpw.confirm.button.tooltip` | Check the code and finish. |
| `auth.setpw.confirm.button` | Confirm |
| `auth.setpw.short.error` | Use at least 8 characters. |
| `auth.setpw.breached.error` | This password appears in known leaks. Choose another. |
| `auth.setpw.context.error` | Do not use the business name, the app name or your email in the password. |
| `auth.setpw.mismatch.error` | The two passwords differ. Type them again. |
| `auth.setpw.link.error` | This link has expired or was used. Ask for a new one. |
| `help.process.first_signin` | Set up your sign-in |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.first_signin` | `account_first_sign_in` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-01 | The first-time step from the invitation |

## UsersForm

A row never offers an action the server refuses: none on the signed-in user's own role or status, none that removes the last active Owner, and for a Manager only Admin and Staff rows and roles. An active person's status icon takes `theme:status-success` and an invited person's `theme:status-pending`. “Takes bookings” (`mnu_practitioner`) calls a function of f-031 and is wired with the f-031 ticket that builds it.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.UsersForm` |
| Purpose | Invite team members, change roles, deactivate and end sessions |
| Screen type and width | List, 1200px (the `users` tab of Settings) |
| Layout | Inside `settings.SettingsForm` on `layouts.AdminLayout` |
| Route | None: tab `users` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `btn_invite` | `Button` (filled) | Filled: “Invite team member” is the main action of the list | — | — | `users.invite.button.tooltip` |
| `btn_audit` | `Button` (outlined) | Outlined: “Audit trail” ranks below the main action (Owner only) | — | — | `users.audit.button.tooltip` |
| `dg_users` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |
| `text_status` | `Text` with icon | A short state with a word and an icon; `icon_color` carries the status colour, which `Chip` has no property for | body-medium | — | — |
| `ibm_row` | `IconButtonMenu` | Several actions of a row without a button for each | — | — | `users.row.menu.tooltip` |
| `mnu_role` | `MenuItem` | Menu row “Change role” acts on its own row only | — | — | `users.row.role.tooltip` |
| `mnu_resend` | `MenuItem` | Menu row “Send invitation again” acts on its own row only, only while invited | — | — | `users.row.resend.tooltip` |
| `mnu_status` | `MenuItem` | Menu row “Deactivate” acts on its own row only | — | — | `users.row.status.tooltip` |
| `mnu_practitioner` | `MenuItem` with `selected` | Shows and changes whether this person takes bookings; only where the product has bookings | — | — | `users.row.practitioner.tooltip` |
| `mnu_sessions` | `MenuItem` | Owner only | — | — | `users.row.sessions.tooltip` |
| `dlg_invite` | `Dialog`, modal form 480px | A short form that keeps the list in view | — | — | — |
| `txt_name` | `TextBox` (outlined) | One line for “Full name”, with the label and `error` state built in | — | — | `users.invite.name.tooltip` |
| `txt_email` | `TextBox` (outlined) | One line for “Email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `users.invite.email.tooltip` |
| `dd_role` | `DropdownMenu` (outlined) | “Role”: one of a few fixed values, picked in one field without taking screen space | — | — | `users.invite.role.tooltip` |
| `btn_send_invite` | `Button` (filled) | Filled: “Send invitation” is the main action of the dialog | — | — | `users.invite.send.button.tooltip` |
| `btn_cancel` | `Button` (text) | Closes the dialog | — | — | `common.cancel.button.tooltip` |
| `dlg_confirm` | `Dialog` | Confirms a change that ends access | — | — | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| name, email, role, status | `users` | `full_name`, `email`, `role`, `account_status` |
| last sign-in | `users` | `last_login` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_users` | The team list |
| Set who takes bookings | `mnu_practitioner_click` | `save_practitioner` | The person is offered, or no longer offered, for booking |
| Invite | `btn_send_invite_click` | `invite_user` | The person is listed as invited; a fresh sign-in is asked first when the role is Owner |
| Open the audit trail | `btn_audit_click` | none | `settings.AuditForm` opens |
| Send again | `mnu_resend_click` | `resend_invitation` | A new link is sent |
| Change role | `mnu_role_click` | `change_role` | After a fresh sign-in the new role shows |
| Deactivate or reactivate | `mnu_status_click` | `set_account_status` | Status changes after confirmation |
| End sessions | `mnu_sessions_click` | `end_user_sessions` | Signed out everywhere after confirmation |
| Open the invitation | `btn_invite_click` | none | The invitation dialog opens |
| Cancel | `btn_cancel_click` | none | The dialog closes and nothing is saved |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:group_add` |
| Heading | `users.empty.heading` |
| Body text | `users.empty.body` |
| Primary action | `btn_invite` |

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
| `users.invite.button.tooltip` | Send an invitation by email. |
| `users.invite.button` | Invite team member |
| `users.audit.button.tooltip` | See who did what, and when. |
| `users.audit.button` | Audit trail |
| `users.grid.name.column` | Name |
| `users.grid.email.column` | Email |
| `users.grid.role.column` | Role |
| `users.grid.status.column` | Status |
| `users.grid.last.column` | Last sign-in |
| `users.status.invited` | Invited |
| `users.status.active` | Active |
| `users.status.deactivated` | Deactivated |
| `users.row.menu.tooltip` | Actions for this person. |
| `users.row.menu` | Actions |
| `users.row.role.tooltip` | Give this person another role. |
| `users.row.role` | Change role |
| `users.row.resend.tooltip` | Send the invitation again. |
| `users.row.resend` | Send invitation again |
| `users.row.status.tooltip` | Stop or restore this person's sign-in. |
| `users.row.deactivate` | Deactivate |
| `users.row.reactivate` | Reactivate |
| `users.row.practitioner.tooltip` | Choose whether people can book this person. |
| `users.row.practitioner` | Takes bookings |
| `users.row.sessions.tooltip` | Sign this person out everywhere now. |
| `users.row.sessions` | End sessions |
| `users.invite.dialog.title` | Invite team member |
| `users.invite.name.tooltip` | The person's name. |
| `users.invite.name.label` | Full name |
| `users.invite.email.tooltip` | Where the invitation goes. |
| `users.invite.email.label` | Email |
| `users.invite.role.tooltip` | What this person may do. |
| `users.invite.role.label` | Role |
| `users.invite.send.button.tooltip` | Send it now. |
| `users.invite.send.button` | Send invitation |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `role.name.owner` | Owner |
| `role.name.manager` | Manager |
| `role.name.admin` | Admin |
| `role.name.staff` | Staff |
| `users.empty.heading` | No team members yet |
| `users.empty.body` | Invite the people who work with you. |
| `users.invite.sent.message` | Invitation sent. |
| `users.invite.in_use.error` | This email already has an account. |
| `users.invite.not_sent.error` | Email not sent. Use Send invitation again. |
| `users.confirm.deactivate.body` | Deactivate {name}? They are signed out and cannot sign in. |
| `users.confirm.sessions.body` | Sign {name} out everywhere? |
| `common.confirm.button` | Confirm |
| `users.last_owner.error` | The business must keep one active Owner. |
| `help.process.team_invite` | Invite a team member |
| `help.process.team_roles` | Change roles and access |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.team_invite` | `team_invite` |
| `help.process.team_roles` | `team_roles` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-03 | The whole of managing the team |

## AccountForm

My booking profile (`card_booking`) is built with the ticket of f-031 that builds `save_practitioner` and shows only to a person who takes bookings. My calendar (`card_calendar`) is built with the ticket of f-031.2 and shows only where the product has f-031.2. The calendar state comes from `get_calendar_connection` (f-031), so the common account function reads no booking data.

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.AccountForm` |
| Purpose | The team member's own name, phone, language, password, sign-in email and calendar |
| Screen type and width | Editor, 900px, sectioned panels |
| Layout | `layouts.AdminLayout` |
| Route | `/account` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `card_profile` | `Card` with `CardContentContainer` | Keeps everything about “Your details” together as one subject | — | — | — |
| `hdg_profile` | `Heading` | Names the “Your details” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_name` | `TextBox` (outlined) | One line for “Full name”, with the label and `error` state built in | — | — | `account.name.tooltip` |
| `txt_phone` | `TextBox` (outlined) | One line for “Phone”, with the label and `error` state built in; `type` tel gives the number keyboard | — | — | `account.phone.tooltip` |
| `dd_language` | `DropdownMenu` (outlined) | “Language”: one of the offered languages, picked in one field without taking screen space | — | — | `account.language.tooltip` |
| `btn_save` | `Button` (filled) | Filled: “Save” is the main action | — | — | `common.save.button.tooltip` |
| `card_password` | `Card` with `CardContentContainer` | Keeps everything about “Password” together as one subject | — | — | — |
| `hdg_password` | `Heading` | Names the “Password” panel, as `Card` has no title of its own | title-medium | — | — |
| `txt_old` | `TextBox` (outlined) | `hide_text` keeps “Current password” unreadable on screen | — | — | `account.password.old.tooltip` |
| `txt_new` | `TextBox` (outlined) | `hide_text` keeps “New password” unreadable on screen | — | — | `account.password.new.tooltip` |
| `btn_password` | `Button` (outlined) | Outlined: “Change password” ranks below the main action | — | — | `account.password.button.tooltip` |
| `card_email` | `Card` with `CardContentContainer` | Keeps everything about “Sign-in email” together as one subject | — | — | — |
| `hdg_email` | `Heading` | Names the “Sign-in email” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_current_email` | `Text` | Shows the current address | body-medium | — | — |
| `txt_new_email` | `TextBox` (outlined) | One line for “New email”, with the label and `error` state built in; `type` email gives the email keyboard | — | — | `account.email.new.tooltip` |
| `btn_email` | `Button` (outlined) | Outlined: “Change email” ranks below the main action | — | — | `account.email.button.tooltip` |
| `card_booking` | `Card` with `CardContentContainer` | Keeps everything about “My booking profile” together as one subject | — | — | — |
| `hdg_booking` | `Heading` | Names the “My booking profile” panel, as `Card` has no title of its own | title-medium | — | — |
| `img_photo` | `Image` (standard) | The theme has no component that shows a stored picture | — | — | — |
| `fu_photo` | `FileLoader` | “Photo (optional)” opens the device's file chooser | — | — | `account.booking.photo.tooltip` |
| `txt_specialisations` | `TextBox` (outlined) | One line for “What you specialise in (optional)”, with the label and `error` state built in | — | — | `account.booking.specialisations.tooltip` |
| `txt_meeting_link` | `TextBox` (outlined) | One line for “Video meeting link (optional)”, with the label and `error` state built in | — | — | `account.booking.link.tooltip` |
| `btn_save_booking` | `Button` (outlined) | Outlined: “Save booking profile” ranks below the main action | — | — | `account.booking.save.button.tooltip` |
| `card_calendar` | `Card` with `CardContentContainer` | Keeps everything about “My calendar” together as one subject | — | — | — |
| `hdg_calendar` | `Heading` | Names the “My calendar” panel, as `Card` has no title of its own | title-medium | — | — |
| `text_calendar_state` | `Text` with icon | Says whether the calendar is connected | body-medium | — | — |
| `btn_connect` | `Button` (outlined) | Shown while not connected | — | — | `account.calendar.connect.button.tooltip` |
| `btn_disconnect` | `Button` (text) | Shown while connected | — | — | `account.calendar.disconnect.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `txt_name`, `txt_phone`, `dd_language` | `users` | `full_name`, `phone`, `language` |
| `text_current_email` | `users` | `email`, `pending_email` |
| `text_calendar_state` | `calendar_connections` | `connected` |
| `img_photo` | `users` | `photo` |
| `txt_specialisations` | `users` | `specialisations` |
| `txt_meeting_link` | `users` | `meeting_link` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_my_account`, `get_offered_languages`, `get_calendar_connection` | Fields filled; the calendar state shown |
| Save | `btn_save_click` | `update_my_account` | Saved; the page reloads in a new language |
| Change password | `btn_password_click` | `set_password` | Saved, or the reason on the field |
| Change email | `btn_email_click` | `request_email_change` | After a fresh sign-in, a link goes to the new address |
| Save booking profile | `btn_save_booking_click` | `save_practitioner` | Saved and confirmed |
| Connect calendar | `btn_connect_click` | `connect_calendar` | Google's sign-in opens; on return the state shows connected |
| Disconnect | `btn_disconnect_click` | `disconnect_calendar` | Access is revoked after confirmation |

### 5. Empty State

No empty state: the form always shows the user's own account.

### 6. Access

| Role | Scope |
|---|---|
| Owner | own |
| Manager | own |
| Admin | own |
| Staff | own |
| Customer | none |
| SignedOut | none |

### 7. Text

| Phrase key | English text |
|---|---|
| `account.title` | My account |
| `account.profile.title` | Your details |
| `account.name.tooltip` | Your name as your team sees it. |
| `account.name.label` | Full name |
| `account.phone.tooltip` | Your phone number, with country code. |
| `account.phone.label` | Phone |
| `account.language.tooltip` | The language of your screens and emails. |
| `account.language.label` | Language |
| `common.save.button.tooltip` | Save your changes. |
| `common.save.button` | Save |
| `account.password.title` | Password |
| `account.password.old.tooltip` | The password you use now. |
| `account.password.old.label` | Current password |
| `account.password.new.tooltip` | At least 8 characters. |
| `account.password.new.label` | New password |
| `account.password.button.tooltip` | Save the new password. |
| `account.password.button` | Change password |
| `account.email.title` | Sign-in email |
| `account.email.new.tooltip` | A confirmation link goes to this address. |
| `account.email.new.label` | New email |
| `account.email.button.tooltip` | Send the confirmation link. |
| `account.email.button` | Change email |
| `account.booking.title` | My booking profile |
| `account.booking.photo.tooltip` | Optional. Your photo is shown publicly on the booking page. |
| `account.booking.photo.label` | Photo (optional) |
| `account.booking.specialisations.tooltip` | Shown publicly on the booking page. |
| `account.booking.specialisations.label` | What you specialise in (optional) |
| `account.booking.link.tooltip` | Used for video bookings when no Google Calendar is connected. |
| `account.booking.link.label` | Video meeting link (optional) |
| `account.booking.save.button.tooltip` | Save your booking profile. |
| `account.booking.save.button` | Save booking profile |
| `account.calendar.title` | My calendar |
| `account.calendar.connected` | Google Calendar connected |
| `account.calendar.disconnected` | Google Calendar not connected |
| `account.calendar.connect.button.tooltip` | Show your busy times and add your bookings. |
| `account.calendar.connect.button` | Connect Google Calendar |
| `account.calendar.disconnect.button.tooltip` | Stop using your Google Calendar. |
| `account.calendar.disconnect.button` | Disconnect |
| `language.name.en` | English |
| `language.name.fr` | Français |
| `language.name.de` | Deutsch |
| `language.name.es` | Español |
| `language.name.it` | Italiano |
| `account.saved.message` | Saved. |
| `account.email.sent.message` | Check the new address for the confirmation link. |
| `account.email.taken.error` | Another account uses this address. |
| `account.password.wrong.error` | The current password is not right. |
| `account.calendar.failed.error` | Google did not connect. Try again. |
| `account.calendar.disconnect.body` | Disconnect your Google Calendar? |
| `help.process.account` | Change your details and password |
| `help.process.calendar_connect` | Connect your Google Calendar |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.account` | `account_details` |
| `help.process.calendar_connect` | `calendar_connect` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-04 | The personal settings |
| UF-21 | Connecting Google Calendar |

## AuditForm

### 1. Form

| Item | Value |
|---|---|
| Module path | `settings.AuditForm` |
| Purpose | Read the audit trail still held in the instance, with filters |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/settings/audit` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `flow_filters` | `FlowPanel` (standard) | A row of filters; the theme has no container component | — | — | — |
| `dp_from` | `DatePicker` | “From” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `audit.filter.from.tooltip` |
| `dp_to` | `DatePicker` | “To” is one date, typed or picked from a calendar. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `audit.filter.to.tooltip` |
| `dd_user` | `DropdownMenu` (outlined) | “Person”: one of the team, picked in one field without taking screen space | — | — | `audit.filter.user.tooltip` |
| `dd_action` | `DropdownMenu` (outlined) | “Action”: one of the recorded kinds, picked in one field without taking screen space | — | — | `audit.filter.action.tooltip` |
| `dd_object` | `DropdownMenu` (outlined) | “Record type”: one of the recorded types, picked in one field without taking screen space | — | — | `audit.filter.object.tooltip` |
| `btn_clear` | `Button` (outlined) | Outlined: “Clear filters” ranks below the main action (also the empty state's action) | — | — | `common.clear_filters.button.tooltip` |
| `dg_audit` | `DataGrid` with `RepeatingPanel` and `DataRowPanel` (standard) | The theme has no table | — | mobile | — |

### 3. Data

| Element | Table | Column |
|---|---|---|
| rows | `activity_log` | `created_at`, `actor`, `user_id`, `action_type`, `object_type`, `object_id` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `list_audit`, `list_users` | Newest entries |
| Change a filter | `dp_from_change`, `dp_to_change`, `dd_user_change`, `dd_action_change`, `dd_object_change` | `list_audit` | Filtered entries |
| Clear filters | `btn_clear_click` | `list_audit` | All entries |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:history` |
| Heading | `audit.empty.heading` |
| Body text | `audit.empty.body` |
| Primary action | `btn_clear` |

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
| `audit.title` | Audit trail |
| `audit.filter.from.tooltip` | Show entries from this day. |
| `audit.filter.from.label` | From |
| `audit.filter.to.tooltip` | Show entries up to this day. |
| `audit.filter.to.label` | To |
| `audit.filter.user.tooltip` | Show one person's actions. |
| `audit.filter.user.label` | Person |
| `audit.filter.action.tooltip` | Show one kind of action. |
| `audit.filter.action.label` | Action |
| `audit.filter.object.tooltip` | Show one kind of record. |
| `audit.filter.object.label` | Record type |
| `common.clear_filters.button.tooltip` | Show all entries again. |
| `common.clear_filters.button` | Clear filters |
| `audit.grid.at.column` | Time |
| `audit.grid.user.column` | Who |
| `audit.grid.action.column` | Action |
| `audit.grid.object.column` | Record |
| `audit.empty.heading` | Nothing to show |
| `audit.empty.body` | No entry matches these filters. Older entries are in Settings, Data. |
| `help.process.audit` | Read the audit trail |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.audit` | `team_audit_trail` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-03 | The Owner reads what was done |
