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
