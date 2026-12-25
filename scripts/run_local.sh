#!/usr/bin/env bash
# Start one of the applications on this machine.
#
#   ./scripts/run_local.sh                        # the digital twin on port 8501
#   ./scripts/run_local.sh apps/chat_app.py 8502  # another application
#
# The application is served on http://localhost:PORT.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

APP="${1:-apps/digital_twin_app.py}"
PORT="${2:-8501}"
PYTHON="${PYTHON:-python3}"

if [ ! -f "$APP" ]; then
    echo "No such application: $APP" >&2
    exit 1
fi

export PYTHONPATH="$ROOT/src:${PYTHONPATH:-}"

echo "Serving $APP on http://localhost:$PORT"
"$PYTHON" -m streamlit run "$APP" \
    --server.port "$PORT" \
    --server.address 0.0.0.0 \
    --server.headless true
