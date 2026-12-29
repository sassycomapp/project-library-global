---
title: "shared-f-006-specification"
updated: "2026-12-28"
doc-id: "mb-0fdc472b"
type: feature
tags: ["languages", "screens", "media"]
aliases: ["mb-0fdc472b"]
---
# shared-f-006 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Which language is used

| Text | Language |
|---|---|
| Screens of a signed-in user | `users.language` |
| Sign-in, set-password and second-factor screens before sign-in | The browser's language when offered, otherwise the business language |
| Emails to a user | `users.language`, or the business language where the user has none yet (f-001) |
| Public website, documents, sample data, emails to people without an account | `business_profile.app_language` |
| Help videos | The language of the screen that opens them |
| WhatsUp's spoken answers (f-023) | `users.language`, in the default Polly voice of that language, or the client's chosen voice where it is the business language |
| Webchat voice answers to a visitor (f-045) | The language of the reply (`messages.language`, f-048): the client's chosen voice when it is the business language, otherwise that language's default voice |
| Stripe Checkout | The language of the screen that opens it, as its `locale` (spec-translation section 8) |

A language that is no longer offered falls back to the business language, then to English.

### 1.2 Changing a language

1. A user changes their language in their own account (`update_my_account`, f-001); the application reloads in that language.
2. The Owner or a Manager changes the business language on the Business profile tab (f-004) with `set_app_language`; the public website and every later document and email use it. Users keep their own language.
3. Both accept only an offered language (`get_offered_languages`).

### 1.3 Tooltips

1. Each actionable component carries its tooltip as a phrase key in the Designer.
2. The layout forms read `users.tooltips_on` once at sign-in; the switch calls `update_my_account` and shows or hides every tooltip at once, without a reload.
3. Where a component's process has a help video, the tooltip also offers "Watch" (rule 9).

### 1.4 Help video menu and pop-up

1. The help catalogue (`shared/help/catalogue.py` in App 2) lists, for each page, its processes: the process's phrase key and its video key.
2. The menu lists the current page's processes; its switch lists every page's.
3. The pop-up plays `https://media.mybizz.live/help/{language}/{video_key}.mp4` in f-006's own player, a plain HTML5 `video` element with a `track` for subtitles. Where that file does not exist, it plays the `en` file with `https://media.mybizz.live/help/subtitles/{language}/{video_key}.vtt`.
4. The bucket is Mybizz's own Cloudflare R2 bucket, public for reading only; no cookie-setting Cloudflare feature is enabled on `media.mybizz.live`.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_offered_languages` | Anyone, before or after sign-in | — | The offered language codes with their names | — |
| `set_app_language` | Owner, Manager | `language` | — | `not_allowed`, `language_not_offered`, `demo_read_only` |

`update_my_account` (f-001) saves `language` and `tooltips_on`, accepting only an offered language.

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `users` (f-001): `language`, `tooltips_on` | Layout forms at sign-in, every email to a user | `update_my_account` (f-001); at account creation (rule 3) |
| `business_profile` (f-004): `app_language` | Public website, documents, emails to people without an account | `set_app_language`; the setup wizard's `language` step (f-003) |
| `error_log` (`authoritative-schema`) | — | A phrase key missing in the current language (spec-translation section 4) |
| `activity_log` (f-001) | — | `set_app_language` (`setting_changed`) |

## 4. Integrations

- Mybizz's Cloudflare R2 media bucket at `media.mybizz.live`, read by the browser only.
- Anvil's Users service emails, one template each holding all five languages, set in App 3 (spec-translation section 7).

## 5. Security

- **Role scope:** as section 2.
- **Input:** a language code is accepted only from the offered list.
- **Browser:** the content security policy allows media from `media.mybizz.live` only; no help video sets a cookie.
- **Audited:** a change of the business language.

## 6. Text and languages

f-006 is the feature that provides the languages. Its own texts (the controls, the menu, the pop-up and the language names) exist in all five languages; each language's name is shown in that language.

## Links

- **Governs:** [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (phrase keys and emails); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (tooltips, help menu and dashboard link); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles).
- **Uses:** [[[default:anvil-docs/client/customisation/custom-components/_index]]](C:/dev/project-library-global/anvil-docs/client/customisation/custom-components/_index.md) (the tooltip switch and player components); [[[default:anvil-docs/client/adding-ui-elements/adding-html-elements]]](C:/dev/project-library-global/anvil-docs/client/adding-ui-elements/adding-html-elements.md) (the HTML5 video player); [[[default:anvil-docs/client/client-code/modules]]](C:/dev/project-library-global/anvil-docs/client/client-code/modules.md) (the help catalogue module); [[[default:anvil-docs/users/configuring-emails]]](C:/dev/project-library-global/anvil-docs/users/configuring-emails.md) (Users service email templates); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (spoken answers); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) (webchat voice); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md).
- **Built from:** [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md); [[[default:shared-features/shared-f-006/shared-f-006-schema]]](C:/dev/project-library-global/shared-features/shared-f-006/shared-f-006-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-006/tests]]](C:/dev/project-library-global/shared-features/shared-f-006/tests.md).
- **Topics:** languages; screens; media.
