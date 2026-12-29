---
title: "ts-method"
updated: "2026-12-28"
doc-id: "mb-2fad9223"
type: test
tags: ["testing"]
aliases: ["mb-2fad9223"]
---
# Test Suite — Method

## What the test suite is

The test suite is how Mybizz proves that every application it builds on Anvil is secure, works fully, keeps its data intact and obeys Mybizz's own rules. It is sized for one developer building on Anvil, with each client instance in its own container with its own database, and it produces the evidence a business customer's security questionnaire asks for: SOC 2 Type II readiness, an independent penetration test (SC-16), PCI DSS SAQ A and UK GDPR documentation.

The suite is held once, in `project-library-global\test-suite\`, and serves every Mybizz application. Every PDLF step names the tests it runs in its own test specification, `{step}-test-spec.md`.

| File | What it holds |
|---|---|
| `ts-method.md` (this file) | How testing is done |
| [[[default:test-suite/ts-asvs-l3-register]]](C:/dev/project-library-global/test-suite/ts-asvs-l3-register.md) | Every ASVS Level 3 requirement, where it applies, and the exceptions |
| [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) | Every test, with its ID |
| [[[default:test-suite/ts-conformance-checks]]](C:/dev/project-library-global/test-suite/ts-conformance-checks.md) | Every binding Mybizz rule, with the tests that prove it |
| [[[default:test-suite/ts-rule-soundness-register]]](C:/dev/project-library-global/test-suite/ts-rule-soundness-register.md) | Rules found contradictory or out of date, and the fix the tests apply |
| `tools\ts_scan.py` | The scanner: automatic checks of Mybizz's rules over an Anvil app folder |
| `tools\ts_report.py` | Produces a receipt's test counts from saved evidence, and checks a receipt against it |
| `tools\ts_local.sh` | Writes an app's `.env`, starts and stops its local runtime or a release image, and runs test commands with `.env` loaded |
| `tools\ts_signin.py` | Makes and removes the `TEST_` users and signs them in, without showing a key, password or code |
| `tools\ts_load.py` | Loads the test client instance or the local runtime with signed-in browser sessions |
| `tools\ses_standin.py` | The local stand-in for the SES API, which `ts_local.sh` starts and which delivers into the mail catcher |
| `templates\` | `conftest.py`, `pytest.ini`, `ts-config.yaml` and `test_pr09_environment.py`, copied into each app that holds code at Step 11, with the theme's `docs/component-inventory.yaml` copied beside them; `access-matrix.yaml`, copied into the project library at Step 15 as `docs-local\design\{app-run}\access-matrix.yaml` |

## 1. The security target

Every application is **designed and reviewed against OWASP ASVS 5.0 Level 2 principles**, meets every further Level 3 requirement that costs no money and does not make sign-in harder, and applies the sign-in checks on time, place and device (ASVS 8.1.3, 8.1.4, 8.2.4) to payment, administration, financial-record and high-value transaction paths. Each Level 3 requirement, where it applies and every exception are recorded in [[[default:test-suite/ts-asvs-l3-register]]](C:/dev/project-library-global/test-suite/ts-asvs-l3-register.md).

In public, Mybizz states the target in exactly these words: "designed and reviewed against OWASP ASVS 5.0 Level 2 principles, with added Level 3 controls". Mybizz never claims to be "ASVS certified", because ASVS has no certification.

| Level 3 control | What it means here | Tests |
|---|---|---|
| Phishing-resistant sign-in for owners | Every user signs in with a second factor; the Owner of a client instance uses only a hardware key or the device's own passkey (FIDO2) | SC-02 |
| Detailed audit trail | Price changes, refunds, role changes, exports, payment actions, gateway changes and Vault access each record who, what, when, before and after | SC-12 |
| Separate planes | Customers, the client's staff and Mybizz's own administration (Mgmt) cannot reach each other's functions | SC-08 |
| Independent testing | A threat model at Step 15; an independent penetration test, ordered when income covers its price and before any enterprise sale, then every year | DC-06, SC-16, SC-17 |
| Secure development controls | Code review gate, static analysis (SAST), dynamic testing of the running app (DAST), dependency scanning, developer approval of every release | SC-15, ST-13, SC-18, RL-01 |
| Fresh second factor for high-value actions | Vault, refunds above the set limit, role changes, exports, gateway and price changes | SC-03 |

Shoppers buy as guests, without an account. Anvil can require a second factor only for every account in an app, so every account holder (staff, Owner, Mybizz) has one, and shoppers never need one.

## 2. Rules

1. **Every step is tested.** A step ends only when the tests in its test specification pass.
2. **Proof, not claims.** A test counts only when its raw output is saved. Receipt counts are produced from that output by `ts_report.py`, never written by hand.
3. **Test the real code.** A test loads the module it tests; it never holds a copy of it.
4. **Business rules live in pure modules,** with no Anvil imports, no data access and no side effects, so they can be tested on their own. Server modules are thin wrappers around them: the server module handles access and storage, the pure module the business rule.
5. **Attacks are attempted, not reasoned about.** Each security control is proven by trying the attack it stops.
6. **No test is ever made easier to pass.** The code is fixed. A test that is strengthened, merged or removed as a duplicate is listed on the gate block, and the developer's yes at that gate is the recorded approval.
7. **Nothing test-only in the application.** Tests reach the app from outside, through Uplink connections and a browser.
8. **A failure is corrected before the reviews and collected after them.** At Steps 35, 35A and 40B a failure is corrected at once, its cause found first, and recorded as resolved. From Step 36 on, a finding is recorded and waits; all are fixed together in one fix round at Step 39, which is part of that step.
9. **Tests are permanent.** The whole suite runs before every release. Every fault found later gets a test before it is fixed.
10. **Levels run in order.** For a feature, Level 2 starts only after Level 1 passes, and Level 3 only after Level 2 passes, so each level tests what the one before has proven.

## 3. Levels and places

| Level | What it proves | Where it runs |
|---|---|---|
| D — Documents | Plans and designs are complete, consistent and testable | The project library |
| 0 — Static | The code and schema obey the rules before they run | The local code folder |
| 1 — Logic | Business rules are right | Local Python (pytest) |
| 2 — Integration | Server code, data, access, services and endpoints work together, securely | The local Anvil runtime; hosted App 1 for hosted services |
| 3 — Browser | Features work for real users | Hosted App 1 |
| 4 — Release | The release works for every client and can be undone | App 2, App 3, the test client and every client instance |

**The local runtime.** App 1 has one database, and Mybizz uses no test environment. Integration tests therefore run first on the Anvil App Server in WSL, started on an empty database each run. Nothing live is touched, and attacks can be tried freely.

`tools\ts_local.sh` is the one way the local runtime is handled:

- `bash ts_local.sh APP_FOLDER init` writes the app's `.env` with new random local keys and a test password. The developer runs it, because no agent reads or writes `.env`. It never overwrites an existing `.env`. This and `init-hosted` below are the only commands of this script the developer runs.
- `bash ts_local.sh APP_FOLDER start` starts the mail catcher on port 8025, the local stand-in for the SES API on port 8026 and the App Server for the app on `http://localhost:3030`, on a new empty database, with the keys from `.env`.
- `bash ts_local.sh APP_FOLDER run COMMAND` runs a test command in the app folder with `.env` loaded, so a test reads its keys without anyone seeing them.
- `bash ts_local.sh APP_FOLDER stop` stops them all.

