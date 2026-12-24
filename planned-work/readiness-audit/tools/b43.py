"""Step 3, last group: the local runtime's folder must be writable where the agent runs it."""
import ed

T = ed.G + 'test-suite/tools/ts_local.sh'

ed.apply([
    (T, 'RUN="/tmp/mybizz-runtime/$(basename "$APP_DIR")"', 'RUN="${TMPDIR:-/tmp}/mybizz-runtime/$(basename "$APP_DIR")"'),
    (T, '# the app sends in /tmp/mybizz-runtime/{app folder name}/mail.',
     '# the app sends in $TMPDIR/mybizz-runtime/{app folder name}/mail (/tmp where\n'
     '# TMPDIR is unset). Inside Claude Code\'s sandbox each command has its own\n'
     '# network, so there start, run and stop go in one command.'),
])
