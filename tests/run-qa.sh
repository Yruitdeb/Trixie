#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
# Keep development tooling out of src and outside the public repository.
ENV_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/tsis01-qa-venv"
if [[ ! -x "$ENV_DIR/bin/python" ]]; then
  python3 -m venv "$ENV_DIR" || { echo 'Install python3-venv first: sudo apt install python3-venv'; exit 1; }
fi
PY="$ENV_DIR/bin/python"
if ! "$PY" -c 'import bs4, playwright' 2>/dev/null; then
  "$PY" -m pip install -r tests/requirements-qa.txt
fi
if [[ "${1:-}" != --static && "${1:-}" != --record ]]; then
  if [[ "${1:-}" == --public ]]; then
    "$PY" -m playwright install chromium
  else
    "$PY" -m playwright install chromium firefox
  fi
fi
"$PY" tests/qa_runner.py "$@"
