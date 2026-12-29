---
title: "shared-f-006-scope"
updated: "2026-12-28"
doc-id: "mb-f169bccd"
type: feature
tags: ["languages", "screens"]
aliases: ["mb-f169bccd"]
---
# shared-f-006 — Scope

## Purpose

Every user can work without training: each page explains itself with tooltips and short help videos, and everyone reads the application in their own language. Ease of use is what lets a client run Mybizz with no setup call and almost no support.

## Parts

| Part | Name | Rules |
|---|---|---|
| f-006.1 | Tooltips | 7, 14 |
| f-006.2 | Tooltip switch | 6, 7, 15 |
| f-006.3 | Help videos | 6, 8 to 11, 14 |
| f-006.4 | App language | 1 to 5, 13 |

Which products use each part is in the register. Rule 12 applies to every part.

## Rules

### Languages

1. The languages are English, French, German, Spanish (Spain) and Italian, as [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) section 1 sets them out. No other language is offered.
2. The business language (`business_profile.app_language`) is chosen in the setup wizard's `language` step (f-003) and changed on the Settings Business profile tab (f-004). It sets the language of the public website, invoices, quotes, statements and other documents, sample data, and emails to people without an account.
3. Each user reads the application in their own language (`users.language`, f-001; decision 26). A team member starts in the business language; a Customer who registers starts in the browser's language when that language is offered, otherwise in the business language. The user changes it in their own account. Screens, emails to that user, help videos and WhatsUp's spoken answers (f-023) follow it. Webchat voice (f-045) speaks each reply in the language the reply is written in (f-048). The client's chosen voice (`natural_voice_name`, f-045) speaks the business language; every other language uses one default Amazon Polly neural voice of that language, named in f-023's specification.
4. A language is offered only when every phrase key exists in it and the tests of spec-translation section 11 pass.
5. Every fixed text is a phrase key, translated as spec-translation sections 3 to 7 set out; server functions return phrase keys with their values, never finished text. The client's own content is not translated.

### Help

6. Pages show the always-available controls of [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) section 12: the help video menu on every page, the tooltips switch for every signed-in user, and the dashboard link for team members only.
7. Every actionable component has a tooltip, which shows while the user's tooltips switch (`users.tooltips_on`, f-001) is on. The switch is on for a new user.
8. The help video menu lists the help video of every process on the page, with a switch to list every help video of the application.
9. A help video plays in a pop-up, f-006's own plain HTML5 video player with a subtitle track, in the user's language. Where that language's version does not yet exist, the English version plays with subtitles in the user's language.
10. Help videos are Mybizz's own, held once per language in Mybizz's media bucket at `media.mybizz.live` and played as direct video files; they set no cookies. Every instance plays the same files, so a new or corrected video reaches every client at once.
11. Each page's processes and the help video of each are named in the page's screen requirements, and every listed video exists in English before the page is released.
14. A tooltip says in one or two plain sentences what the component does. Where its process has a help video, the tooltip also offers Watch, which plays that video in the pop-up over the page, so the user learns exactly where the question arises.
15. Team members and Customers each have their own tooltips switch. It changes nothing for any other user.

### Ease of use

12. Every workflow follows the natural order of the task, and no page leaves a user without guidance or a way back.
13. Layouts allow text up to 40% longer than English and are checked in German, the longest of the five.

## Limits

- The Help button, support tickets and feedback belong to f-007.
- The language of AI replies to a customer belongs to f-048.
- Producing the help videos is Mybizz's film work, outside the applications.

## Depends on

- f-001: `users.language` and `users.tooltips_on`.
- f-003 and f-004: where the business language is set.

## Links

- **Governs:** [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (how phrases are translated); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (the always-available controls); [[[default:adr-global/adr-supported-languages]]](C:/dev/project-library-global/adr-global/adr-supported-languages.md) (the five languages).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (users.language and tooltips_on); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the wizard step that sets the business language); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the Settings tab that changes the business language); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (WhatsUp's spoken answers); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (the language of replies); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-006/tests]]](C:/dev/project-library-global/shared-features/shared-f-006/tests.md).
- **Topics:** languages; screens.
