#!/usr/bin/env python3
"""Mybizz test suite: temporary TEST_ users of one Anvil app, and their sign-in.

Tests Mybizz's own applications with accounts this tool makes and removes.
Always run through ts_local.sh, which loads the app's .env without showing it:

    bash ts_local.sh APP_FOLDER run ts_signin.py COMMAND

(give the full path of ts_signin.py; see ts-method.md section 3)

    make ROLE...                      one TEST_ user per role, with its second factor
    login ROLE --url URL [--state F]  sign the role in, save the session for `browse`
    invite ROLE --url URL [--email E] accept the app's own invitation for a TEST_ user
    remove                            remove every TEST_ user and every saved session
    check                             fail while a TEST_ user or a saved session remains

Roles: owner, manager, admin, staff, customer.

What it never does: print a password, a code, a key, a link or a session; act on
an account whose name does not start with TEST_; open an address other than the
local runtime, or one named under signin_addresses in tests/ts-config.yaml:

    signin_addresses:
      hosted_app1: "https://....anvil.app"   # empty for Mgmt once it is live
      test_client: "https://..."             # empty until Step 51 makes it

Where things are kept, all readable by this user only:
  {runtime folder}/signin/                    users and sessions; `remove` deletes it
  ~/.mybizz-test-secrets/test-client-users.json   users of test client instances

The browser is GStack's own hidden Chromium. It does not start inside Claude
Code's sandbox, so `make owner`, `login` and `invite` run outside it. An Owner's
security key is the browser's own virtual test key (Chromium's WebAuthn domain).

Exit code: 0 done, 1 failed or something remains, 2 refused or wrong use.
"""
from __future__ import annotations

import argparse
import base64
import getpass
import json
import mailbox
import os
import re
import secrets
import select
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from datetime import datetime, timezone
from email import message_from_bytes, policy
from pathlib import Path
from urllib.parse import urlsplit

ROLES = ("owner", "manager", "admin", "staff", "customer")
LOCAL = "http://localhost:3030"
UPLINKS = {"local": "ws://localhost:3030/_/uplink", "hosted": "wss://anvil.works/uplink"}
CLIENT_USERS = Path.home() / ".mybizz-test-secrets" / "test-client-users.json"
SECRETS: set[str] = set()       # every secret this run holds; say() removes them
SIGNIN_SECONDS = 120            # a busy computer is slow, not wrong
LOAD_SECONDS = 90


class Refused(Exception):
    """The request is outside what this tool may do."""


class Failed(Exception):
    """The request is allowed and did not work."""


def say(text: str, stream=None) -> None:
    for secret in sorted(SECRETS, key=len, reverse=True):
        text = text.replace(secret, "***")
    print(text, file=stream or sys.stdout, flush=True)


def keep_secret(value: str) -> str:
    if value and len(value) >= 6:
        SECRETS.add(value)
    return value


def is_test_name(email: str) -> bool:
    return (email or "").lower().startswith("test_")


# ------------------------------------------------------------ private files

def private_folder(path: Path) -> Path:
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = path.lstat()
    if path.is_symlink() or info.st_uid != os.getuid():
        raise Refused(f"{path} is not this user's own folder")
    path.chmod(0o700)
    return path


def write_private(path: Path, data) -> None:
    private_folder(path.parent)
    handle, temporary = tempfile.mkstemp(dir=path.parent)      # made as 0600
    with os.fdopen(handle, "w") as f:
        json.dump(data, f, indent=1)
    os.replace(temporary, path)


