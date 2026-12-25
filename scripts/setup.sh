#!/usr/bin/env bash
# Install everything needed to run the course locally.
#
#   ./scripts/setup.sh
#
# The script installs the notebook dependencies and the application
# dependencies, and installs the shared package in editable mode so that
# "from llm_twin import ..." works from anywhere in the repository.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PYTHON="${PYTHON:-python3}"

echo "Installing the notebook and application dependencies..."
"$PYTHON" -m pip install --upgrade pip
"$PYTHON" -m pip install -r requirements.txt
"$PYTHON" -m pip install -r requirements-app.txt

echo "Installing the shared package..."
"$PYTHON" -m pip install -e .

echo
echo "Ready. Start an application with:"
echo "    ./scripts/run_local.sh                 # the digital twin on port 8501"
echo "    ./scripts/run_local.sh chat_app.py 8502"
echo "    ./scripts/run_bot.sh                   # the WhatsApp bot on port 5000"
