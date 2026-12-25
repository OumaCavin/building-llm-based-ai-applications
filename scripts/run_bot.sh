#!/usr/bin/env bash
# Start the WhatsApp bot on this machine.
#
#   ./scripts/run_bot.sh
#
# The bot listens on http://localhost:5000 by default. The webhook endpoint
# is POST /webhook and the health check is GET /health.
#
# Twilio has to reach that endpoint, so a tunnel is needed for a real test.
# Install ngrok or cloudflared and run it in a second terminal:
#
#   ngrok http 5000
#
# then set the webhook address in the Twilio console to the address ngrok
# prints, for example https://a1b2c3.ngrok-free.app/webhook

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PORT="${PORT:-5000}"
PYTHON="${PYTHON:-python3}"

export PYTHONPATH="$ROOT/src:${PYTHONPATH:-}"

echo "WhatsApp bot on http://localhost:$PORT"
echo "  webhook: POST http://localhost:$PORT/webhook"
echo "  health:  GET  http://localhost:$PORT/health"
"$PYTHON" apps/whatsapp_bot.py
