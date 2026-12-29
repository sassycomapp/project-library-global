---
title: "shared-f-006-screens"
status: draft
updated: "2026-12-28"
doc-id: "mb-b24badca"
type: feature
aliases: ["mb-b24badca"]
---
# shared-f-006 — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## TooltipSwitch

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.TooltipSwitch` |
| Purpose | Switch the signed-in user's tooltips on or off |
| Screen type and width | Embedded in a layout |
| Layout | Inside `layouts.AdminLayout` |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `sw_tooltips` | `Switch` beside a `Text` | An on or off state; a `Button` would not show which is set; the `Text` names it, as `Switch` has no text of its own | — | — | `tooltip.switch.tooltip` |

### 3. Data

| Element | Table | Column |
|---|---|---|
| `sw_tooltips` | `users` | `tooltips_on` |

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Change the switch | `sw_tooltips_change` | `update_my_account` | Every tooltip shows or hides at once, without a reload |

### 5. Empty State

No empty state: the switch always has a value (on for a new user).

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
| `tooltip.switch.tooltip` | Show or hide these short explanations. |
| `tooltip.switch.label` | Tooltips |
| `help.process.tooltips` | Turn tooltips on or off |

### 8. Help Videos

| Process | Help video |
|---|---|
| `help.process.tooltips` | `tooltips_switch` |

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Controls the tooltips |

## HelpMenu

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.HelpMenu` |
| Purpose | List the help videos of this page, or of the whole application |
| Screen type and width | Embedded menu |
| Layout | Inside every layout |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `ibm_help` | `IconButtonMenu` | An icon in the app bar that opens a list; a `ButtonMenu` would take the width of words | — | — | `help.menu.button.tooltip` |
| `mnu_video` | `MenuItem`, one for each process | A menu row of the theme's own menu | — | — | `help.menu.item.tooltip` |
| `mnu_all` | `MenuItem` with `selected` | Shows whether all videos are listed; a `Switch` cannot sit in a theme menu | — | — | `help.menu.all.tooltip` |
| `mnu_none` | `MenuItem`, `enabled` false | Says that a page has no video | — | — | — |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Choose a video | `mnu_video_click` | none | `components.VideoPlayer` opens with that video |
| Show all help videos | `mnu_all_click` | none | The list changes between this page and every page |

### 5. Empty State

No empty state of four parts: the menu shows the fixed catalogue, not stored data; a page without a video shows `mnu_none`.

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
| `help.menu.button.tooltip` | Watch a short video about this page. |
| `help.menu.button` | Help videos |
| `help.menu.item.tooltip` | Play this video. |
| `help.menu.all.tooltip` | List the videos of every page. |
| `help.menu.all` | Show all help videos |
| `help.menu.none` | No video for this page |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Opens a help video |

## VideoPlayer

The Watch offer of a tooltip opens the same player.

### 1. Form

| Item | Value |
|---|---|
| Module path | `components.VideoPlayer` |
| Purpose | Play a help video over the page, in the user's language |
| Screen type and width | Modal detail, 640px |
| Layout | A dialog over the page |
| Route | None: a custom component |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|
| `dlg_video` | `Dialog` | Keeps the user on the page; holds focus and closes with Escape | — | — | — |
| `player_host` | Custom component: a hidden widget around the HTML5 `video` element with a `track` | The theme has no video player; f-006 specification 1.4 sets a plain HTML5 player. listed in the custom component register | — | — | — |
| `btn_close` | `Button` (text) | Closes the player | — | — | `video.player.close.button.tooltip` |

### 3. Data

The form shows no stored data.

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|
| Open | `form_show` | none | Plays the file of the user's language; where there is none, the English file with subtitles |
| Close | `btn_close_click` | none | The dialog closes and the page is as before |

### 5. Empty State

No empty state: the player is opened only for a catalogued video.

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
| `video.player.close.button.tooltip` | Close the video. |
| `common.close.button` | Close |
| `tooltip.watch.action` | Watch |

### 8. Help Videos

No process of its own, so no help video.

### 9. User Flows

| Flow | Part this form plays |
|---|---|
| UF-24 | Plays the video |