def read_json(path: Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


def app_dir() -> Path:
    return Path(os.environ.get("TS_APP_DIR") or os.getcwd()).resolve()


def signin_dir() -> Path:
    run = os.environ.get("TS_RUN_DIR")
    if not run:
        raise Refused("run this tool through ts_local.sh APP_FOLDER run")
    return Path(run) / "signin"


# ------------------------------------------------- which app, which address

def origin_of(url: str) -> str:
    parts = urlsplit(url)
    if parts.username or parts.password:
        raise Refused("an address may not hold a name or password")
    return f"{parts.scheme}://{parts.netloc}".lower()


def config() -> dict:
    import yaml
    path = app_dir() / "tests" / "ts-config.yaml"
    return (yaml.safe_load(path.read_text()) or {}) if path.exists() else {}


def addresses() -> dict:
    """origin -> kind (local, hosted, client) of every address this tool may open."""
    allowed = {LOCAL: "local"}
    named = config().get("signin_addresses") or {}
    hosted, client = named.get("hosted_app1"), named.get("test_client")
    if hosted:
        origin = origin_of(hosted)
        if not re.fullmatch(r"https://[a-z0-9-]+\.anvil\.app", origin):
            raise Refused("signin_addresses.hosted_app1 is not an https anvil.app address")
        allowed[origin] = "hosted"
    if client:
        origin = origin_of(client)
        if not origin.startswith("https://") or origin.endswith(".anvil.app"):
            raise Refused("signin_addresses.test_client is not a client instance's https address")
        allowed[origin] = "client"
    return allowed


def kind_of(url: str) -> str:
    kind = addresses().get(origin_of(url))
    if not kind:
        raise Refused("that address is not the local runtime, this app's hosted App 1 "
                      "or its test client instance")
    if kind in ("local", "hosted") and kind != target():
        raise Refused(f"the address is {kind}, but the keys in .env are for {target()}")
    return kind


def target() -> str:
    value = os.environ.get("TS_TARGET", "local")
    if value not in UPLINKS:
        raise Refused("TS_TARGET is neither local nor hosted")
    return value


def connect():
    """The server connection, to the local runtime or hosted App 1 only."""
    import anvil.server
    url = os.environ.get("TS_UPLINK_URL", UPLINKS["local"])
    if url != UPLINKS[target()]:
        raise Refused(f"TS_UPLINK_URL is not the {target()} Uplink address")
    key = keep_secret(os.environ.get("ANVIL_UPLINK_KEY", ""))
    if not key:
        raise Failed("ANVIL_UPLINK_KEY is not set; it belongs in .env")
    try:
        anvil.server.connect(key, url=url, quiet=True)
    except Exception as error:
        raise Failed(f"no server connection to the {target()} app ({type(error).__name__})") from None
    return anvil.server


# -------------------------------------------------------------- the users

def users_file(kind: str) -> Path:
    return CLIENT_USERS if kind == "client" else signin_dir() / "users.json"


def load_user(kind: str, role: str) -> dict:
    users = read_json(users_file(kind))
    user = (users.get(str(app_dir()), {}) if kind == "client" else users).get(role)
    if not user:
        raise Failed(f"no TEST_ {role} is known here; run "
                     + ("invite" if kind == "client" else "make") + " first")
    if not is_test_name(user["email"]):
        raise Refused("the stored account is not a TEST_ user")
    for name in ("password", "totp_secret"):
        keep_secret(user.get(name) or "")
    if user.get("key"):
        keep_secret(user["key"]["privateKey"])
    return user


def store_user(kind: str, role: str, user: dict) -> None:
    path = users_file(kind)
    users = read_json(path)
    (users.setdefault(str(app_dir()), {}) if kind == "client" else users)[role] = user
    write_private(path, users)


def totp_code(user: dict) -> str:
    import pyotp
    clock = pyotp.TOTP(user["totp_secret"])
    left = clock.interval - time.time() % clock.interval
    if left < 5:                                    # never type a code about to end
        time.sleep(left + 0.5)
    return keep_secret(clock.now())


def make(roles: list[str]) -> None:
    server = connect()
    from anvil.tables import app_tables
    column = os.environ.get("TS_ROLE_COLUMN", "role")
    password = keep_secret(os.environ.get("TS_TEST_PASSWORD", ""))
    if not password:
        raise Failed("TS_TEST_PASSWORD is not set; it belongs in .env")
    columns = {c["name"] for c in app_tables.users.list_columns()}
    if column not in columns:
        raise Failed(f"the users table has no {column} column")
    known = read_json(users_file("local"))
    for role in roles:
        old = known.get(role)
        if old and is_test_name(old["email"]):      # one TEST_ user a role
            row = app_tables.users.get(email=old["email"])
            if row:
                row.delete()
        email = f"test_{role}_{uuid.uuid4().hex[:8]}@test.mybizz.invalid"
        user = {"email": email, "password": password}
        if role == "owner":
            method, user["key"] = enrol_key(server, email)
        else:
            enrol = server.call("anvil.private.users.totp.generate_secret", email)
            method, user["totp_secret"] = enrol["mfa_method"], keep_secret(enrol["secret"])
        server.call("anvil.private.users.signup_with_email", email, password, mfa_method=method)
        store_user(target(), role, user)
        row = app_tables.users.get(email=email)
        values = {"enabled": True, "confirmed_email": True, column: role}
        if "account_status" in columns:
            values["account_status"] = "active"
        if "full_name" in columns:
            values["full_name"] = f"TEST_ {role}"
        row.update(**values)
        kind = "security key" if role == "owner" else "authenticator code"
        say(f"made: TEST_ {role} ({email}), second factor: {kind}")


ENROL = """async (o) => {
  const d = s => Uint8Array.from(atob(s.replace(/-/g,'+').replace(/_/g,'/')), c => c.charCodeAt(0));
  const e = b => btoa(String.fromCharCode(...new Uint8Array(b)));
  o.publicKey.challenge = d(o.publicKey.challenge);
  o.publicKey.user.id = d(o.publicKey.user.id);
  const r = await navigator.credentials.create(o);
  return {attestationObject: e(r.response.attestationObject), clientDataJSON: e(r.response.clientDataJSON)};
}"""


def enrol_key(server, email: str):
    """Enrol the browser's virtual security key, on the app's own address."""
    url = next(o for o, kind in addresses().items() if kind == target()) \
        if target() in addresses().values() else None
    if not url:
        raise Failed("signin_addresses.hosted_app1 is not set in tests/ts-config.yaml")
    options = server.call("anvil.private.users.begin_fido_attestation", email)
    with Browser() as browser:
        page = browser.page(url)
        page.add_key()
        answer = page.js(ENROL, options)
        method = server.call("anvil.private.users.validate_fido_attestation", answer)
        return method, page.read_key()


def test_rows():
    from anvil.tables import app_tables
    return [row for row in app_tables.users.search() if is_test_name(row["email"])]


def saved_files() -> list[Path]:
    folder = signin_dir()
    return [p for p in folder.rglob("*") if p.is_file()] if folder.exists() else []


def remove() -> None:
    folder = signin_dir()
    if folder.exists():
        private_folder(folder)
        for note in read_json(folder / "elsewhere.json").get("files", []):
            Path(note).unlink(missing_ok=True)      # sessions saved with --state
        shutil.rmtree(folder)
    say("removed: every saved session")
    connect()
    rows = test_rows()
    for row in rows:
        if is_test_name(row["email"]):
            row.delete()
    say(f"removed: {len(rows)} TEST_ user(s) of the {target()} app")
    check()


def check() -> None:
    files = saved_files()
    connect()
    rows = test_rows()
    say(f"check: {len(rows)} TEST_ user(s), {len(files)} saved sign-in file(s) remain")
    if rows or files:
        raise Failed("TEST_ users or saved sessions remain; run remove")


# ------------------------------------------------------------ the browser

def chromium() -> str:
    named = os.environ.get("GSTACK_CHROMIUM_PATH")
    if named:
        return named
    root = Path.home() / ".cache" / "ms-playwright"
    found = sorted(root.glob("chromium_headless_shell-*/*/chrome-headless-shell"),
                   key=lambda p: int(p.parts[-3].rsplit("-", 1)[1]))
    if not found:
        raise Failed("GStack's hidden browser is not installed")
    return str(found[-1])


class Browser:
    """GStack's hidden Chromium, driven over a private pipe: no port is opened."""

    def __enter__(self):
        self.profile = tempfile.mkdtemp(prefix="profile-", dir=private_folder(signin_dir()))
        to_read, self.out = os.pipe()
        self.inp, to_write = os.pipe()

        def wire():                                 # Chromium reads fd 3, writes fd 4
            a, b = os.dup(to_read), os.dup(to_write)
            os.dup2(a, 3)
            os.dup2(b, 4)

        self.process = subprocess.Popen(
            [chromium(), "--headless", "--remote-debugging-pipe", "--no-first-run",
             "--disable-background-networking", "--disable-sync", "--password-store=basic",
             f"--user-data-dir={self.profile}", "about:blank"],
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            env={k: v for k, v in os.environ.items() if not k.startswith(("TS_", "ANVIL_"))},
            preexec_fn=wire, close_fds=False)
        os.close(to_read)
        os.close(to_write)
        self.buffer, self.last = b"", 0
        try:
            self.send("Browser.getVersion")
        except Failed:
            self.__exit__()
            raise Failed("the hidden browser did not start; run this command outside "
                         "Claude Code's sandbox") from None
        return self

    def __exit__(self, *_):
        self.process.terminate()
        try:
            self.process.wait(10)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        for handle in (self.out, self.inp):
            os.close(handle)
        shutil.rmtree(self.profile, ignore_errors=True)

    def send(self, method: str, params: dict | None = None, session: str | None = None,
             timeout: float = 45):
        self.last += 1
        message = {"id": self.last, "method": method, "params": params or {}}
        if session:
            message["sessionId"] = session
        deadline = time.time() + timeout
        try:
            data = json.dumps(message).encode() + b"\0"
            while data:
                data = data[os.write(self.out, data):]
            while True:
                while b"\0" in self.buffer:
                    raw, self.buffer = self.buffer.split(b"\0", 1)
                    answer = json.loads(raw)
                    if answer.get("id") == self.last:
                        if "error" in answer:       # the parameters are never shown
                            raise Failed(f"browser: {method}: {answer['error'].get('message', '')}")
                        return answer["result"]
                if not select.select([self.inp], [], [], max(0, deadline - time.time()))[0]:
                    raise Failed(f"browser: {method} did not answer in time")
                chunk = os.read(self.inp, 1 << 20)
                if not chunk:
                    raise Failed("the browser stopped")
                self.buffer += chunk
        except BrokenPipeError:
            raise Failed("the browser stopped") from None

    def page(self, url: str, cookies: list | None = None) -> "Page":
        """A page in a new, empty browser context."""
        context = self.send("Target.createBrowserContext")["browserContextId"]
        if cookies:
            self.send("Storage.setCookies", {"cookies": cookies, "browserContextId": context})
        made = self.send("Target.createTarget", {"url": "about:blank", "browserContextId": context})
        session = self.send("Target.attachToTarget",
                            {"targetId": made["targetId"], "flatten": True})["sessionId"]
        page = Page(self, session, context, origin_of(url))
        page.send("Emulation.setFocusEmulationEnabled", {"enabled": True})
        page.open(url)
        return page


# Finds what a sign-in screen shows. Selectors of the app's own can be named in
# tests/ts-config.yaml under signin_form: email, password, code, submit,
# security_key, authenticator, totp_secret.
FINDERS = r"""
const own = __OWN__;
const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
  return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !e.disabled; };
const all = q => [...document.querySelectorAll(q)].filter(vis);
const words = e => { const c = e.cloneNode(true);
  c.querySelectorAll('i,svg,[class*=material-symbols],[class*=icon]').forEach(x => x.remove());
  return (c.textContent || e.value || '').trim(); };
const about = e => [e.placeholder, e.getAttribute('aria-label'), e.name, e.autocomplete,
  ...[...(e.labels || [])].map(l => l.textContent), (p => p && p.textContent.length < 80 ? p.textContent : '')
  (e.closest('[anvil-name],label') || e.parentElement)].join(' ');
const texts = () => all('input').filter(e => ['text','email','tel','number',''].includes(e.type));
const pick = (name, rest) => own[name] ? all(own[name])[0] : rest();
const find = {
  passwords: () => own.password ? all(own.password) : all('input[type=password]'),
  password: () => find.passwords()[0],
  email: () => pick('email', () => all('input[type=email],input[autocomplete=username]')[0]
    || (find.password() && texts().filter(e => find.password().compareDocumentPosition(e) & 2)[0])),
  code: () => pick('code', () => find.password() ? undefined
    : texts().find(e => e.autocomplete === 'one-time-code' || /\bcode\b|c[oó]digo|codice/i.test(about(e)))),
  buttons: () => all('button,a[role=button],input[type=submit]').filter(b => words(b)),
  security_key: () => pick('security_key', () => all('button,a').find(b =>
    /security key|hardware token|cl[eé] de s[eé]curit[eé]|sicherheitsschl[uü]ssel|llave de seguridad|chiave di sicurezza/i.test(words(b)))),
  authenticator: () => pick('authenticator', () => all('button,a').find(b =>
    /authenticator|authentification|authentifizierung|autenticaci[oó]n|autenticazione/i.test(words(b)))),
  submit: () => pick('submit', () => { const f = find.code() || find.passwords().slice(-1)[0];
    return f && (find.buttons().find(b => b.type === 'submit' && b.form && b.form === f.form)
      || find.buttons().find(b => f.compareDocumentPosition(b) & 4)); }),
  secret: () => { const e = own.totp_secret && all(own.totp_secret)[0];
    const link = document.querySelector('a[href^="otpauth:"]');
    if (link) return new URL(link.href).searchParams.get('secret');
    const source = e ? [e.value || e.textContent]
      : [...document.body.innerText.split('\n'), ...texts().map(x => x.value)];
    for (const t of source) { const m = t.replace(/[ -]/g, '').match(/(?:^|[^A-Z2-7])([A-Z2-7]{16,64})$/);
      if (m) return m[1]; } return null; },
};
"""


class Page:
    def __init__(self, browser: Browser, session: str, context: str, origin: str):
        self.browser, self.session, self.context, self.origin = browser, session, context, origin
        self.key = None

    def send(self, method: str, params: dict | None = None):
        return self.browser.send(method, params, self.session)

    def js(self, function: str, *values):
        """Run a JavaScript function in the page; only on the allowed origin."""
        call = ", ".join(json.dumps(v) for v in values)
        body = (f"(async () => {{ if (location.origin !== {json.dumps(self.origin)}) "
                f"throw new Error('other origin'); return await ({function})({call}); }})()")
        result = self.send("Runtime.evaluate",
                           {"expression": body, "awaitPromise": True, "returnByValue": True})
        if "exceptionDetails" in result:
            thrown = result["exceptionDetails"].get("exception", {})
            raise Failed("page: " + (thrown.get("description") or "error").splitlines()[0])
        return result["result"].get("value")

    def find(self, expression: str):
        own = json.dumps(config().get("signin_form") or {})
        return self.js("() => {" + FINDERS.replace("__OWN__", own) + f"return {expression}; }}")

    def open(self, url: str) -> None:
        failed = self.browser.send("Page.navigate", {"url": url}, self.session,
                                   LOAD_SECONDS).get("errorText")
        if failed:
            raise Failed(f"the address did not open ({failed})")
        deadline = time.time() + LOAD_SECONDS
        while time.time() < deadline:
            try:
                if self.js("() => document.readyState === 'complete'"):
                    return
            except Failed:
                pass                                # the page is still changing
            time.sleep(0.2)
        raise Failed("the address did not finish loading, or led to another address")

    def settled(self) -> bool:
        """Wait until the app has drawn its screen: text that stays the same for 4 seconds."""
        text, since, deadline = "", time.time(), time.time() + LOAD_SECONDS
        while time.time() < deadline:
            now = self.js("() => document.body.innerText.trim()")
            if now != text:
                text, since = now, time.time()
            if text and time.time() - since > 4:
                return True
            time.sleep(0.5)
        return False

    def shown(self) -> dict:
        return self.find("Object.fromEntries(['password','email','code','security_key',"
                         "'authenticator','submit'].map(n => [n, !!find[n]()]))")

    def type(self, name: str, text: str, index: int = 0) -> None:
        target_ = f"find.passwords()[{index}]" if name == "password" else f"find.{name}()"
        if not self.find(f"((e) => {{ if (!e) return false; e.focus(); e.select(); "
                         f"return document.activeElement === e; }})({target_})"):
            raise Failed(f"the {name} field could not be reached")
        self.send("Input.insertText", {"text": text})
        self.find(f"((e) => {{ e && e.dispatchEvent(new Event('change', {{bubbles: true}})); }})({target_})")

    def click(self, name: str) -> None:
        if not self.find(f"((e) => {{ if (!e) return false; e.click(); return true; }})(find.{name}())"):
            raise Failed(f"the screen shows no {name} button")

    def add_key(self, saved: dict | None = None) -> None:
        """The browser's virtual security key: new, or holding a saved credential."""
        self.send("WebAuthn.enable")
        self.key = self.send("WebAuthn.addVirtualAuthenticator", {"options": {
            "protocol": "ctap2", "transport": "usb", "hasResidentKey": False,
            "hasUserVerification": True, "isUserVerified": True,
            "automaticPresenceSimulation": True}})["authenticatorId"]
        if saved:
            self.send("WebAuthn.addCredential", {"authenticatorId": self.key, "credential": saved})

    def read_key(self) -> dict | None:
        found = self.send("WebAuthn.getCredentials", {"authenticatorId": self.key})["credentials"]
        if not found:
            return None
        saved = {k: found[0][k] for k in
                 ("credentialId", "isResidentCredential", "rpId", "privateKey", "signCount")
                 if k in found[0]}
        saved.setdefault("rpId", urlsplit(self.origin).hostname)
        keep_secret(saved["privateKey"])
        return saved

    def cookies(self) -> list[dict]:
        found = self.browser.send("Storage.getCookies", {"browserContextId": self.context})["cookies"]
        for cookie in found:
            keep_secret(cookie["value"])
        return [{"name": c["name"], "value": c["value"], "domain": c["domain"], "path": c["path"],
                 "expires": c["expires"] if c["expires"] > 0 else -1, "httpOnly": c["httpOnly"],
                 "secure": c["secure"], "sameSite": c.get("sameSite", "Lax")} for c in found]


# ---------------------------------------------------------------- signing in

def last_login(email: str):
    from anvil.tables import app_tables
    row = app_tables.users.get(email=email)
    return row["last_login"] if row else None


def sign_in(page: Page, role: str, user: dict, signed_in) -> None:
    """Fill the app's own sign-in form until the app says the user is signed in."""
    typed_password = typed_code = used_key = False
    quiet_since = None
    deadline = time.time() + SIGNIN_SECONDS
    while time.time() < deadline:
        shown = page.shown()
        if shown["code"] and not typed_code and typed_password:
            if role == "owner":
                raise Failed("the app asked the Owner for a code instead of the security key")
            page.type("code", totp_code(user))
            page.click("submit")
            typed_code = True
        elif shown["password"] and shown["email"] and not typed_password:
            page.type("email", user["email"])
            page.type("password", user["password"])
            page.click("submit")
            typed_password = True
        elif role == "owner" and typed_password and not used_key and shown["security_key"]:
            page.click("security_key")
            used_key = True
        if typed_password and not shown["password"] and not shown["code"] and not shown["security_key"]:
            quiet_since = quiet_since or time.time()
            if time.time() - quiet_since > 2 and signed_in():
                return
        else:
            quiet_since = None
        time.sleep(0.5)
    reached = ("the second factor" if typed_code or used_key else
               "the password" if typed_password else "no sign-in form")
    raise Failed(f"the {role} was not signed in; the sign-in reached {reached}")


def login(role: str, url: str, state: str | None) -> None:
    kind = kind_of(url)
    user = load_user(kind, role)
    folder = private_folder(private_folder(signin_dir()) / "browse-states")
    path = Path(state).resolve() if state else folder / f"{role}.json"
    if any((parent / ".git").exists() for parent in path.parents):
        raise Refused("a session may not be saved inside a repository")
    if not path.parent.is_dir():
        raise Failed("the folder of --state does not exist")
    if kind != "client":
        connect()
        before = last_login(user["email"])
        signed_in = lambda: last_login(user["email"]) != before          # noqa: E731
    else:
        signed_in = lambda: True                                         # noqa: E731
    with Browser() as browser:
        page = browser.page(url)
        if role == "owner":
            page.add_key(user["key"])
        sign_in(page, role, user, signed_in)
        if role == "owner":                          # the key counts its uses
            user["key"] = page.read_key()
            store_user(kind, role, user)
        address = page.js("() => location.href")
        cookies = page.cookies()
        # The saved session alone must be enough: the sign-in address, opened by a
        # browser that knows nothing else, must no longer ask for a password.
        again = browser.page(url, cookies)
        if not again.settled() or again.shown()["password"]:
            raise Failed("the saved session does not open the app signed in")
    if path.parent != folder:
        note = folder.parent / "elsewhere.json"
        files = set(read_json(note).get("files", [])) | {str(path)}
        write_private(note, {"files": sorted(files)})
    write_session(path, {"version": 1, "savedAt": datetime.now(timezone.utc).isoformat(),
                         "cookies": cookies, "pages": [{"url": address, "isActive": True}]})
    say(f"signed in: TEST_ {role} ({user['email']})")
    if kind == "local":
        # `browse state load` drops every localhost cookie; `cookie-import` takes them.
        jar = path.with_name(path.stem + "-cookies.json")
        write_session(jar, cookies)
        if path.parent != folder:
            write_private(note, {"files": sorted(files | {str(jar)})})
        say(f"in browse: goto {address} | cookie-import {jar} | goto {address}")
    else:
        say(f"in browse, with BROWSE_STATE_FILE={folder.parent / 'browse.json'}: state load {path.stem}")


def write_session(path: Path, data) -> None:
    handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW, 0o600)
    with os.fdopen(handle, "w") as f:
        os.fchmod(f.fileno(), 0o600)
        json.dump(data, f)


