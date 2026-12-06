#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
# Keep development tooling out of src and outside the public repository.
ENV_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/tsis01-qa-venv"
PY="$ENV_DIR/bin/python"
venv_help() {
  printf '%s\n' 'QA environment setup failed. On Debian, install the matching Python venv package:' '  sudo apt install python3-venv python3-pip' 'Then retry: bash tests/run-qa.sh' >&2
  printf 'If the cached environment is still broken, inspect or move it aside first: %s\n' "$ENV_DIR" >&2
}
if [[ ! -x "$PY" ]]; then
  python3 -m venv "$ENV_DIR" || { venv_help; exit 1; }
fi
# A partially created venv can have Python but lack pip. Repair it in place.
if ! "$PY" -m pip --version >/dev/null 2>&1; then
  echo 'QA environment has no working pip; attempting repair with ensurepip.'
  if ! "$PY" -m ensurepip --upgrade || ! "$PY" -m pip --version >/dev/null 2>&1; then
    venv_help
    exit 1
  fi
fi
# Diagnostic mode for infrastructure regression tests; no network or QA result writes.
if [[ "${1:-}" == --check-bootstrap ]]; then
  "$PY" -m pip --version
  echo 'QA bootstrap check successful.'
  exit 0
fi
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
