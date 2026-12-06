---
id: 4
date: 2026-12-06
tool: ChatGPT
model: GPT-6.2
stage: debugging
---

## Prompt summary
Investigate verified problems using the source and the student's real test results; apply targeted corrections without altering design or required functionality, and verify before claiming success.

## Exact prompt
Act as a frontend debugging specialist.

Review the attached website source code, failed test results, screenshots and browser console output.

Identify the root cause of each verified problem and implement targeted fixes.

Preserve the existing visual design and required functionality. Do not remove mandatory content or automated checking attributes.

For each fix, explain:

1. The original problem.
2. The root cause.
3. Which files were changed.
4. How the problem was corrected.
5. Which test should be rerun to verify the fix.

Do not claim that a fix is successful until the relevant test is executed again.

## Complete response
The substantive response and generated code are preserved in this exchange and the Session 4 files. The chat's display text is not a verbatim export; preserve the actual conversation if required by the instructor.

The student reported a real QA infrastructure failure (`No module named pip`), followed by a successful run of 27 tests with zero failed website tests and five pending checks. The original script only validated the existence of the cached Python executable, not pip. The absence of pip was reproduced using a real isolated virtual environment. The precise cause of the student's incomplete environment was not established. The fix checks pip, attempts repair through ensurepip, checks recovery, and gives a useful error without deleting cache files. A new regression test exercises a fresh environment, a real environment without pip and an unrecoverable controlled failure. All three isolated tests passed in the assistant environment. The student's tested source fingerprint differs from the archived implementation, so no deployable files or existing QA evidence were overwritten. Student-side verification of the patched normal execution path remains pending. No frontend bugs were invented. The complete code snapshots follow below.

### `tests/run-qa.sh`

```sh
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

```

### `tests/test_qa_bootstrap.py`

```py
"""Regression checks for DEF-01. Isolated temporary caches; no network or QA CSV writes."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name('run-qa.sh')

class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='tsis-qa-bootstrap-')
        self.addCleanup(self.temp.cleanup)
        self.cache = Path(self.temp.name)
        self.env = dict(os.environ, XDG_CACHE_HOME=str(self.cache))
        self.venv = self.cache / 'tsis01-qa-venv'
        self.python = self.venv / 'bin/python'

    def run_bootstrap(self):
        return subprocess.run(['bash', str(SCRIPT), '--check-bootstrap'], env=self.env,
                              capture_output=True, text=True, timeout=120)

    def assert_success(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('QA bootstrap check successful.', result.stdout)
        subprocess.run([str(self.python), '-m', 'pip', '--version'], check=True,
                       capture_output=True, text=True, timeout=30)

    def test_missing_pip_is_repaired_in_place(self):
        subprocess.run([sys.executable, '-m', 'venv', '--without-pip', str(self.venv)],
                       check=True, capture_output=True, timeout=60)
        marker = self.venv / 'preserve-me.txt'
        marker.write_text('existing cache content')
        before = subprocess.run([str(self.python), '-m', 'pip', '--version'], capture_output=True)
        self.assertNotEqual(before.returncode, 0, 'Fixture must actually lack pip')
        result = self.run_bootstrap()
        self.assertIn('attempting repair with ensurepip', result.stdout)
        self.assert_success(result)
        self.assertEqual(marker.read_text(), 'existing cache content')
        second = self.run_bootstrap()
        self.assert_success(second)
        self.assertNotIn('attempting repair', second.stdout)

    def test_fresh_cache_bootstrap(self):
        self.assertFalse(self.venv.exists())
        self.assert_success(self.run_bootstrap())

    def test_unrecoverable_environment_reports_actionable_error(self):
        # Controlled failure fixture: simulate an existing interpreter for which
        # both pip and ensurepip fail. Does not modify any real system interpreter.
        self.python.parent.mkdir(parents=True)
        self.python.write_text('#!/bin/sh\nexit 1\n')
        self.python.chmod(0o755)
        result = self.run_bootstrap()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('sudo apt install python3-venv python3-pip', result.stderr)
        self.assertNotIn('QA bootstrap check successful.', result.stdout)
        self.assertTrue(self.python.exists(), 'Do not delete the cache automatically')

if __name__ == '__main__':
    unittest.main(verbosity=2)

```

## Output used
Proposed replacement wrapper and new regression tests, plus actual reproduction and regression evidence under `docs/evidence/debugging/`. Integration by student remains pending.

## Problems found
DEF-01: missing pip is not detected by original runner. No website failures reported. Five manual/deployment checks pending. Full browser screenshots/console logs and the current local source were not supplied; source fingerprints differ.

## Changes made
Targeted QA bootstrap repair and isolated regression checks. No src or existing results altered. No claims of teacher approval or student-side patch success.

## Verification sources
- Earlier student terminal screenshot (error: `No module named pip`); private local path not copied.
- Student-pasted QA summary, 2026-12-06T20:17:36+05:00, 27 PASS / 0 FAIL / 5 pending.
- Original Session 3 `tests/run-qa.sh` and archived Session 2 and 3 source.
- `docs/evidence/debugging/DEF-01.md`, `original-bootstrap-reproduction.txt`, `bootstrap-regression.txt`.