The agent starts and stops the runtime itself. Claude Code's sandbox blocks the built-in database, so `ts_local.sh`, written with its full path, runs outside the sandbox; its test actions need no approval of their own.

**The browser.** `bash ts_local.sh APP_FOLDER browse COMMAND` is the one way the agent calls GStack's `browse`. It keeps one browser for each app, with the sessions `ts_signin.py login` saved, and refuses to import a person's own sign-ins. Wherever a skill or step writes `$B` or `browse`, this is the form meant. App 3 holds no code and no `tests` folder; it is scanned with `python3 ts_scan.py APP3_FOLDER --role app3 --config APP1_FOLDER/tests/ts-config.yaml`.

**The release image.** The suite also runs on a release image, on this computer, before any image is published (test PR-08). Docker runs outside Claude Code's sandbox.

| Command | What it does |
|---|---|
| `bash ts_local.sh APP_FOLDER image-start IMAGE@sha256:DIGEST` | Starts the image with a throw-away PostgreSQL 18 database in a second container, the settings made from `.env` and the mail and SES stand-ins, at `http://localhost:3030`, with a client container's memory limit of 1 GiB |
| `bash ts_local.sh APP_FOLDER image-stop` | Stops both containers and deletes the database |

`IMAGE` is a registry name with its digest. An image that was never published has no registry digest and is named by its image ID alone, `sha256:...`. A tag is refused. `run` works as with the runtime, so the whole suite runs on the image with no change to any test. An image can be run this way when it starts with no argument, reads the App Server settings from `/anvil-settings/config.yaml`, and names its app and dependencies itself.

