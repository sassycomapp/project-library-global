---
title: "shared-f-011-tests"
updated: "2026-12-28"
doc-id: "mb-557da2c3"
type: test
tags: ["testing", "hosting"]
aliases: ["mb-557da2c3"]
---
# shared-f-011 — Acceptance tests

Shared by every product that uses f-011. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-011-AT-01 | Two client instances on one server | Connect with the first client's database user to the second client's database; read the second container's files from the first | Both are refused | 1 | SC |
| f-011-AT-02 | A new release | Run the release | The test client instance, then 10%, then every client instance runs the new image by digest; a failed health check rolls every moved instance back | 2 | DM |
| f-011-AT-03 | The runner | Call a function outside Hosting section 7, and a function with an argument that fails its check | Both are refused; no command runs | 3 | SC |
| f-011-AT-04 | A container at 81% of 1 GiB | The server report arrives | The container is raised to 2 GiB, the developer is messaged, the resize is in Mgmt's audit record | 4 | IN |
| f-011-AT-05 | A 2 GiB container at 81% | The server report arrives | No raise; the developer is messaged | 4 | IN |
| f-011-AT-06 | A client database user | Open a fourth connection; run a 61-second query | The connection is refused; the query is cancelled | 5 | SC |
| f-011-AT-07 | Any page and any endpoint | Read the response headers | Every header of Hosting section 3 is present with its value; a client domain's HSTS has no `includeSubDomains` | 6 | SC |
| f-011-AT-08 | The test client instance's server | Run **Rebuild server** | Every container runs again on the new server, with its settings, and no data is lost | 7 | DM |
| f-011-AT-09 | A Mybizz-FDA client | Ask for the Enterprise plan | It is not offered | 8 | BR |
| f-011-AT-10 | An Enterprise client | Read its container and database user | The container has the Enterprise memory, the user the Enterprise connection limit; no other client is on the server | 9 | BR |
| f-011-AT-11 | A release day | Run the release | The Enterprise client instance runs the same image as every other instance of its product that day | 9 | DM |
| f-011-AT-12 | A test copy after `refresh_test_copy` | Search its database | Settings, catalogue and their files are present; no customer, no Vault entry, no live payment key; the test copy holds no key to the client's bucket | 10 | SC |
| f-011-AT-13 | A test copy | Send a campaign to every contact and take a payment | Only team members receive email; the payment runs in the provider's test mode; the banner shows | 10 | BR |
| f-011-AT-14 | A standard client on a shared server | Start the Enterprise plan, then end it with the subscription continuing | The instance moves onto its own server and back, keeping its address and data; the dedicated server and test copy are removed | 11 | DM |
| f-011-AT-15 | The test-copy banner | Open it in each of the five languages | The banner is in that language | — | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-011/specification]]](C:/dev/project-library-global/shared-features/shared-f-011/specification.md).
- **Topics:** testing; hosting.
