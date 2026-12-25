#!/usr/bin/env bash
# Entry point for the container image.
#
# Three environment variables decide what the container serves:
#
#   APP_MODE   "app" (the default) runs the Streamlit application named by
#              APP_PATH. "bot" runs the WhatsApp webhook instead.
#   APP_PATH   the Streamlit script to serve, relative to the repository.
#   PORT       the port to listen on.
#
# The same script is the start command on every hosting platform, so the
# image and the platform configuration can never drift apart.

set -euo pipefail

if [ "${APP_MODE:-app}" = "bot" ]; then
    exec python apps/whatsapp_bot.py
fi

exec streamlit run "${APP_PATH:-apps/digital_twin_app.py}" \
    --server.port "${PORT:-8501}" \
    --server.address 0.0.0.0 \
    --server.headless true