**Signing in.** Every command is `bash ts_local.sh APP_FOLDER run ts_signin.py ...`; `make owner`, `login` and `invite` start a hidden browser, so they run outside the sandbox.

| Command | What it does |
|---|---|
| `make ROLE...` | One `TEST_` user for each role (owner, manager, admin, staff, customer), with its second factor |
| `login ROLE --url URL [--state FILE]` | Signs the user in, saves the session and prints the `browse` commands that load it |
| `invite ROLE --url URL [--email ADDRESS]` | Accepts a `TEST_` invitation: locally from the mail catcher; on the test client instance the developer runs it in a terminal and pastes the link |
| `remove` | Removes every `TEST_` user of the app the keys are for, and every saved session |
| `check` | Exit code 1 while any `TEST_` user remains |

The exit code is 0 when done, 1 when it failed and 2 when refused. The tool opens only the local runtime and the addresses in `tests\ts-config.yaml`, block `signin_addresses`. A session ends after 30 idle minutes; `login` again then. `browse` loads a local session with `goto`, `cookie-import` and `goto`, because its `state load` drops every `localhost` cookie; it loads any other session with `state load`. `start` and `image-start` empty the runtime folder, which holds the saved users, so `remove` runs first while hosted `TEST_` users exist.

**Keys of hosted App 1.** They are kept apart from the local keys, in `~/.mybizz-test-secrets/{app folder}.hosted.env`, readable by the developer's user only and outside every repository.

- `bash ts_local.sh APP_FOLDER init-hosted`: the developer runs it in a terminal. It asks for the Uplink key and the client Uplink key of hosted App 1 without showing them, adds a new test password and writes the file. It never overwrites the file, and refuses without a terminal.
- `bash ts_local.sh APP_FOLDER run-hosted ts_signin.py ...`: loads that file in place of `.env`. It runs `ts_signin.py` and nothing else.

**Browsers.** Every flow is tested in Chrome, with `browse` and `/qa-only`. Public pages and checkout are also tested in Firefox and in WebKit, the engine of Safari, with Playwright: tests in `tests\browser\` use its `page` fixture, and run as `bash ts_local.sh APP_FOLDER run pytest tests/browser --browser firefox --browser webkit --base-url URL --junitxml=OUT.xml`, outside the sandbox. `URL` is the local runtime or the release image, or hosted App 1 where the step tests there; such a test reads and submits nothing that changes data on a hosted service.

**Load.** `bash ts_local.sh APP_FOLDER run ts_load.py --url URL --sessions N --minutes M --junit OUT.xml`, outside the sandbox, signs in `N` browser sessions, runs the flows of `tests\load_flows.py` in each for `M` minutes, and writes for each flow its runs, errors and response times. The `TEST_` users of the flows' roles exist first. `URL` is the test client instance or the local runtime; every other address is refused. A flow fails on any error; memory and database connections are read in Mgmt, and the figures of [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) decide the pass. The flows file names each critical flow:

```python
async def bookings(page, url):
    await page.goto(url + "/bookings")
    await page.get_by_text("Upcoming bookings").wait_for()

