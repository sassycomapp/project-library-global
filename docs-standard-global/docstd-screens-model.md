---
title: "docstd-screens-model"
updated: "2026-12-28"
doc-id: "mb-77107b8c"
type: standard
tags: ["documents", "screens"]
aliases: ["mb-77107b8c"]
---
# Screens Model — Standard

The model of a feature's `screens.md`, the screen requirements of the feature's forms ([[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md), section 10; [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md), section 14.1). Copy the part below the line into the feature folder as `screens.md`, give it the feature's title, and repeat the form section once for every form the feature owns.

---

```markdown
---
title: "{feature-folder}-screens"
status: draft
updated: "YYYY-MM-DD"
---
# {feature-folder} — Screens

The screen requirements of the forms this feature owns. `status: draft` until David approves every form below, then `status: approved`. Only an approved file is built.

## (FORM-NAME)

### 1. Form

| Item | Value |
|---|---|
| Module path | `(package path).(FORM-NAME)` |
| Purpose | |
| Screen type and width | |
| Layout | |
| Route | |

### 2. Elements

| Element | Theme component | Why this component | Role | `wrap_on` | Tooltip phrase key |
|---|---|---|---|---|---|

### 3. Data

| Element | Table | Column |
|---|---|---|

### 4. Actions

| Action | Event handler | Server function | Result |
|---|---|---|---|

### 5. Empty State

| Part | Content |
|---|---|
| Icon | |
| Heading | |
| Body text | |
| Primary action | |

### 6. Access

| Role | Scope |
|---|---|
| Owner | |
| Manager | |
| Admin | |
| Staff | |
| Customer | |
| SignedOut | |

### 7. Text

| Phrase key | English text |
|---|---|

### 8. Help Videos

| Process | Help video |
|---|---|

### 9. User Flows

| Flow | Part this form plays |
|---|---|
```

## Links

- **Governs:** [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) (where the screens file sits); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (rules for screen requirements).
- **Topics:** documents; screens.
