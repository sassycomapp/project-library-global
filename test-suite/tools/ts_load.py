#!/usr/bin/env python3
"""Mybizz test suite: a realistic load of signed-in browser sessions on one app.

Opens a set number of signed-in Chromium sessions, runs the app's critical flows
in every session for a set time, and writes response times and errors as JUnit
XML. It runs only against the test client instance named in tests/ts-config.yaml
(signin_addresses.test_client) or the local runtime. It refuses every other
address, the hosted App 1 included: Anvil's hosted service is never loaded.

The memory use and database connections of the instance are read in Mgmt.

Usage (WSL, always through ts_local.sh, outside Claude Code's sandbox):
    bash ts_local.sh APP_FOLDER run ts_load.py --url URL --sessions N --minutes M \\
        --junit OUT.xml [--flows tests/load_flows.py]

The TEST_ users of the flows' roles exist before the run: on the local runtime
`ts_signin.py make ROLE...`, on the test client instance `ts_signin.py invite`.
Each session signs in by itself, and its saved session is deleted afterwards.

The flows file is Python, one entry for each critical flow of the app:

    async def bookings(page, url):
        await page.goto(url + "/bookings")
        await page.get_by_text("Upcoming bookings").wait_for()

    FLOWS = [{"name": "bookings", "role": "staff", "run": bookings}]

A flow fails when it raises: when what it waits for does not appear within 30
seconds, say. A script error on the page or a server answer of 500 or above
during a flow counts as an error of that flow.

Exit codes: 0 every flow ran without an error, 1 a flow failed, 2 refused.
"""
from __future__ import annotations

import argparse
import asyncio
import contextlib
import importlib.util
import io
import json
import math
import statistics
import sys
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import ts_signin  # noqa: E402  (the one home of the addresses, users and sign-in)

FLOW_SECONDS = 30
MAX_MESSAGES = 10


def clean(text: str) -> str:
    """First line of a message, with any secret removed."""
    text = (str(text).strip().splitlines() or [""])[0][:300]
    for secret in ts_signin.SECRETS:
        text = text.replace(secret, "[secret]")
    return text


def allowed_kind(url: str) -> str:
    kind = ts_signin.kind_of(url)
    if kind == "hosted":
        raise ts_signin.Refused("Anvil's hosted service is never loaded")
    return kind


