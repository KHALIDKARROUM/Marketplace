#!/usr/bin/env bash
# Start Puddle from a clean checkout: bash run.sh
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

if [[ -n "${PYTHON_BIN:-}" ]]; then
  BASE_PYTHON="$PYTHON_BIN"
elif command -v python3 >/dev/null 2>&1; then
  BASE_PYTHON="$(command -v python3)"
elif command -v python >/dev/null 2>&1; then
  BASE_PYTHON="$(command -v python)"
else
  echo "Python 3 is required. Install Python, then run bash run.sh again." >&2
  exit 1
fi

if [[ -x ".venv/Scripts/python.exe" ]]; then
  PROJECT_PYTHON=".venv/Scripts/python.exe"  # Windows / Git Bash
elif [[ -x ".venv/bin/python" ]]; then
  PROJECT_PYTHON=".venv/bin/python"          # macOS / Linux
else
  echo "Creating local virtual environment…"
  "$BASE_PYTHON" -m venv .venv
  if [[ -x ".venv/Scripts/python.exe" ]]; then
    PROJECT_PYTHON=".venv/Scripts/python.exe"
  else
    PROJECT_PYTHON=".venv/bin/python"
  fi
fi

if ! "$PROJECT_PYTHON" -c "import django, PIL" >/dev/null 2>&1; then
  echo "Installing project dependencies…"
  "$PROJECT_PYTHON" -m pip install --upgrade pip
  "$PROJECT_PYTHON" -m pip install -r requirements.txt
fi

echo "Applying migrations…"
"$PROJECT_PYTHON" manage.py migrate --noinput
"$PROJECT_PYTHON" manage.py seed_demo

HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8000}"
echo "Starting Puddle at http://${HOST}:${PORT}/"
exec "$PROJECT_PYTHON" manage.py runserver "${HOST}:${PORT}"