# ------------------------------------------------------------- an invitation

def invitation_from_mail(role: str, email: str | None, origin: str) -> tuple[str, str]:
    """The newest invitation in the local mail catcher: address and link."""
    found = []
    for message in mailbox.Maildir(os.environ["TS_MAIL_DIR"], factory=None, create=False):
        mail = message_from_bytes(message.as_bytes(), policy=policy.default)
        to = (mail["To"] or "").strip().strip("<>").lower()
        wanted = to == email.lower() if email else to.startswith(f"test_{role}")
        body = mail.get_body(("html", "plain"))
        link = re.search(re.escape(origin) + r"[^\s\"'<>]+", body.get_content() if body else "")
        if wanted and link:
            found.append((message.get_date(), to, link.group(0).replace("&amp;", "&")))
    if not found:
        raise Failed(f"no invitation for a TEST_ {role} is in the mail catcher")
    return max(found)[1:]


def invite(role: str, url: str, email: str | None) -> None:
    kind = kind_of(url)
    if kind == "hosted":
        raise Refused("on hosted App 1 the TEST_ users are made with make")
    if email and not is_test_name(email):
        raise Refused("the address does not start with test_")
    if kind == "local":
        email, link = invitation_from_mail(role, email, origin_of(url))
    else:
        if not email:
            raise Refused("give the invited address with --email")
        # Typed by the developer in a terminal; never an argument, never shown.
        if not sys.stdin.isatty():
            raise Refused("on a client instance the developer runs this in a terminal "
                          "and pastes the invitation link there")
        link = getpass.getpass("Paste the invitation link (it is not shown): ").strip()
    keep_secret(link)
    if not is_test_name(email):
        raise Refused("the invitation is not for a TEST_ user")
    if origin_of(link) != origin_of(url):
        raise Refused("the link does not lead to the address given")
    user = {"email": email, "password": keep_secret("T-" + secrets.token_urlsafe(24))}
    with Browser() as browser:
        page = browser.page(link)
        if role == "owner":
            page.add_key()
        accept(page, role, user)
        if role == "owner":
            user["key"] = page.read_key()
    store_user(kind, role, user)
    say(f"accepted: the invitation of TEST_ {role} ({email})")


