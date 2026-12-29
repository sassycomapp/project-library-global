---
title: "shared-f-048-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-8dfe2e57"
type: feature
aliases: ["mb-8dfe2e57"]
---
# shared-f-048 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## InboxForm

Staff see their own contacts and enquiries assigned to them or to no one. Spam emails held by the email service have no message row until released. 

### 1. Form

| Item | Value |
|---|---|
| Module path | `inbox.InboxForm` |
| Purpose | Every enquiry, one row per conversation, with a separate spam list |
| Screen type and width | List, 1200px |
| Layout | `layouts.AdminLayout` |
| Route | `/inbox` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `tabs_view` | `Tabs` | Two lists of one subject. Tooltip shown with `m3.RichTooltip`, as the component has no `tooltip` property | — | — | `inbox.tabs.tooltip` |
| `dd_channel` | `DropdownMenu` (outlined) | “Channel”: one of the channels, picked in one field without taking screen space | — | — | `inbox.channel.tooltip` |
| `dd_status` | `DropdownMenu` (outlined) | “State”: one of a fixed set, picked in one field without taking screen space | — | — | `inbox.status.tooltip` |
| `dd_class` | `DropdownMenu` (outlined) | “Kind”: one of a fixed set, picked in one field without taking screen space | — | — | `inbox.class.tooltip` |
| `rp_threads` | `RepeatingPanel` (standard) of `ListItem` | A row with name, summary and time suits a narrow screen | — | — | — |
| `lnk_thread` | `Link` | Opens the conversation | — | — | `inbox.open.tooltip` |
| `chip_flags` | `Chip` (assist) with icon | Channel, urgency and waiting state as words and icons | — | — | — |
| `btn_release` | `Button` (outlined) | Outlined: “Not spam” ranks below the main action on the Spam tab | — | — | `inbox.release.button.tooltip` |
| `btn_setup` | `Button` (filled) | The empty state's action, Owner only | — | — | `inbox.setup.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| rows | `messages` | `contact_id`, `channel`, `status`, `classification`, `urgency`, `summary`, `created_at` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load, tab, filters | `form_show`, `tabs_view_change`, `dd_channel_change`, `dd_status_change`, `dd_class_change` | `list_inbox` | Conversations the role may see |
| Open | `lnk_thread_click` | none | `inbox.ThreadForm` opens |
| Not spam | `btn_release_click` | `release_spam` | Processed as an enquiry |
| Set up channels | `btn_setup_click` | none | `settings.SettingsForm` opens at the Channels tab |

### 5. Empty State

