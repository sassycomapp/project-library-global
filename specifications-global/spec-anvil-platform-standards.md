---
title: "spec-anvil-platform-standards"
doc-id: "mb-57f2e70b"
updated: "2026-12-28"
type: specification
tags: ["PDLF", "screens", "database"]
aliases: ["mb-57f2e70b"]
---
# Anvil Platform Mechanics

**Scope:** Project-agnostic. Extracted patterns and rules — not any single project's specific
values, keys, or data.

---

## 1. Form File Structure

- Forms are folders: `<package path>/FormName/`
- Code lives in `FormName/__init__.py`
- The layout lives in `FormName/form_template.html`, an HTML form template; every form follows [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md)
- Form templates are written to the rules of Anvil's `client-forms` skill; `anvil.yaml` is changed only through Anvil's `anvil-yaml` skill or the Designer; every change is validated (`anvil --json validate`).

## 2. Server Function Pattern

Every server function should:
- Return the data itself (a row, a list of dicts, a value) and raise an exception on failure, as Anvil's `data-models` and `server-code` skills do. The global client-side error handler (section 15) logs a raised error and shows a plain translated message. A refusal for a missing sign-in, role or permission raises `not_allowed` (f-001 specification 1.5). HTTP endpoints return HTTP status codes.
- Have a docstring with Args, Returns, Raises.
- Have type hints on all public functions.
- Log via `logging.getLogger(__name__)` — never `print` in server code.
- Check authentication at entry: `user = anvil.users.get_user()`.
- Avoid bare `except:` and `except: pass` — preserve tracebacks with `raise` / `raise ... from e`.

## 3. Three-Tier Module Pattern (+ Pure Logic)

