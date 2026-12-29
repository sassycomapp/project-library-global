---
title: "shared-f-020-scope"
updated: "2026-12-28"
doc-id: "mb-ed1ee803"
type: feature
tags: ["contacts", "website pages", "marketing"]
aliases: ["mb-ed1ee803"]
---
# shared-f-020 — Scope

## Purpose

Every visitor who leaves their details on a form becomes a contact and a lead at once, with where they came from recorded, whether the form sits on the client's own website or on the client's Mybizz website and landing pages.

## Parts

| Part | Name | Rules |
|---|---|---|
| f-020.1 | Enquiry form, on the client's own website by one line of code, and on the Mybizz website's contact page | 5 to 7 |
| f-020.2 | Lead capture forms on the Mybizz website and landing pages | 8 to 11 |

Rules 1 to 4 and 12 to 14 apply to both parts.

## Rules

1. Each submission creates or finds the contact (`find_or_create_contact`, f-016) and creates a lead at `new_enquiry` (`create_lead`, f-016) in the same server call, with its source.
2. The source is recorded from the page's `utm_source`, `utm_medium` and `utm_campaign` values, the referring page, the landing page and the form.
3. Each form asks for marketing consent with a box that is not ticked in advance. A ticked box is pending until the person confirms it from the confirmation email (double opt-in, f-016); until then, and without the tick, the contact receives no marketing (f-018). The published Privacy Policy is linked beside every form (f-026 rule 11).
4. Spam is stopped by a hidden field, a minimum filling time of 3 seconds and a limit of 5 submissions an hour from one network address, counted by f-009's rate limiting. A stopped submission sees the same thank-you message and creates nothing.

### f-020.1 Enquiry form

5. The form asks for a name, an email address or a telephone number (at least one), and a message of up to 1,000 characters.
6. The client places the form on its own website by pasting one line of code once, given in the setup wizard (f-003) and in Settings → Channels (f-004). The form works only on the website domains the client lists there, and it is off until the client has published a Privacy Policy (f-026).
7. Each enquiry also reaches the front desk (f-048) as a web form message.

### f-020.2 Lead capture forms

8. The Owner and Managers create any number of capture forms: a heading, an offer text, the fields asked (name and email always; telephone, company and message as chosen), a thank-you text, and optionally a file to download and a sequence to join (f-019).
9. A capture form is placed on any page of the Mybizz website (f-027) or on a landing page (f-028).
10. After submitting, the visitor sees the thank-you text and the download link, and receives them by email once.
11. A capture fires the business event `lead_captured` (f-021) for sequences and automation rules, and enrols the contact in the form's own sequence; a contact without confirmed marketing consent receives the download only, and is sent the sequence once the consent is confirmed and while the enrolment lasts.

### Both parts

12. Each form's views, submissions and stopped spam are counted per day; the leads of a form show how many became customers.
13. While the client's public pages are closed (f-013), every form shows "Temporarily unavailable" and accepts nothing.
14. Every text of a form is in the business language (f-006); the fixed texts exist in all five languages.

## Limits

- The contact, lead and pipeline are f-016's; replies to enquiries are f-048's; sequences are f-019's; landing pages and their templates are f-028's; the chat bubble on the same line of code is f-044's.

## Depends on

- f-003 the website code step; f-004 Settings → Channels; f-006 languages; f-008 the bucket for download files; f-013 closed public pages; f-016 contacts and leads; f-018 email; f-019 sequences; f-026 the Privacy Policy; f-027 and f-028 the pages; f-048 the front desk.

## Links

- **Governs:** [[[default:shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation]]](C:/dev/project-library-global/shared-features/shared-f-020/decisions/adr-lead-capture-simultaneous-creation.md) (a lead and contact made together).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the website code step); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (Settings, Channels tab); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (languages); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the bucket for download files); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limiting of spam); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (closed public pages); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts and leads); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (confirmation and download emails); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (sequences); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (the Privacy Policy); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (website pages holding forms); [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md) (landing pages holding forms); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (the front desk); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (the lead_captured event); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (the chat bubble on the same code line).
- **Tested by:** [[[default:shared-features/shared-f-020/tests]]](C:/dev/project-library-global/shared-features/shared-f-020/tests.md).
- **Topics:** contacts; website pages; marketing.