def load_flows(path: Path) -> list[dict]:
    if not path.is_file():
        raise ts_signin.Failed(f"no flows file: {path}")
    spec = importlib.util.spec_from_file_location("ts_load_flows", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    flows = getattr(module, "FLOWS", None)
    if not flows:
        raise ts_signin.Failed(f"{path.name} holds no FLOWS")
    for flow in flows:
        if flow.get("role") not in ts_signin.ROLES or not flow.get("name") \
                or not asyncio.iscoroutinefunction(flow.get("run")):
            raise ts_signin.Failed("each flow needs a name, a role and an async function run")
    return flows


def sign_in_sessions(url: str, roles: list[str], sessions: int) -> list[tuple[str, list]]:
    """One signed-in session for each virtual user: its role and its cookies."""
    folder = ts_signin.private_folder(ts_signin.private_folder(ts_signin.signin_dir()) / "load")
    made = []
    for number in range(sessions):
        role = roles[number % len(roles)]
        state = folder / f"{uuid.uuid4().hex}.json"
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                ts_signin.login(role, url, str(state))
            made.append((role, json.loads(state.read_text())["cookies"]))
        finally:
            for path in (state, state.with_name(state.stem + "-cookies.json")):
                path.unlink(missing_ok=True)
        print(f"signed in {number + 1} of {sessions}", flush=True)
    return made


def playwright_cookies(cookies: list) -> list:
    keys = ("name", "value", "domain", "path", "expires", "httpOnly", "secure", "sameSite")
    out = []
    for cookie in cookies:
        item = {k: cookie[k] for k in keys if k in cookie}
        if item.get("expires", 0) <= 0:
            item.pop("expires", None)
        if item.get("sameSite") not in ("Strict", "Lax", "None"):
            item.pop("sameSite", None)
        out.append(item)
    return out


async def session(browser, url: str, origin: str, cookies: list, flows: list, end: float,
                  results: dict) -> None:
    context = await browser.new_context()
    context.set_default_timeout(FLOW_SECONDS * 1000)
    await context.add_cookies(playwright_cookies(cookies))
    errors: list[str] = []

    async def stay(route):
        # The session never leaves the app it was told to load.
        request = route.request
        if request.is_navigation_request() and request.frame.parent_frame is None:
            errors.append("the flow tried to leave the app's address")
            await route.abort()
        else:
            await route.continue_()

    await context.route(lambda address: ts_signin.origin_of(address) != origin, stay)
    page = await context.new_page()
    page.on("pageerror", lambda error: errors.append("script error: " + str(error)))
    page.on("response", lambda answer: errors.append(f"server answered {answer.status}")
            if answer.status >= 500 and ts_signin.origin_of(answer.url) == origin else None)
    try:
        while time.monotonic() < end:
            for flow in flows:
                if time.monotonic() >= end:
                    break
                result = results[flow["name"]]
                errors.clear()
                began = time.monotonic()
                try:
                    await asyncio.wait_for(flow["run"](page, url), FLOW_SECONDS * 3)
                except Exception as error:
                    errors.append(f"{type(error).__name__}: {error}")
                result["times"].append(time.monotonic() - began)
                if errors:
                    result["errors"] += 1
                    for message in map(clean, errors):
                        if message not in result["messages"] and len(result["messages"]) < MAX_MESSAGES:
                            result["messages"].append(message)
    finally:
        await context.close()


async def run_load(url: str, users: list, flows: list, minutes: float) -> dict:
    from playwright.async_api import async_playwright
    origin = ts_signin.origin_of(url)
    results = {f["name"]: {"times": [], "errors": 0, "messages": []} for f in flows}
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        try:
            end = time.monotonic() + minutes * 60
            await asyncio.gather(*(
                session(browser, url, origin, cookies,
                        [f for f in flows if f["role"] == role], end, results)
                for role, cookies in users))
        finally:
            await browser.close()
    return results


def figures(times: list) -> dict:
    ordered = sorted(times)
    return {"runs": len(ordered), "median": statistics.median(ordered),
            "p95": ordered[max(0, math.ceil(0.95 * len(ordered)) - 1)], "max": ordered[-1]}


def write_junit(path: Path, results: dict, about: str, elapsed: float) -> int:
    suite = ET.Element("testsuite", name="ts_load", tests=str(len(results)), errors="0",
                       skipped="0", time=f"{elapsed:.2f}")
    failed = 0
    for name, result in results.items():
        case = ET.SubElement(suite, "testcase", classname="ts_load", name=name)
        if result["times"]:
            f = figures(result["times"])
            case.set("time", f"{f['p95']:.3f}")
            line = (f"runs {f['runs']}, errors {result['errors']}, seconds: median "
                    f"{f['median']:.2f}, 95th percentile {f['p95']:.2f}, longest {f['max']:.2f}")
        else:
            line = "the flow never ran"
        print(f"{name}: {line}")
        ET.SubElement(case, "system-out").text = f"{about}\n{line}"
        if result["errors"] or not result["times"]:
            failed += 1
            failure = ET.SubElement(case, "failure", message=line)
            failure.text = "\n".join(result["messages"])
            for message in result["messages"]:
                print(f"    {message}")
    suite.set("failures", str(failed))
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(suite).write(path, encoding="utf-8", xml_declaration=True)
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(prog="ts_load.py", description=__doc__.splitlines()[0])
    parser.add_argument("--url", required=True)
    parser.add_argument("--sessions", type=int, required=True)
    parser.add_argument("--minutes", type=float, required=True)
    parser.add_argument("--junit", required=True)
    parser.add_argument("--flows", default="tests/load_flows.py")
    options = parser.parse_args()
    url = options.url.rstrip("/")
    try:
        kind = allowed_kind(url)                    # before anything is opened or read
        if options.sessions < 1 or options.minutes <= 0:
            raise ts_signin.Refused("--sessions and --minutes must be above zero")
        flows = load_flows((ts_signin.app_dir() / options.flows).resolve())
        roles = list(dict.fromkeys(f["role"] for f in flows))
        if options.sessions < len(roles):
            raise ts_signin.Refused(f"the flows have {len(roles)} roles; --sessions is too low")
        users = sign_in_sessions(url, roles, options.sessions)
        began = time.monotonic()
        results = asyncio.run(run_load(url, users, flows, options.minutes))
        about = (f"address: {'local runtime' if kind == 'local' else 'test client instance'}; "
                 f"sessions {options.sessions}; minutes {options.minutes:g}")
        print(about)
        return write_junit(Path(options.junit).resolve(), results, about, time.monotonic() - began)
    except ts_signin.Refused as refusal:
        ts_signin.say(f"refused: {refusal}", sys.stderr)
        return 2
    except ts_signin.Failed as failure:
        ts_signin.say(f"failed: {failure}", sys.stderr)
        return 1
    except Exception as error:          # a trace could show a secret, so none is printed
        ts_signin.say(f"failed: {type(error).__name__}: {clean(error)}", sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