def accept(page: Page, role: str, user: dict) -> None:
    done_password = done_code = chose = False
    deadline = time.time() + SIGNIN_SECONDS
    while time.time() < deadline:
        shown = page.shown()
        others = [m for m in re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]*\w", page.js("() => document.body.innerText"))
                  if m.lower() != user["email"].lower()]
        if shown["password"] and not done_password and others:
            raise Refused("the screen names another account than the TEST_ user")
        if shown["password"] and not done_password:
            for index in range(page.find("find.passwords().length")):
                page.type("password", user["password"], index)
            page.click("submit")
            done_password = True
        elif done_password and role == "owner":
            if page.read_key() and not shown["security_key"]:
                time.sleep(2)
                return
            if shown["security_key"] and not chose:
                page.click("security_key")
                chose = True
        elif done_password and done_code and not shown["code"]:
            return
        elif done_password and shown["code"] and not done_code:
            secret = page.find("find.secret()")
            if secret:
                user["totp_secret"] = keep_secret(secret)
                page.type("code", totp_code(user))
                page.click("submit")
                done_code = True
        elif done_password and not chose and shown["authenticator"]:
            page.click("authenticator")
            chose = True
        time.sleep(0.5)
    raise Failed("the invitation was not accepted; the screen stopped at "
                 + ("the second factor" if done_password else "the password"))


# --------------------------------------------------------------------- main

def main() -> int:
    parser = argparse.ArgumentParser(prog="ts_signin.py", description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("make").add_argument("roles", nargs="+", choices=ROLES)
    one = commands.add_parser("login")
    one.add_argument("role", choices=ROLES)
    one.add_argument("--url", required=True)
    one.add_argument("--state")
    one = commands.add_parser("invite")
    one.add_argument("role", choices=ROLES)
    one.add_argument("--url", required=True)
    one.add_argument("--email")
    commands.add_parser("remove")
    commands.add_parser("check")
    options = parser.parse_args()
    os.umask(0o077)
    try:
        if options.command == "make":
            make(list(dict.fromkeys(options.roles)))
        elif options.command == "login":
            login(options.role, options.url, options.state)
        elif options.command == "invite":
            invite(options.role, options.url, options.email)
        elif options.command == "remove":
            remove()
        else:
            check()
    except Refused as refusal:
        say(f"refused: {refusal}", sys.stderr)
        return 2
    except Failed as failure:
        say(f"failed: {failure}", sys.stderr)
        return 1
    except Exception as error:          # a trace could show a secret, so none is printed
        say(f"failed: {type(error).__name__}: {error}", sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
