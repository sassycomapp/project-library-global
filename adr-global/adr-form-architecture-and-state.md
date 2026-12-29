---
title: "adr-form-architecture-and-state"
doc-id: "mb-4549f271"
updated: "2026-12-28"
type: decision
tags: ["screens"]
aliases: ["mb-4549f271"]
---
# `form-architecture-and-state` ADR — Form Architecture and State Management

**Status:** Approved  

---

## Context

The admin and customer portal of every Mybizz application uses Anvil's form-based UI model. Navigation uses lambda click handlers with `open_form()` ([[[default:adr-global/adr-navigation-lambda-link-open-form|Navigation Lambda/Link/open_form]]](C:/dev/project-library-global/adr-global/adr-navigation-lambda-link-open-form.md) ADR). Each `open_form()` call instantiates a fresh form — state does not carry across automatically.

Three problems must be solved:

1. **Form architecture** — How are forms composed and navigated?
2. **State management** — How does data flow between forms?
3. **Booking flow latency** — The multi-step booking flow (service → practitioner → date/time → meeting type → intake → payment → confirmation) has multiple server round-trips. How is sluggish UX avoided?

---

## Decision

### Form Architecture: Theme Layouts

Each page form sits on a layout form built on a theme layout, and navigation follows the navigation record named above.

**Back-button behavior:** Handled by the Anvil Routing dependency for public pages. In the admin and customer portal the browser's back button is limited; this is acceptable for V1.

### State Management: globals.py Module

A `globals.py` client module holds shared state across forms. When a form needs to pass data to the next form, it writes to `globals.py`. The next form reads from `globals.py` on load.

**Pattern:**

```python
# globals.py
current_contact = None
current_booking = None
booking_flow_state = {}
```

```python
# In a form's navigation handler:
import globals
globals.current_contact = selected_contact
open_form(ContactDetailForm())  # the imported form class

# In contact_detail form's __init__:
import globals
self.contact = globals.current_contact
```

**Trade-offs acknowledged:**
- `globals.py` is a flat module, not a structured store — it can become messy at scale
- State is global to the client session — no scoping or cleanup mechanism

`globals.py` is sufficient while the shared state items stay few (for example the current contact, a flow's state, the current notification). When they grow beyond that, a structured state service replaces it, by ADR.

### Booking Flow Latency: Batched Server Calls

The booking flow has 6+ steps, each potentially requiring a server call. To avoid sluggish UX:

1. **Pre-load data where possible** — Load practitioner availability, service details, and intake form templates in fewer, larger server calls
2. **Batch related operations** — Combine "get available times" + "get practitioner details" into a single server call
3. **Use client-side caching** — Cache server responses in `globals.py` or form-level state for the duration of the booking flow
4. **Defer non-critical operations** — Payment processing happens at the end; confirmation email is sent after the flow completes
5. **Background task for post-booking work** — Calendar event creation, reminder scheduling, and campaign enrollment happen asynchronously after confirmation

**Target:** No more than 3 server round-trips in the core booking path (service selection → confirmation).

---

## Alternatives Considered

### Form Architecture Alternatives

| Alternative | Reason rejected |
|---|---|
| Single form with toggle visibility | Form becomes bloated; hard to maintain |

### State Management Alternatives

| Alternative | Reason rejected |
|---|---|
| URL parameters | Exposes state in URL; not suitable for sensitive data |
| Anvil Storage | Persistent across sessions; not suitable for transient flow state |
| Server-side session state | Requires server call to read; adds latency |

---

## Consequences

- ✅ Simple state sharing between forms via globals.py
- ✅ Booking flow designed for minimum latency from the start
- ⚠️ Back-button behavior in the admin portal is limited
- ⚠️ globals.py can become messy if shared state items grow

---

## Related Documents

| Document | Relationship |
|---|---|
| [[[default:adr-global/adr-navigation-lambda-link-open-form\|Navigation Lambda/Link/open_form]]](C:/dev/project-library-global/adr-global/adr-navigation-lambda-link-open-form.md) | Navigation pattern that form architecture builds on |
| [[[default:adr-global/adr-client-instance-architecture\|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) | Forms live in client instances; server calls resolve to master_template |
| [[[default:adr-global/adr-anvil-platform-constraints\|Anvil Platform Constraints and Design Boundaries]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) | Server call latency constraint driving batch design |
| [[[default:adr-global/adr-data-access-patterns\|Data Access Patterns and Query Limitations]]](C:/dev/project-library-global/adr-global/adr-data-access-patterns.md) | Data access patterns used in form data loading |
| [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) | Section 3: Three-Tier Module Pattern |

## Links

- **Governs:** [[[default:adr-global/adr-navigation-lambda-link-open-form]]](C:/dev/project-library-global/adr-global/adr-navigation-lambda-link-open-form.md) (the navigation pattern); [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (where forms live); [[[default:adr-global/adr-anvil-platform-constraints]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) (server call latency); [[[default:adr-global/adr-data-access-patterns]]](C:/dev/project-library-global/adr-global/adr-data-access-patterns.md) (loading form data); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (the three-tier module pattern).
- **Uses:** [[[default:anvil-docs/client/forms/layouts/_index]]](C:/dev/project-library-global/anvil-docs/client/forms/layouts/_index.md) (theme layouts); [[[default:anvil-docs/components/material-3/layouts]]](C:/dev/project-library-global/anvil-docs/components/material-3/layouts.md) (the theme's two layouts); [[[default:anvil-docs/client/client-code/modules]]](C:/dev/project-library-global/anvil-docs/client/client-code/modules.md) (the globals module); [[[default:anvil-docs/client/navigation/routing/_index]]](C:/dev/project-library-global/anvil-docs/client/navigation/routing/_index.md) (routing for public pages); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (work after a booking).
- **Topics:** screens.
