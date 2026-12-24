from ed import *
A=SF+'f-012/decisions/adr-mybizz-management-visibility.md'
apply([
(A,'**Receive events** — background task errors','**Receive events** — payment failures (from Paddle, never from the client instance), background task errors'),
(A,'**Used for:** Event push — background task errors','**Used for:** Event push (payment failures are not pushed: they reach mb-5-mgmt from Paddle) — background task errors'),
(SF+'f-018/schema.md','| `reason` | string | `bounce` / `complaint` |\n| `created_at` | datetime | |\n','| `reason` | string | `bounce` / `complaint` |\n| `created_at` | datetime | |\n| `updated_at` | datetime | When the row was last changed |\n'),
])