FLOWS = [{"name": "bookings", "role": "staff", "run": bookings}]
```

The app's Users service must be switched on before the runtime can sign in a `TEST_` user. The local keys open only the local runtime.

**Hosted App 1.** Only what needs Anvil's hosted service is tested there: sign-up and reset emails, real webhooks from gateways in test mode, scheduled tasks, headers and certificates. Every test value starts with `TEST_` and is removed afterwards. Attacks and load tests are never aimed at Anvil's hosted service.

**Mgmt after launch.** Mgmt is one app with one database. Once the gate `production-released` has passed for the run `mgmt`, everything Steps 35, 36, 38, 39 and 41 do on hosted App 1 is done for Mgmt on the local runtime: the whole app in the browser at `http://localhost:3030`, on an empty database, with simulated suppliers and a simulated runner. The developer tries the feature there too, and the agent starts the runtime for him. Hosted Mgmt gets only what Step 44 and Step 45 do: the developer publishes, then the release is watched, and a smoke test reads and changes nothing. A commit to `master` does not reach the live Mgmt, because Anvil serves the version published at Step 44; Step 44's instructions set Mgmt's environment to a published version, not to `master`. Tables take additions only; an added table or column does not disturb the version that is live. At Mgmt's first build, before that gate, hosted Mgmt is not live and is tested as App 1 is.

**Two connections.** A server connection sets up and inspects data. A client connection, signed in as a test user of a role, acts exactly like a browser and is the only way access rules are proven. Each connection reads its key from `.env`, disconnects when its operation ends, and is reopened after the runtime is restarted whenever the app was changed in the Anvil editor.

**Hosted limits.** At most five hosted emails per run. Volume tests run locally. Hosted concurrency tests use at most 20 parallel calls.

## 4. How tests are written

