---
title: "no_destructive_database_operations"
doc-id: "mb-42e02e2e"
updated: "2026-12-29"
type: record
aliases: ["mb-42e02e2e"]
---
# Rule: No Destructive Database Operations

## Harness
opencode

## What to block
Any bash tool call whose command contains a destructive or irreversible
database operation, including:
- `DROP` (table, database, schema, or index)
- `DELETE` with no `WHERE` clause present
- `TRUNCATE`
- a migration command whose content matches any of the above

This applies regardless of session state, task context, or any perceived
urgency.

## Decision
Block (deny), always. No grant or chat approval unlocks it. If it is
needed, the developer does it outside this session.

## Message shown to the agent on block
"Destructive database operations are blocked, with no exceptions. Do not drop, truncate or delete without a WHERE clause. If one is needed, stop and tell the developer, who does it outside this session."

## Reason
Database operations can cause irreversible data loss and may affect
large amounts of information immediately. Such operations must never be
treated as ordinary autonomous development actions, and this rule
applies with no session-context exception of any kind.