1. **Forms** — presentation only. Event handlers call methods; methods contain logic.
2. **Client Modules** — UI coordination, input validation, server-call orchestration.
3. **Server Modules** — business rules, persistence, security enforcement, external API calls.
4. **Pure Logic Modules** — zero Anvil imports, no side effects, deterministic. This is what
   makes Level 1 testing possible (see [[[default:specifications-global/spec-testing-methodology-standards|Testing Methodology Standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md)) — not a style
   preference.

## 4. Data Binding Pattern

- Set `self.item` before the form's components are initialised.
- Writeback is set in the form template, as a writeback binding (`writeback:<property>="..."`) on the property the theme's documentation marks as writeback.
- Call `refresh_data_bindings()` after modifying `self.item` in place.
- Do not use data bindings on forms that manage their own server calls directly (e.g. settings
  forms) — the two patterns conflict.

## 5. Background Tasks

- Decorator: `@anvil.server.background_task`
- No timeout limit (unlike the standard server call's ~30-second limit).
- **Threshold rule:** any operation expected to exceed roughly 75% of the server-call timeout
  (i.e. ~22 seconds against a 30-second limit) must use a background task instead of a normal
  server call.

**Plan:** Apps 1, 2, 3 and 5 run on Mybizz's Anvil Business account. Every client instance runs on the Anvil App Server, in its own container with its own database ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)). The App Server runs background tasks with no timeout and scheduled tasks; each client's limits are its container's memory and its database's share of Mybizz's database service. Email is sent through Amazon SES.

**[EXAMPLE]** For a multi-instance deployment (e.g. 100 client instances, each running
several scheduled tasks — health heartbeat, reminders, webhook processing), each instance runs in its own container, so each container's task load is checked against that container alone.
The specific instance count and task list are project data — track them in that project's
own deployment/authoritative-schema documents, not here.

## 6. Uplink — Mechanics and Safety

Full testing usage: see [[[default:specifications-global/spec-testing-methodology-standards|Testing Methodology Standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md). Platform mechanics:

```python
import anvil.server, os
anvil.server.connect(os.environ['ANVIL_UPLINK_KEY'])
try:
    result = anvil.server.call('server_function_name')
finally:
    anvil.server.disconnect()
```

- Two keys, two purposes. A **Server** Uplink key passes every access check, so it is used only to set up and inspect data. A **Client** Uplink key, signed in as a `TEST_` user of a role, behaves exactly like a browser and is the only way access rules are proven.
- **Never hardcode Uplink keys** — read them from `.env`, which is never committed.
- Always disconnect after the operation.
- Restart the Anvil server runtime after making changes in the Designer, before the next Uplink
  session — stale runtime state is a real, documented failure mode.
- Uplink-connected code can call an app's *own* already-deployed server-module functions directly
  (`anvil.server.call('function_name')`), not only functions defined in the Uplink script itself —
  this is what makes remote integration testing possible without a browser.

## 7. Releases and Environments

- Each client instance has one environment and one database. Mybizz uses no staging environment.
- App 1 is where development happens. A release is App 1's tagged release, copied into App 2 as one commit by the developer (App 2 keeps its own `name` and `package_name`), and built into the release image that every client instance runs.
- Testing before release happens on the Anvil App Server on the developer's computer, on the release image and on the test client instance, not in a staging environment.
- Rollback moves the client instances back to the previous release image — not a code revert ([[[default:specifications-global/spec-deployment|Deployment Specification]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) section 4).

## 8. Debugging Tools (Interactive, Not Autonomous)

- **Interactive Debugger**: breakpoints, call-stack inspection, works client- and server-side.
  Breakpoints only fire in the development version, never in published versions.
  Server code is debugged on the Anvil App Server on the developer's computer, which needs no paid plan.
- **Server Console / App Console**: Python REPLs for manually executing and inspecting code.
- These are tools for a human at the keyboard. There is no confirmed autonomous "runs tests and
  repairs code by itself" capability built into Anvil.works — don't assume one exists without
  direct confirmation.

## 9. Wiring

Claude Code wires forms to server functions that already exist: it fills the empty event handlers a form's spec sheet names, and changes nothing else, as [[[default:docs-platform/mo-ui-production]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) sets out. Anvil's own agent is not used.

**Vault System:** For the two-level secrets model, enforcement/masking pattern, implementation, and second-factor recovery — see [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md). This document does not duplicate that content.

## 10. RBAC and Data Access Pattern

- Every server function operating on application data carries an RBAC decorator
  (`@require_role` / `@require_permission` or equivalent).
- Role enforcement is always server-side. Client-side navigation visibility (hiding a nav link
  for a restricted role) is a UX convenience only — never the actual security boundary.
- All Data Tables are set to "No access" for client code, without exception. All data access
  goes through server functions, which enforce authentication and input
  validation that direct client access would bypass.

## 11. Rate Limiting Pattern

Enforce rate limits via a Data Table, not an in-memory counter — a Data Table survives server
restarts and works correctly across Anvil's multi-server environment; an in-memory counter does
not. Clean up expired rate-limit records on a background task schedule rather than letting the
table grow unbounded.

## 12. Shared Numeric Security Standards

These values are fixed platform defaults — the same values referenced by both a project's
canonical security document and its development policy, so they exist in exactly one place:

| Standard | Value |
|---|---|
| Passwords | f-001 ([[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md)) |
| Rate limits | [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) section 3 |
| Session inactivity timeout | f-001 ([[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md)) |
| Audit log retention | [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) |
| Background-task threshold | Any operation expected to exceed ~22 seconds (75% of Anvil's 30-second server-call timeout) |

A project may override any of these explicitly in its own canonical document, stating the
override and the reason — never silently diverge.

## 13. Data Table Access Patterns

- **Row identification:** use Anvil's built-in Row IDs (`row.get_id()`). Do not create custom
  auto-increment columns.
- **Table linking:** store Row objects directly in link columns, not integer IDs. Each client
  instance has its own isolated database — no tenant discriminator columns or tenant-filtered
  queries are needed. See [[[default:adr-global/adr-dependency-based-not-multi-tenant|Dependency-Based Architecture, Not Multi-Tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) ADR.
- **Mandatory columns:** `created_at` (datetime) and `updated_at` (datetime, if the row is
  mutable) on every table.
- **Money:** every amount is stored as a whole number of the currency's minor units, as Stripe defines them (Anvil's number column is floating-point, so decimal amounts would round wrongly), with the currency held separately.
- **Bounded queries:** never iterate over all rows of a table; always `search()` with filters, or slice the result. Data Table rows are lazy-loaded, and an unbounded iteration times out on a large table.
- **Query patterns:** `get()` for a single record (returns `None` if not found); `search()` for
  multiple records (returns a `SearchIterator`); paginate with slicing (`[:50]`); sort with
  `tables.order_by()`; avoid converting a `SearchIterator` to a list unless actually necessary.
- **Transactions:** use `@tables.in_transaction` for counter increments and any multi-step
  operation that requires atomicity.

## 14. Constants

No hardcoded URLs, API keys, or magic strings in code. Use a dedicated `constants.py` module.
Sensitive values go in the Vault (see [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md)), never in `constants.py`. The Vault holds the client's keys; the encryption key and the platform credentials are held in the instance's settings file (that specification, section 1.1) and read only by the vault service.

## 15. Global Client-Side Error Handler

Register one global handler rather than relying solely on per-call `try/except`:

```python
def global_error_handler(err):
    anvil.server.call('log_error_to_server', repr(err))
    alert(t("error.unexpected"), title=t("error.title"))

anvil.set_default_error_handling(global_error_handler)
```

## 16. File and Module Naming Conventions

| Element | Convention | Example |
|---|---|---|
| Form folders | PascalCase | `ContactListForm` |
| Package folders | lowercase; server packages `server_` | `bookings`, `server_bookings` |
| Files | lowercase_with_underscores | `contact_service.py` |
| Server modules | `{purpose}_service.py` | `booking_service.py` |
| Integration modules | `{purpose}_integration.py` | `stripe_integration.py` |
| Client modules | `{purpose}_utils.py` | `validation_utils.py` |
| Database tables | lowercase_snake | `contacts`, `bookings` |
| Link columns | `{table}_id` or singular name | `contact_id`, `service_id` |

A project's own terminology mapping (e.g. what "Client" vs "Customer" means for that business)
belongs in that project's own nomenclature document, not here — this table is the reusable
file/module naming pattern only.

## 17. Platform Constraints Checklist

Every design decision is verified against Anvil's platform boundaries. This checklist captures
the known constraints as a structured catalog with ADR back-references:

| Constraint | Description | ADR |
|---|---|---|
| Skulpt client runtime | Client-side Python is Skulpt, not CPython — no native Python libraries | anvil-platform-constraints |
| No native URL routing | Public website pages use the Anvil Routing dependency (`3PIDO5P3H4VPEMPL`); signed-in navigation uses lambda/Link/`open_form` | navigation-lambda-link-open-form |
| Lazy-loaded Data Tables | Tables load progressively; no eager bulk queries | data-access-patterns |
| Server call latency | Every `anvil.server.call()` is a network round-trip of 100–500 ms; user-facing flows keep calls few and batch where possible | form-architecture-and-state |
| No WebSocket push | Real-time is polling, not push | real-time-and-background-tasks |
| No complex aggregations | Data Tables have no GROUP BY / aggregate query support | data-access-patterns |
| Designer-first forms | Anvil Designer work precedes code work for any given form | ui-customization-approach |

Before any design decision, run this checklist. If a decision conflicts with a constraint,
it must be justified and documented as an ADR.

## 18. Timezone Architecture Pattern

All datetimes are stored as UTC in Data Tables. The client's IANA timezone string is stored
in the business profile. All conversion to local time occurs at display time in server
functions only.

**Why server-side only:** Anvil's Skulpt client runtime cannot reliably handle timezone logic.
Server modules use `pytz` and standard Python `datetime` to convert, format, and return
localized display strings. Client code receives pre-formatted strings, never UTC datetimes
to convert.

## 19. Globals Contract Pattern

Every shared state variable in `globals.py` is documented with a standardized template:

| Field | Content |
|---|---|
| Variable name | The attribute name on `globals` |
| Type | Python type annotation |
| Set by | Which form or module sets the value |
| Read by | Which forms or modules read it |
| None behavior | What happens when the value is `None` |

**Binding rules:**
1. Every reader form uses `getattr(globals, 'var_name', None)` — never direct attribute
   access. Direct access raises `AttributeError` if the variable was never set.
2. Every `None` case has a documented recovery action (redirect to a list form or initialize
   an empty container).
3. Multi-step flow state uses a dict with explicitly documented keys, and is cleared on
   completion or cancellation.
4. The globals contract document is a living file — it is updated whenever a new shared
   variable is added or an existing one changes behavior.

## 20. Anvil-First Mandate

Every technical decision defaults to Anvil's built-in facilities. A 5-step escalation is
mandatory before any custom implementation is permitted:

1. Check Anvil's built-in components and services
2. Check Anvil documentation for native solutions
3. Check Anvil's example apps for established patterns
4. Check the Anvil community forum for community approaches
5. Only then consider a custom implementation — and document the justification

A named exception exists for components that genuinely have no Anvil equivalent (The Vault
serves as the canonical example of a justified step-5 custom component). Any exception
must cite either platform impossibility or a specific, measurable limitation of the
built-in facility.

## 21. Enforcement Severity Classification

Development policy violations are classified into four enforcement tiers with explicit
triggers and responses:

| Severity | Triggers | Response |
|---|---|---|
| **Critical** | Security issues, RBAC violations, secret-handling errors, code returning sensitive data to client | Immediate fix — do not proceed past this step |
| **High** | Policy violations, design standard breaches | Fix before moving to next task |
| **Medium** | Naming convention deviations, missing documentation | Fix before shipping (accumulate, address together) |
| **Low** | Style inconsistencies, formatting differences | Logged for improvement cycle; does not block progress |

Any violation classified as Critical or High that is found during a sanity audit (Steps 8a,
15c) blocks the gate. The gate does not pass until all Critical and High violations are
resolved.

## 22. Skulpt Runtime — Known Module Limitations

§17 flags Skulpt as a constraint; this section is the operational detail behind that flag.
Anvil's client-side Python runs on Skulpt (a Python-to-JavaScript compiler), not CPython —
not all Python 3 standard library modules behave identically.

| Area | Issue | Workaround |
|---|---|---|
| `re` module | Subtle bugs and gaps vs. CPython regex | Use server-side for complex regex |
| `json` module | Minor differences in edge cases | Use server-side for critical JSON processing |
| `datetime` | Arithmetic and timezone handling quirks | All date logic lives in server modules |
| Currency formatting | Client-side formatting unreliable | All money is formatted through `formats.py` (spec-translation section 4) |
| Number formatting | Locale-specific formatting gaps | Server-side formatting for all financial display |

**Rule of thumb:** anything touching money or dates lives in server modules only.
Client-side Skulpt handles UI logic, form handling, and display formatting that involves
no calculation.

## 23. Git Integration Constraint

Anvil's built-in Git integration is one-way friendly (Anvil ← GitHub). Branching and
merging within the Anvil IDE are awkward and error-prone.

**Rule:** all branching and merging happens in GitHub. Never merge branches within the
Anvil IDE.

## 24. Media/File Handling

`BlobMedia` stored directly in Data Tables has row size limits that aren't always
obvious — large file uploads may silently fail or degrade performance.

**Rule:** website images, order briefs and deliveries, and return photos are held in `files.file`;
digital products sold are held in the client's storage and referenced by `files.path`
(authoritative-schema, `files`).

## 25. Persistent Server Requirement

A client container restarts at every release and whenever its server restarts or is rebuilt. Every feature is designed so that a server restart loses nothing: no state is kept in module-level variables between calls, and slow start-up work is avoided or cached in Data Tables.

## 26. `app_tables` Resolution Failure

When a server module in a shared template app (the app every client instance depends on)
calls `app_tables`, Anvil resolves the tables to the *calling client instance's* Data
Tables. If that instance is corrupted, misconfigured, or missing a required table,
resolution may fail or return incomplete results.

**Required failure behavior:**
- The server function must not crash with a raw 500 error
- Show the user a generic, non-technical message ("Something went wrong. Please try again
  or contact support.")
- Log the failure with status `"unhealthy"` and the specific missing-table detail
- Report it to mb-5-mgmt through the instance's heartbeat
- Never expose internal error detail to the client user

**Prevention:**
- App 3 (`blank_client_template`) always carries the complete, current table definitions, from which each client's App Server builds its tables
- Schema migrations follow the project's own deployment SOP without exception
- A periodic health-check task should verify critical table accessibility

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (shared security patterns); [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) (app_tables resolution).
- **Uses:** [[[default:anvil-docs/client/forms/forms-as-html]]](C:/dev/project-library-global/anvil-docs/client/forms/forms-as-html.md) (form file structure); [[[default:anvil-docs/server/_index]]](C:/dev/project-library-global/anvil-docs/server/_index.md) (server functions); [[[default:anvil-docs/client/component-properties/data-bindings]]](C:/dev/project-library-global/anvil-docs/client/component-properties/data-bindings.md) (data binding); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (background tasks); [[[default:anvil-docs/external-resources/uplink/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/uplink/quickstart.md) (the Uplink); [[[default:anvil-docs/deployment/environments/_index]]](C:/dev/project-library-global/anvil-docs/deployment/environments/_index.md) (releases and environments); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (data access); [[[default:anvil-docs/data-tables/data-tables-in-code]]](C:/dev/project-library-global/anvil-docs/data-tables/data-tables-in-code.md) (table access patterns); [[[default:anvil-docs/workflows/version-control/git/_index]]](C:/dev/project-library-global/anvil-docs/workflows/version-control/git/_index.md) (Git integration); [[[default:anvil-docs/other-concepts/working-with-files/media/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/working-with-files/media/quickstart.md) (media and file handling); [[[default:anvil-docs/client/client-code/the-python-environment]]](C:/dev/project-library-global/anvil-docs/client/client-code/the-python-environment.md) (Skulpt module limits); [[[default:anvil-docs/workflows/dealing-with-timezones]]](C:/dev/project-library-global/anvil-docs/workflows/dealing-with-timezones.md) (the timezone pattern); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (screen rules); [[[default:specifications-global/spec-testing-methodology-standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) (testing rules).
- **Topics:** PDLF; screens; database.
