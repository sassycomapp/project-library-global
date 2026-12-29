---
title: "shared-f-006-tests"
updated: "2026-12-28"
doc-id: "mb-762e1889"
type: test
tags: ["testing", "languages"]
aliases: ["mb-762e1889"]
---
# shared-f-006 — Acceptance tests

Shared by every product that uses f-006. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-006-AT-01 | Any instance | Call `get_offered_languages`; try to save `pt` | Only offered codes of `en`, `fr`, `de`, `es`, `it` return; `pt` is refused | 1 | BR |
| f-006-AT-02 | Business language `es`; a user with language `en` | Create an invoice, then open the public website | The invoice PDF and the website are in Spanish | 2 | LG |
| f-006-AT-03 | Business language `fr` | Invite a team member | The invitation and the new member's screens are in French | 3 | LG |
| f-006-AT-04 | Business language `fr`; a browser set to German | A Customer registers | The Customer's screens are in German | 3 | LG |
| f-006-AT-05 | A user with language `fr` in a business in `de` | The user switches to `it` | The application reloads in Italian; the business language stays `de` | 3 | LG |
| f-006-AT-19 | A team member with language `de` in a business in `fr`; webchat voice on | Ask WhatsUp a question; a visitor speaks French to the webchat | WhatsUp answers in German with the German default voice; the webchat answers in French with the client's chosen voice | 3 | IN |
| f-006-AT-06 | Italian missing one phrase key | Try to offer Italian | Italian is not offered; the scanner names the missing key | 4 | BR |
| f-006-AT-07 | Every form | Run the scanner of spec-translation section 11 | Every Designer text is a phrase key; every key exists in English | 5 | BR |
| f-006-AT-08 | A server function that refuses an action | Call it with the screen in French | The message shows in French; the server returned a key and values | 5 | LG |
| f-006-AT-09 | Every page | Look for the controls | The help video menu shows on every page, the tooltips switch for every signed-in user, and the dashboard link for team members only | 6 | LG |
| f-006-AT-10 | Tooltips on | Switch them off, move to another page, sign out and in | No tooltip shows anywhere until switched on; another user's tooltips are unaffected | 7 | LG |
| f-006-AT-11 | A new user | First sign-in | Tooltips are on | 7 | LG |
| f-006-AT-12 | A page with three processes | Open the help video menu, then switch to all | Three videos, then every video of the application | 8 | LG |
| f-006-AT-13 | A user in German; the German video of a process missing | Play it | The English video plays with German subtitles | 9 | LG |
| f-006-AT-14 | A help video playing | Inspect cookies and requests | No cookie is set; the file comes from `media.mybizz.live` | 10 | SC |
| f-006-AT-15 | The help catalogue | Check every entry | Every listed video exists in English | 11 | BR |
| f-006-AT-16 | Every admin screen | Show it in German at the narrowest supported width | No text is cut off | 13 | LG |
| f-006-AT-17 | Every page on the admin layout | Open the dashboard from the page, then press Return | The dashboard opens and Return goes back to the page | 12 | LG |
| f-006-AT-18 | Signed in as Admin | Call `set_app_language` | Refused with `not_allowed` | — | SC |
| f-006-AT-20 | A component whose process has a help video, and one whose process has none | Open each tooltip; choose Watch; close the pop-up | Both say in plain words what the component does; only the first offers Watch; the video plays over the page, and the page is unchanged after closing | 14 | LG |
| f-006-AT-21 | A Customer in the portal and a team member, both with tooltips on | The Customer switches tooltips off | The Customer sees none; the team member still sees them | 15 | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-006/specification]]](C:/dev/project-library-global/shared-features/shared-f-006/specification.md).
- **Topics:** testing; languages.
