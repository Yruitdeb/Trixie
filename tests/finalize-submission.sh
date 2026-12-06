#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tests/final_release_check.py --prepare
bash tests/run-qa.sh
bash tests/run-qa.sh --public https://yruitdeb.github.io/tsis01-24B031023/
PY="${XDG_CACHE_HOME:-$HOME/.cache}/tsis01-qa-venv/bin/python"
# Documentation-only dependencies, outside src and the repository.
if ! "$PY" -c 'import reportlab, pypdf, pptx' 2>/dev/null; then
  "$PY" -m pip install reportlab pypdf python-pptx
fi
"$PY" tests/final_release_check.py --verify --refresh-report
python3 tests/review_preflight.py | tee docs/evidence/finalization/local-preflight.txt
printf '\nReview current results, actual manual/teacher evidence and asset permissions before tagging. No commit or tag made by this script.\n'