- One test file per module; one behaviour per test; names say what is tested.
- Each function is tested with valid input, its boundaries, empty and odd input, hostile input (the corpus in `conftest.py`) and, at Level 2, every role that must be refused.
- Time is passed in as an input, so tests can set it. Money is whole cents.
- Access tests are generated from the application's `access-matrix.yaml`.
- Every outside service (gateways, email, storage, AI, Mgmt) sits behind one small module, so tests can replace it locally.
- Tests live in each app repository in `tests\logic\`, `tests\integration\` and `tests\security\`. Secrets come only from `.env`, which is never committed.

## 5. Evidence and findings

- Evidence goes to `{slug}-project-library\pdlf-outputs\{step}\`: JUnit XML from pytest and the scanner, tool reports, review files and browser reports.
- A test whose tool writes no JUnit XML (the document tests at Level D, the process tests, `anvil --json validate`, gitleaks) has its result recorded by the agent in the step's checks file, `{slug}-{step}-{run}-checks.xml`: JUnit XML with one test case per test ID, named by the ID, the evidence file named in the case's output, and a `failure` element when it fails. The tool's own output is saved beside it. Every result therefore reaches `ts_report.py`.
- Every Step Receipt carries the table `ts_report.py {output folder} --prefix {slug}-{step}-{run}-` prints, unchanged; test PR-05 checks it with `--check`.
- A failure at Steps 35, 35A or 40B is recorded as resolved once corrected. A finding from Step 36 on is recorded in the ledger's `triage_findings` with the test ID and its evidence, and waits for the fix round at Step 39.
- Severity follows [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) section 21: anything touching security, money or client data is Critical or High.
- Every fixed finding gets a permanent test that fails without the fix.
- Steps 36, 37 and 38 each write a findings file, `{slug}-{step}-{run}-findings.md`, that states every finding or, when there is none, a clean pass. A step whose findings file is missing has failed. Each file gains a section for each fix round; nothing of an earlier round is overwritten.

## 6. Gates

| Gate | The tests must show |
|---|---|
| `domain-locked` (16), `concept-locked` (21), `screens-approved` (26) | Every test of the steps before the gate passed |
| `architecture-verified` (34) | The skeleton passes every scan and implements the threat model's controls |
| `build-verified` (39) | Levels 0 to 3 pass for the feature, the whole suite still passes, every finding is decided, the developer signed off |
| `production-released` (44) | Level 4 passes on App 2, App 3 and every client instance |
| `released` (46) | Every fault that escaped has its test |

## 7. Evidence for business customers

The suite's saved evidence answers the questions a business customer asks. Nothing extra is built for it.

| Assurance | What answers it |
|---|---|
| SOC 2 Type II readiness (security, availability, confidentiality) | Change control: every release approved at its gate, with code review and test evidence (RL-01, SC-15). Access control: role tests and second factors (IN-02, SC-02). Monitoring: heartbeats and watch after release (RL-09). Backup and recovery: restore drills (RL-02). Vendor review: package and service inventory (ST-13, DC-07). Periodic reviews: the operations cadence (RL-11). Kept over time in the ledger and the evidence folders, which is what a Type II audit samples. |
| Independent penetration test, once income covers it, then yearly | SC-16 |
| PCI DSS SAQ A | Card details are taken only by the gateway; payment-page scripts are approved; amounts are set by the server; webhooks are verified (SC-10, IN-06, IN-07) |
| UK GDPR and the client's own privacy law | Data inventory and lawful basis (DC-03), data-subject rights and retention (IN-14), exit handover (RL-08), legal documents (DC-14) |

## 8. Each step's test specification

Every step has `{step}-test-spec.md` in its app-factory phase folder, in this form:

- **Proves:** one sentence.
- **Tests:** a table of catalogue test IDs, each with one line on how it applies at this step.
- **Particular to this step:** a test no other step needs, only when there is one.
- **On failure:** what happens.

Evidence is saved in the step's output folder, named `{slug}-{step}-{run}-{kind}`.

## 9. Tools

| Tool | Used for |
|---|---|
| pytest | Levels 1 and 2 |
| Anvil App Server, with Java | The local runtime |
| Anvil Uplink | Server and client connections |
| pyotp | Second-factor and Vault codes for `TEST_` users |
| aiosmtpd | The local mail catcher |
| `ts_local.sh` | Starts and stops the local runtime and the release image |
| Docker Engine, with buildx | Builds and runs the release image |
| PostgreSQL image | The throw-away database of the image mode |
| Anvil App Server image | The base of every release image |
| trivy | Scans a release image for known vulnerabilities and end-of-life software |
| cosign | Signs a release image and verifies a signature |
| Playwright, with pytest-playwright | Firefox and WebKit tests; the load tool |
| PyYAML | The scanner |
| pip-audit | Known vulnerabilities in packages |
| gitleaks | Secrets in code and git history |
| bandit | Static security analysis of Python (SAST) |
| OWASP ZAP | One dynamic scan per release (DAST), passive on hosted App 1 |
| GStack `browse`, `/qa-only`, `/cso`, `benchmark`, `canary` | Browser tests, security review, performance, release watch |

About 7.5 GB in WSL. The Python tools live in one virtual environment, `~/mybizz-test-tools/venv`, ZAP in `~/mybizz-test-tools/ZAP_2.17.0`, trivy and cosign in `~/mybizz-test-tools/bin` and Playwright's browsers in `~/mybizz-test-tools/browsers`; `ts_local.sh ... run` finds them all. Java, gitleaks, Docker and the browsers' system libraries are Ubuntu packages. Each tool is installed with the developer's approval at the version below, and never upgraded without the developer's decision.

| Tool | Approved version |
|---|---|
| Java (OpenJDK runtime, `openjdk-21-jre-headless`) | 21.0.12.1; the Anvil App Server needs Java 21 or later |
| Anvil App Server (`anvil-app-server`) | 1.18.0 |
| Anvil Uplink (`anvil-uplink`) | 0.7.0 |
| pytest | 9.1.1 |
| pyotp | 2.10.0 |
| aiosmtpd | 1.4.6 |
| PyYAML | 6.0.3 |
| pip-audit | 2.10.1 |
| bandit | 1.9.4 |
| gitleaks (Ubuntu package) | 8.16.0 |
| OWASP ZAP | 2.17.0 |
| GStack | The version installed for PDLF |
| Docker Engine (`docker.io`) and `docker-buildx` (Ubuntu packages) | 29.1.3 and 0.30.1 |
| PostgreSQL image (`postgres:18`) | `sha256:5bf055c7e002b432aea71501b03b09c53097f68e4456a87529efb48637fae579` |
| Anvil App Server image (`anvilworks/anvil-app-server:1.18.0`) | `sha256:ce64e7c6c31416d97a3b8319772aa0d23b3e01db6058125e7d7c30cab934d9ef` |
| trivy | 0.77.0; binary SHA-256 `ced1c210b96d6c27142c6d08b2abcd5a818cc3248c9d98deb23e8f93ed39ac37` |
| cosign | 3.1.7; binary SHA-256 `51c91de4d1a42872db0067b48518175e8cb08f6c1d53c21bdc8cb1c552f53afe` |
| Playwright (Python package `playwright`) | 1.66.1; wheel SHA-256 `e7914239af3b60589b8f6c19ee6fb04a9d65ee094d1be30e7e839f5e71440aa7` |
| pytest-playwright | 0.10.0; wheel SHA-256 `8314d1af726e2c15531635902ece3ee47ed83f5a75c937a7eda8686d3dae6c0d`, with `greenlet` 3.5.6, `python-slugify` 9.2.1 and `text-unidecode` 1.3 |
| Playwright browsers (Chromium headless shell, Firefox, WebKit) | 161.0.8219.4, 162.0.1 and 27.2, the builds Playwright 1.66.1 names; Playwright publishes no checksum for them |

**Scanner commands for App 3 and App 2.** App 3 holds no code and no `tests` folder; it is scanned with App 1's configuration. The second command proves that App 2 equals App 1's release tag except for `name` and `package_name`.

```bash
python3 ts_scan.py APP3_FOLDER --role app3 --config APP1_FOLDER/tests/ts-config.yaml --junit OUT.xml
python3 ts_scan.py APP1_FOLDER --compare APP2_FOLDER --tag TAG --junit OUT.xml
```

## Why it works this way

- **Level 2 with selected Level 3,** because the costliest failures are a stolen owner account, a forged payment and an unrecorded change to money, and those get the extra controls; everything else gets the standard level.
- **The local runtime first,** because App 1 has no test database, and attacks must never hit a hosted service.
- **A client connection for access tests,** because a server connection passes every access check and proves nothing.
- **Saved evidence,** because an agent can report a pass that never happened, and because that evidence, kept over time, is what a SOC 2 Type II audit and a customer's questionnaire ask for.
- **One catalogue,** because a test used at many steps must be the same test everywhere.

## Links

- **Governs:** [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (platform mechanics); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (where tests run).
- **Uses:** [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) (the tests); [[[default:test-suite/ts-conformance-checks]]](C:/dev/project-library-global/test-suite/ts-conformance-checks.md) (rules and their tests); [[[default:test-suite/ts-asvs-l3-register]]](C:/dev/project-library-global/test-suite/ts-asvs-l3-register.md) (higher level items); [[[default:test-suite/ts-rule-soundness-register]]](C:/dev/project-library-global/test-suite/ts-rule-soundness-register.md) (unsound rules); [[[default:anvil-docs/external-resources/uplink/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/uplink/quickstart.md) (the Uplink test client); [[[default:anvil-docs/deployment/on-site]]](C:/dev/project-library-global/anvil-docs/deployment/on-site.md) (the local App Server).
- **Topics:** testing.
