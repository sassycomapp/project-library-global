#!/usr/bin/env bash
# Mybizz test suite: the local runtime of one Anvil app (test PR-09).
#
# Starts the Anvil App Server on an empty database, or a release image with a
# throw-away PostgreSQL database, with the local mail catcher, and runs test
# commands with the app's .env loaded. The values in
# .env are loaded into the environment of the processes started here and are
# never printed, so an agent that runs this script never reads them.
#
# Usage (WSL):
#   bash ts_local.sh APP_FOLDER init           the developer only: write .env with new local keys
#   bash ts_local.sh APP_FOLDER start         start the runtime on an empty database
#   bash ts_local.sh APP_FOLDER stop           stop it
#   bash ts_local.sh APP_FOLDER run COMMAND... run a command with .env loaded
#   bash ts_local.sh APP_FOLDER image-start IMAGE@sha256:DIGEST|sha256:ID
#                                             start a release image in place of the runtime
#   bash ts_local.sh APP_FOLDER image-stop    stop it and delete its database
#   bash ts_local.sh APP_FOLDER init-hosted   the developer only, in a terminal: write the
#                                             keys of hosted App 1
#   bash ts_local.sh APP_FOLDER run-hosted ts_signin.py ...
#                                             the sign-in tool on hosted App 1
#   bash ts_local.sh APP_FOLDER browse COMMAND...
#                                             the test browser, with the app's saved TEST_ sessions
#
# Example:
#   bash ts_local.sh /mnt/c/dev/dev-mb-3-cs/mb-3-cs-app1 run pytest tests/integration -m local
#   bash ts_local.sh /mnt/c/dev/dev-mb-3-cs/mb-3-cs-app1 run ts_signin.py make staff
#
# The runtime serves the app at http://localhost:3030, the server and client
# Uplink connections at ws://localhost:3030/_/uplink, and catches every email
# the app sends in $TMPDIR/mybizz-runtime/{app folder name}/mail (/tmp where
# TMPDIR is unset). The runtime and Docker do not work inside Claude Code's
# sandbox, which blocks the Unix sockets both need.
#
# What a release image must do, so that image-start can run it: it starts with
# no argument, reads the App Server settings from /anvil-settings/config.yaml,
# and names its app and dependencies itself. It runs on the host's network.
set -euo pipefail