| Part | Content |
|---|---|
| Icon | `mi:inbox` |
| Heading | `inbox.empty.heading` |
| Body text | `inbox.empty.body` |
| Primary action | `btn_setup` |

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
| `inbox.title` | Inbox |
| `inbox.tabs.tooltip` | Choose enquiries or spam. |
| `inbox.tab.enquiries` | Enquiries |
| `inbox.tab.spam` | Spam |
| `inbox.channel.tooltip` | Show one channel. |
| `inbox.channel.label` | Channel |
| `inbox.status.tooltip` | Show one state. |
| `inbox.status.label` | State |
| `inbox.class.tooltip` | Show one kind of enquiry. |
| `inbox.class.label` | Kind |
| `inbox.open.tooltip` | Open this conversation. |
| `inbox.open` | Open |
| `channel.email` | Email |
| `channel.webform` | Web form |
| `channel.webchat` | Website chat |
| `channel.whatsapp` | WhatsApp |
| `channel.sms` | SMS |
| `enquiry.urgent` | Urgent |
| `enquiry.waiting` | Waiting for you |
| `inbox.release.button.tooltip` | Send it to the front desk. |
| `inbox.release.button` | Not spam |
| `inbox.setup.button.tooltip` | Choose where enquiries come from. |
| `inbox.setup.button` | Set up channels |
| `inbox.empty.heading` | No enquiries yet |
| `inbox.empty.body` | Enquiries from your channels appear here. |
| `inbox.released.message` | Moved to your enquiries. |
| `enquiry.class.new_lead` | New lead |
| `enquiry.class.existing` | Existing customer |
| `enquiry.class.supplier` | Supplier |
| `enquiry.class.spam` | Spam |
| `enquiry.class.unsupported` | Not supported |
| `help.process.inbox` | Read your enquiries |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.inbox` | `inbox_overview` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-10 | Where enquiries arrive |

## ThreadForm

The send buttons are off while a reply is being sent or once it is handled. With no draft the box is empty for the team to write. The send buttons call the f-049 functions; this is the approval screen of f-049. `approve`, `edit_and_send` and `reject` are wired with the f-049 approval ticket that builds them.

### 1. Form

| Item | Value |
|---|---|
| Module path | `inbox.ThreadForm` |
| Purpose | One conversation, the draft reply and the decision on it |
| Screen type and width | Editor, 900px |
| Layout | `layouts.AdminLayout` |
| Route | `/inbox/{contact_id}` |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `hdg_title` | `Heading` | Page title | headline-large | — | — |
| `li_contact` | `ListItem` | Who it is, with channel, kind and urgency | — | — | — |
| `lnk_contact` | `Link` | Opens the contact | — | — | `thread.contact.tooltip` |
| `hdg_summary` | `Heading` | The one-sentence summary | title-medium | — | — |
| `rp_messages` | `RepeatingPanel` (standard) of `Card` | Each message with sender, time and body | — | — | — |
| `li_reasons` | `ListItem` | Why the draft needs care, with the doubtful words highlighted | — | — | — |
| `txt_draft` | `TextArea` (outlined) | “Reply” can run to several lines; `TextArea` grows the field and keeps its label | — | — | `thread.draft.tooltip` |
| `btn_approve` | `Button` (filled) | Filled: “Approve and send” is the main action when a draft is unchanged | — | — | `thread.approve.button.tooltip` |
| `btn_send_edit` | `Button` (outlined) | Outlined: “Send my version” ranks below the main action (sends your changed text) | — | — | `thread.send_edit.button.tooltip` |
| `btn_reject` | `Button` (text) | Text button: “Reject” is a side action, kept quiet (destructive) | — | — | `thread.reject.button.tooltip` |
| `btn_redraft` | `Button` (outlined) | Outlined: “New draft” ranks below the main action | — | — | `thread.redraft.button.tooltip` |
| `dd_saved` | `DropdownMenu` (outlined) | “Insert saved reply”: one approved reply, picked in one field without taking screen space | — | — | `thread.saved_reply.tooltip` |
| `assist_reply` | `components.AssistButton` | Present only where the product has the reply assist | — | — | — |
| `dlg_reason` | `Dialog`, modal form 480px | Asks why a draft is rejected | — | — | — |
| `txt_reason` | `TextBox` (outlined) | One line for “Reason”, with the label and `error` state built in | — | — | `thread.reason.tooltip` |
| `btn_confirm_reject` | `Button` (filled) | Filled: “Reject draft” is the main action of the dialog | — | — | `thread.reason.button.tooltip` |
| `dlg_faq` | `Dialog`, modal form 480px | Offers to keep a new answer | — | — | — |
| `btn_save_faq` | `Button` (filled) | Filled: “Save” is the main action of the dialog | — | — | `thread.faq.button.tooltip` |
| `btn_cancel` | `Button` (text) | Text button: “Cancel” is a side action, kept quiet | — | — | `common.cancel.button.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| thread | `messages` | `direction`, `channel`, `body`, `subject`, `status`, `created_at`, `actor` |
| header and checks | `messages` | `classification`, `urgency`, `summary`, `needs_review`, `review_reasons` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Page load | `form_show` | `get_thread` | The conversation and draft |
| Approve | `btn_approve_click` | `approve` | Sent once; queue item closed |
| Send own | `btn_send_edit_click` | `edit_and_send` | Edited reply saved and sent; draft kept |
| Reject | `btn_reject_click` | none | The dialog asks for the reason |
| Confirm the rejection | `btn_confirm_reject_click` | `reject` | Draft rejected with reason |
| New draft | `btn_redraft_click` | `redraft` | A new draft, or why not |
| Insert reply | `dd_saved_change` | `insert_saved_reply` | Text filled in |
| Keep answer | `btn_save_faq_click` | `save_to_faqs` | Approved question saved |
| Open the contact | `lnk_contact_click` | none | `crm.ContactForm` opens |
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
| `thread.title` | Conversation |
| `thread.contact.tooltip` | Open this contact. |
| `thread.contact.link` | View contact |
| `review.custom_pricing` | Asks for a special price |
| `review.commitment` | Asks for a promise |
| `review.claim` | Says something not in your records |
| `review.validation` | Could not be checked |
| `thread.draft.tooltip` | Read it, change it, then send. |
| `thread.draft.label` | Reply |
| `thread.approve.button.tooltip` | Send this reply now. |
| `thread.approve.button` | Approve and send |
| `thread.send_edit.button.tooltip` | Send your changed reply. |
| `thread.send_edit.button` | Send my version |
| `thread.reject.button.tooltip` | Do not send this draft. |
| `thread.reject.button` | Reject |
| `thread.redraft.button.tooltip` | Ask the AI again. |
| `thread.redraft.button` | New draft |
| `thread.saved_reply.tooltip` | Put an approved reply into the box. |
| `thread.saved_reply.label` | Insert saved reply |
| `thread.reason.tooltip` | A short reason for the record. |
| `thread.reason.label` | Reason |
| `thread.reason.button.tooltip` | Reject the draft with this reason. |
| `thread.reason.button` | Reject draft |
| `thread.faq.title` | Save to questions |
| `thread.faq.button.tooltip` | Keep this answer for next time. |
| `thread.faq.button` | Save |
| `common.cancel.button.tooltip` | Close without saving. |
| `common.cancel.button` | Cancel |
| `thread.handled.message` | This reply was already handled. |
| `thread.send.error` | Not sent. It stays in your queue. |
| `thread.no_draft.message` | There is no draft. Write the reply yourself. |
| `thread.reason.error` | Give a reason. |
| `thread.unfilled.error` | Complete the part in braces before sending. |
| `enquiry.class.new_lead` | New lead |
| `enquiry.class.existing` | Existing customer |
| `enquiry.class.supplier` | Supplier |
| `enquiry.class.spam` | Spam |
| `enquiry.class.unsupported` | Not supported |
| `help.process.approve_reply` | Check and send a reply |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.approve_reply` | `inbox_approve` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-12 | The whole of approving |
