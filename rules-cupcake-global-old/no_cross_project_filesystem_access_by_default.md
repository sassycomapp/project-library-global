---
title: "no_cross_project_filesystem_access_by_default"
doc-id: "mb-9a9b54d6"
updated: "2026-12-29"
type: record
aliases: ["mb-9a9b54d6"]
---
# Rule: No Cross-Project Filesystem Access by Default

## Harness
opencode

## What to block
Any WRITE-type tool call (Edit, Write, MultiEdit, NotebookEdit) whose
target file path resolves outside the current project, UNLESS the target is `/tmp` (the only always-open exemption, listed
below), or the developer has issued an active permission slip (grant) for
that specific folder.

The current project is the current working directory's folder, with one
case of its own:
- An agent opened in a repository of a business — `{slug}-app{n}`,
  `{slug}-project-library` or the management app `mb-5-mgmt`, opened through its
  link `/home/dev-p/projects/{repo}` — is in that business's project. Its
  project is the whole business folder, `/mnt/c/dev/dev-{slug}/`, reached by
  its real path or by any of the business's links under
  `/home/dev-p/projects/`.

Installing an OpenCode skill — any write into `~/.config/opencode/skills/`
— needs a slip from every session, including one whose folder contains it.

Reads are never blocked by this rule: Read and Grep remain free
everywhere, in every folder.

Always-open exemption (reads and writes, no permission needed, regardless
of the current working directory) — exactly one entry:
- /tmp (scratch space)

Restricted project folders — writes blocked unless the agent's current
project IS that folder, or a permission slip is active for it:
- /mnt/c/data-mybizz-mgt
- /mnt/c/pdlf
- every business folder, /mnt/c/dev/dev-{slug}/, and every repository in it
- /home/dev-p/memory-governor

A prior approval, for a prior occasion, does not authorise a further
access to the same or a different external project.

## Decision
Block (deny) writes only, per the above. Never block a read.

## Message shown to the agent on block
"This path is outside the current project. Only the current project and /tmp are free; any other write needs a separate developer permission slip for this occasion. Do not proceed on a previous access or an assumed standing permission."

## Reason
Project boundaries limit accidental damage, information exposure, and
scope expansion — but the boundary must not stall legitimate work.
Cross-project work is legitimate but deliberate: each occasion is granted
through a slip. `/tmp` stays open as scratch space because nothing there
is authoritative. Restricted project folders protect each project's own
files: working in another project is a deliberate, developer-approved
occasion, granted through the slip mechanism. A business's
repositories form one project, because a PDLF run writes across the
project library and the app repositories of the same business; another
business stays outside it. Reads never damaged a project; they stay free.
