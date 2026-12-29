---
title: "sec-github-repository-access-control"
doc-id: "mb-a2ae334b"
updated: "2026-12-28"
type: security-rule
tags: ["security", "hosting"]
aliases: ["mb-a2ae334b"]
---
# GitHub Repository Access Control

## Applicable Threat

`master_template`, `blank_client_template` and the project's `{slug}-deploy` repository together make the release image that every client instance runs — per [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) and [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md). Unauthorized or unreviewed write access to any of them, or to the release image registry, would carry malicious or broken code to every live client instance at the next release, without any per-client review step.

## Security Requirement

Write access to `master_template`, `blank_client_template` and `{slug}-deploy` is restricted to the developer directly. The agent prepares the copy of a release for `master_template`; only the developer commits it, after approving the release, and no automated process or AI agent does. The agent writes the release's table changes into `blank_client_template`'s table definitions (Step 42), and the developer does the Resolve step in Anvil. The release image is built only by the image build workflow in `{slug}-deploy`, from a release tag, and only that workflow writes to the project's package in GitHub's container registry. Every MyBizz repository is GitHub-backed. — a local-only working tree is not an acceptable end state for either repository.

## Approved Pattern

Development happens in App 1; committing the copy of App 1's tagged release to `master_template` (Step 42) is a deliberate, manual action by the developer, per [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md)'s Update Deployment Model. Every release is staged: the test client instance, then 10% of client instances, then all.

## Prohibited Pattern

An AI agent pushing to `master_template`'s repository, committing directly to `blank_client_template`'s table definitions without the explicit review the schema-change process requires, or pushing an image to the container registry.

## Implementation Guidance

Confirm branch protection rules on the branch `master_template` publishes from block pushes by anyone but the developer, not just discourage them by convention. Confirm this is enforced by GitHub itself, not only by developer discipline.

## Verification Requirements

Attempt a push to `master_template`'s published branch with an agent's credentials; confirm it's rejected at the GitHub level, not merely against a written rule.

## Authoritative Sources

- [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) — Update Deployment Model

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (what the release image holds); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (how a release reaches instances); [[[default:anvil-docs/workflows/version-control/git/_index]]](C:/dev/project-library-global/anvil-docs/workflows/version-control/git/_index.md) (how app repositories are pushed); [[[default:anvil-docs/workflows/version-control/git/secrets-across-repos]]](C:/dev/project-library-global/anvil-docs/workflows/version-control/git/secrets-across-repos.md) (secrets in app repositories).
- **Topics:** security; hosting.