if [ $# -lt 2 ]; then
  echo "Usage: bash ts_local.sh APP_FOLDER init|start|stop|run COMMAND...|image-start IMAGE|image-stop|init-hosted|run-hosted COMMAND...|browse COMMAND..." >&2
  exit 2
fi

APP_DIR=$(realpath "$1")
ACTION=$2
shift 2

TOOLS=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
VENV="$HOME/mybizz-test-tools/venv"
HOSTED_ENV="$HOME/.mybizz-test-secrets/$(basename "$APP_DIR").hosted.env"
APP_CONTAINER=mybizz-ts-app
DB_CONTAINER=mybizz-ts-db
DB_PORT=5433
DB_IMAGE=postgres@sha256:5bf055c7e002b432aea71501b03b09c53097f68e4456a87529efb48637fae579
RUN="${TMPDIR:-/tmp}/mybizz-runtime/$(basename "$APP_DIR")"
PORT=3030
MAIL_PORT=8025
SES_PORT=8026

load_env() {
  if [ ! -f "$APP_DIR/.env" ]; then
    echo "No .env in $APP_DIR; Step 11 creates it." >&2
    exit 1
  fi
  set -a
  # shellcheck disable=SC1091
  . "$APP_DIR/.env"
  set +a
}

stop_runtime() {
  for name in app-server mail ses; do
    if [ -f "$RUN/$name.pid" ]; then
      pid=$(cat "$RUN/$name.pid")
      # The App Server launcher's Java child outlives it unless killed too.
      pkill -P "$pid" 2>/dev/null || true
      kill "$pid" 2>/dev/null || true
      rm -f "$RUN/$name.pid"
    fi
  done
  # The runtime owns these ports alone; make sure a start begins ports-free
  # even when an orphaned child from an older run still holds one.
  for port in "$PORT" "$MAIL_PORT" "$SES_PORT" 2525; do
    fuser -k "${port}/tcp" >/dev/null 2>&1 || true
  done
}

remove_containers() {
  command -v docker >/dev/null 2>&1 || return 0
  if docker container inspect "$APP_CONTAINER" >/dev/null 2>&1; then
    docker logs "$APP_CONTAINER" > "$RUN/app-server.log" 2>&1 || true
  fi
  # -v deletes the database's volume with its container.
  docker rm -f -v "$APP_CONTAINER" "$DB_CONTAINER" >/dev/null 2>&1 || true
  rm -f "$RUN/db.env" "$RUN/settings/config.yaml"
}

# Empties the runtime folder once every port is free.
clean_start() {
  remove_containers
  stop_runtime
  for port in "$PORT" "$MAIL_PORT" "$SES_PORT" 2525 "$@"; do
    if fuser "${port}/tcp" >/dev/null 2>&1; then
      echo "Port $port is still in use after stop; nothing started." >&2
      exit 1
    fi
  done
  rm -rf "$RUN"
  # The mail catcher builds no Maildir folders inside a folder that exists.
  mkdir -p "$RUN/data" "$RUN/mail/tmp" "$RUN/mail/new" "$RUN/mail/cur"
  chmod 700 "$RUN"
  umask 077
}

# The App Server reads its keys from a config file. It holds the encryption key
# and the platform credentials of f-002 specification 1.1, as the server's
# settings file holds them. Local values only, never real ones.
write_config() {
  : "${TS_ENCRYPTION_KEY:?.env has no TS_ENCRYPTION_KEY; remove .env and run init again}"
  {
    printf 'uplink-key: "%s"\nclient-uplink-key: "%s"\n' "$ANVIL_UPLINK_KEY" "$ANVIL_CLIENT_KEY"
    printf 'encryption-key:\n  encryption_key: "%s"\n' "$TS_ENCRYPTION_KEY"
    printf 'secret:\n  encryption_key_value: "%s"\n' "$TS_ENCRYPTION_KEY"
    printf '  mgmt_bearer_token: "%s"\n  event_push_token: "%s"\n' \
      "$TS_MGMT_BEARER_TOKEN" "$TS_EVENT_PUSH_TOKEN"
    for name in aws_access_key_id aws_secret_access_key r2_access_key_id r2_secret_access_key \
        oauth_state_key google_calendar_client_id google_calendar_client_secret meta_app_id meta_config_id; do
      printf '  %s: "%s"\n' "$name" "$(openssl rand -hex 16)"
    done
    printf '  test_copy: "false"\n  restore_drill: "false"\n'
  } > "$1"
}

# The mail catcher, and the SES stand-in that delivers into it.
start_standins() {
  nohup "$VENV/bin/python" -m aiosmtpd -n -l "127.0.0.1:$MAIL_PORT" \
    -c aiosmtpd.handlers.Mailbox "$RUN/mail" > "$RUN/mail.log" 2>&1 &
  echo $! > "$RUN/mail.pid"

  # The application sends through the SES API: the AWS SDK of the runtime is
  # pointed at a local stand-in, which delivers into the mail catcher.
  nohup "$VENV/bin/python" "$TOOLS/ses_standin.py" \
    "$SES_PORT" "$RUN/mail" > "$RUN/ses.log" 2>&1 &
  echo $! > "$RUN/ses.pid"
  export AWS_ENDPOINT_URL_SESV2="http://127.0.0.1:$SES_PORT"
}

# What a test command finds beside the keys.
test_environment() {
  mkdir -p "$RUN"
  chmod 700 "$RUN"
  export TS_MAIL_DIR="$RUN/mail"
  export TS_RUN_DIR="$RUN"
  export TS_APP_DIR="$APP_DIR"
  export PLAYWRIGHT_BROWSERS_PATH="$HOME/mybizz-test-tools/browsers"
  export PATH="$VENV/bin:$TOOLS:$HOME/mybizz-test-tools/bin:$PATH"
  cd "$APP_DIR"
}

case "$ACTION" in
  init)
    # Run by the developer, never by an agent: writes the app's .env with
    # new random local keys and a test password. Refuses to overwrite.
    if [ -e "$APP_DIR/.env" ]; then
      echo "$APP_DIR/.env already exists; nothing written." >&2
      exit 1
    fi
    umask 077
    printf 'TS_TARGET=local\nTS_UPLINK_URL=ws://localhost:%s/_/uplink\nANVIL_UPLINK_KEY=%s\nANVIL_CLIENT_KEY=%s\nTS_TEST_PASSWORD=%s\nTS_ROLE_COLUMN=role\nTS_ENCRYPTION_KEY=%s\nTS_MGMT_BEARER_TOKEN=%s\nTS_EVENT_PUSH_TOKEN=%s\n' \
      "$PORT" "$(openssl rand -hex 24)" "$(openssl rand -hex 24)" "$(openssl rand -hex 16)" \
      "$(openssl rand -base64 16)" "$(openssl rand -hex 24)" "$(openssl rand -hex 24)" > "$APP_DIR/.env"
    echo "Wrote $APP_DIR/.env (values not shown)."
    ;;
  start)
    [ -f "$APP_DIR/anvil.yaml" ] || { echo "$APP_DIR holds no anvil.yaml" >&2; exit 1; }
    load_env
    clean_start
    write_config "$RUN/anvil.conf.yaml"
    start_standins

    # The server takes the app's package name from the directory it is given,
    # so serve the app through a package-named link in the runtime folder.
    # Dependencies are cloned at the tag or branch the app declares into directories
    # adjacent to that link (the App Server's documented layout) and mapped
    # with --dep-id keyed by dep_id; GitHub addresses come from the app's
    # tests/ts-config.yaml (dependency_sources).
    PLAN=$(TS_APP_DIR="$APP_DIR" TS_RUN="$RUN" "$VENV/bin/python" <<'PYEOF'
import os, re, subprocess, sys
import yaml

app_dir = os.environ["TS_APP_DIR"]
run = os.environ["TS_RUN"]
with open(os.path.join(app_dir, "anvil.yaml")) as f:
    doc = yaml.safe_load(f)
pkg = doc.get("package_name") or re.sub(r"[^A-Za-z0-9_]", "_", os.path.basename(app_dir))

sources = {}
cfg = os.path.join(app_dir, "tests", "ts-config.yaml")
if os.path.exists(cfg):
    with open(cfg) as f:
        sources = (yaml.safe_load(f) or {}).get("dependency_sources") or {}

flags = []
for dep in doc.get("dependencies") or []:
    dep_id = dep.get("dep_id")
    hints = dep.get("resolution_hints") or {}
    app_id = hints.get("app_id")
    name = hints.get("package_name")
    version = dep.get("version") or {}
    tag = version.get("version_tag") or version.get("branch")
    url = sources.get(app_id)
    if not all([dep_id, name, tag, url]):
        print(f"ts_local: cannot wire dependency {dep_id}: "
              f"missing package name, tag or GitHub source", file=sys.stderr)
        continue
    dest = os.path.join(run, name)
    if subprocess.run(["git", "clone", "--quiet", "--depth", "1",
                       "--branch", tag, url, dest]).returncode != 0:
        sys.exit(f"ts_local: cloning {name} at {tag} failed")
    flags += ["--dep-id", f"{dep_id}={name}"]

print(pkg)
print(" ".join(flags))
PYEOF
    )
    PKG=$(printf '%s\n' "$PLAN" | head -1)
    read -r -a DEP_FLAGS <<< "$(printf '%s\n' "$PLAN" | sed -n '2p')"
    ln -sfn "$APP_DIR" "$RUN/$PKG"

    # The built-in database unpacks into Java's temporary folder.
    JAVA_TOOL_OPTIONS="-Djava.io.tmpdir=${TMPDIR:-/tmp}" nohup "$VENV/bin/anvil-app-server" \
      --config-file "$RUN/anvil.conf.yaml" \
      --app "$RUN/$PKG" \
      --data-dir "$RUN/data" \
      --auto-migrate \
      --ip 127.0.0.1 \
      --port "$PORT" \
      --origin "http://localhost:$PORT" \
      --smtp-host 127.0.0.1 \
      --smtp-port "$MAIL_PORT" \
      --smtp-server-port 2525 \
      "${DEP_FLAGS[@]}" \
      > "$RUN/app-server.log" 2>&1 &
    echo $! > "$RUN/app-server.pid"

    for _ in $(seq 1 180); do
      if curl -s -o /dev/null "http://localhost:$PORT"; then
        echo "Local runtime started: http://localhost:$PORT (log: $RUN/app-server.log)"
        exit 0
      fi
      if ! kill -0 "$(cat "$RUN/app-server.pid")" 2>/dev/null; then
        echo "The App Server stopped; see $RUN/app-server.log" >&2
        exit 1
      fi
      sleep 1
    done
    echo "The App Server did not answer within 180 seconds; see $RUN/app-server.log" >&2
    exit 1
    ;;
  image-start)
    [ $# -eq 1 ] || { echo "image-start needs IMAGE@sha256:DIGEST or sha256:ID" >&2; exit 2; }
    IMAGE=$1
    # By digest or image ID only: a tag can be moved after it was proved.
    if ! [[ $IMAGE =~ ^([a-z0-9][a-z0-9._/:-]*@)?sha256:[0-9a-f]{64}$ ]]; then
      echo "Refused: name the image by its digest or its image ID, never by a tag." >&2
      exit 2
    fi
    docker version >/dev/null 2>&1 || { echo "Docker does not answer (it does not work inside Claude Code's sandbox)." >&2; exit 1; }
    load_env
    clean_start "$DB_PORT"
    mkdir -p "$RUN/settings"
    printf 'POSTGRES_PASSWORD=%s\nPOSTGRES_DB=anvil\n' "$(openssl rand -hex 24)" > "$RUN/db.env"
    CONFIG="$RUN/settings/config.yaml"
    write_config "$CONFIG"
    printf 'database: "jdbc:postgresql://127.0.0.1:%s/anvil?user=postgres&password=%s"\n' \
      "$DB_PORT" "$(sed -n 's/^POSTGRES_PASSWORD=//p' "$RUN/db.env")" >> "$CONFIG"
    printf 'auto-migrate: true\ndisable-tls: true\nip: "127.0.0.1"\nport: %s\norigin: "http://localhost:%s"\nsmtp-host: "127.0.0.1"\nsmtp-port: %s\nsmtp-server-port: 2525\n' \
      "$PORT" "$PORT" "$MAIL_PORT" >> "$CONFIG"
    # The container's user must read it; the runtime folder keeps others out.
    chmod 644 "$CONFIG"
    start_standins

    docker run -d --name "$DB_CONTAINER" --memory 256m --env-file "$RUN/db.env" \
      -p "127.0.0.1:$DB_PORT:5432" "$DB_IMAGE" >/dev/null
    for _ in $(seq 1 90); do
      docker exec "$DB_CONTAINER" pg_isready -q -h 127.0.0.1 2>/dev/null && break
      sleep 1
    done
    docker exec "$DB_CONTAINER" pg_isready -q -h 127.0.0.1 || { echo "The database did not start." >&2; exit 1; }

    # The memory limit of a client's container (spec-client-instance-hosting section 3).
    docker run -d --name "$APP_CONTAINER" --network host --memory 1g \
      -e AWS_ENDPOINT_URL_SESV2 \
      -v "$CONFIG:/anvil-settings/config.yaml:ro" "$IMAGE" >/dev/null

    for _ in $(seq 1 240); do
      if curl -s -o /dev/null "http://localhost:$PORT"; then
        echo "Image started: http://localhost:$PORT (log: docker logs $APP_CONTAINER)"
        exit 0
      fi
      if [ "$(docker inspect -f '{{.State.Running}}' "$APP_CONTAINER")" != true ]; then
        echo "The image stopped; see docker logs $APP_CONTAINER, then run image-stop." >&2
        exit 1
      fi
      sleep 1
    done
    echo "The image did not answer within 240 seconds; see docker logs $APP_CONTAINER, then run image-stop." >&2
    exit 1
    ;;
  stop|image-stop)
    remove_containers
    stop_runtime
    echo "Local runtime stopped."
    ;;
  run)
    [ $# -ge 1 ] || { echo "run needs a command" >&2; exit 2; }
    load_env
    test_environment
    exec "$@"
    ;;
  init-hosted)
    # Run by the developer in a terminal, never by an agent: the keys of hosted
    # App 1 are typed here, not shown, and kept outside every repository.
    if ! [ -t 0 ]; then
      echo "Refused: the developer runs init-hosted in a terminal." >&2
      exit 2
    fi
    if [ -e "$HOSTED_ENV" ]; then
      echo "Refused: $HOSTED_ENV already exists; nothing written." >&2
      exit 2
    fi
    read -r -s -p "Uplink key of hosted App 1 (not shown): " uplink_key; echo
    read -r -s -p "Client Uplink key of hosted App 1 (not shown): " client_key; echo
    for key in "$uplink_key" "$client_key"; do
      if ! [[ $key =~ ^[A-Za-z0-9_+/=-]{8,}$ ]]; then
        echo "Refused: that is not an Uplink key; nothing written." >&2
        exit 2
      fi
    done
    umask 077
    mkdir -p "$(dirname "$HOSTED_ENV")"
    chmod 700 "$(dirname "$HOSTED_ENV")"
    printf 'TS_TARGET=hosted\nTS_UPLINK_URL=wss://anvil.works/uplink\nANVIL_UPLINK_KEY=%s\nANVIL_CLIENT_KEY=%s\nTS_TEST_PASSWORD=%s\nTS_ROLE_COLUMN=role\n' \
      "$uplink_key" "$client_key" "T-$(openssl rand -hex 16)" > "$HOSTED_ENV"
    chmod 600 "$HOSTED_ENV"
    echo "Wrote $HOSTED_ENV (values not shown)."
    ;;
  run-hosted)
    # The sign-in tool alone: nothing that attacks or loads the hosted service.
    if [ "${1:-}" != ts_signin.py ]; then
      echo "Refused: run-hosted runs ts_signin.py only." >&2
      exit 2
    fi
    shift
    if [ ! -f "$HOSTED_ENV" ]; then
      echo "No $HOSTED_ENV; the developer runs init-hosted in a terminal." >&2
      exit 1
    fi
    # Nothing from the caller or from .env stands in for the file's values.
    unset "${!TS_@}" "${!ANVIL_@}"
    set -a
    # shellcheck disable=SC1090
    . "$HOSTED_ENV"
    set +a
    test_environment
    exec "$VENV/bin/python" "$TOOLS/ts_signin.py" "$@"
    ;;
  browse)
    # GStack's own browser, kept apart for each app. It gets none of the app's
    # keys, and never reads the sign-ins of a person's own browser.
    [ $# -ge 1 ] || { echo "browse needs a command" >&2; exit 2; }
    case "$*" in
      *cookie-import-browser*) echo "Refused: a person's own sign-ins are never imported." >&2; exit 2 ;;
    esac
    unset "${!TS_@}" "${!ANVIL_@}"
    (umask 077; mkdir -p "$RUN/signin")
    cd "$RUN/signin"
    export BROWSE_STATE_FILE="$RUN/signin/browse.json"
    exec "$HOME/.claude/skills/gstack/browse/dist/browse" "$@"
    ;;
  *)
    echo "Unknown action: $ACTION (init, start, stop, run, image-start, image-stop, init-hosted, run-hosted or browse)" >&2
    exit 2
    ;;
esac
