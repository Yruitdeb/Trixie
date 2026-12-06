# Session 4 — Defect investigation and targeted correction

Date: 2026-12-06. Scope: QA infrastructure; no verified frontend defect.

## Baseline and evidence

The student supplied a terminal screenshot with `No module named pip` when running `bash tests/run-qa.sh`. After installing Python venv/pip support and recreating the cached environment, the student pasted the real QA summary dated 2026-12-06T20:17:36+05:00: 32 tests, 27 PASS, 0 FAIL, 5 pending. Pending: T-16, T-27, T-28, T-29, T-32. T-01 and T-15 reported no uncaught page errors and working Chromium/Firefox. Full standalone console logs, rendered screenshots and the student's current local source were not supplied in this exchange. This is a reported observation, not an independently reproduced browser run.

Student-run source fingerprint: `3363aba238124ef9d7c647f23ac488436671d5b483d65bac1da916111962cd26`.
Archived Session 2 / Session 3 source fingerprint, calculated with the original runner algorithm: `49e4d0c69daccc3b5f8cc7ea34c41137a2551022e9230f8287b65fec83537ccc`.
The fingerprints differ; no assumption is made about which local files changed. Preserve the student's source and actual QA evidence. No frontend changes are warranted by the available results.

## DEF-01 — QA runner aborts when cached virtual environment lacks pip

- Original problem: `bash tests/run-qa.sh` exits with `No module named pip`, preventing test execution.
- Root cause confirmed from original source: the shell script only checks for an executable `$ENV_DIR/bin/python`; it assumes pip exists before using `python -m pip install`. A partially created or pip-less venv violates this assumption. The exact reason pip was absent on the student's machine is unknown; missing Debian venv support is plausible, not established.
- Reproduction: create an isolated real Python venv with `--without-pip`, then invoke the original script with that cache. Observed exit 1 and the same error. See `original-bootstrap-reproduction.txt` in this directory.
- Original workaround: install appropriate system packages and remove/recreate the cache; the student's subsequent 27 passing tests establish that the workaround allowed tests to run on their machine. This does not establish that the new code patch has run there.
- Correction: `tests/run-qa.sh` checks pip explicitly, attempts `python -m ensurepip --upgrade` if missing, verifies pip after recovery, and exits with actionable Debian instructions if bootstrapping is unavailable. It does not automatically delete cache files or install system packages. The new `--check-bootstrap` mode checks just startup without installing dependencies or writing QA results.
- Changed executable files: `tests/run-qa.sh`; new `tests/test_qa_bootstrap.py`. No edits to `src/`, `tests/qa_runner.py`, requirements, the current `docs/tests.csv`, or the existing T-01–T-32 evidence.
- Regression checks executed against the patched script in the assistant's environment: (1) fresh cache startup; (2) real pip-less environment recovery with preservation of an existing marker file, followed by repeat invocation; (3) simulated unrecoverable pip/ensurepip failure with clear error and no deletion. All three passed; shell syntax check passed. See `bootstrap-regression.txt`. The third check is explicitly a controlled failure fixture, not an observed student system failure.
- Student-side verification: run `python3 tests/test_qa_bootstrap.py` from repository root. Then `bash tests/run-qa.sh --browser --only T-01 T-15` to verify the normal browser execution path and compatibility with the corrected wrapper. A full `bash tests/run-qa.sh` is also acceptable. The isolated tests may take longer depending on machine speed; no network is required by those tests. Normal browser checks may download binaries if absent.
- Status: patch passes isolated infrastructure regression checks here. End-to-end regression of the patched runner on the student's actual source and machine is pending. Do not claim that it passed there until execution.

## Remaining limitations (not failed tests)

T-16 public HTTPS, T-27 repository/history privacy, T-28 independent user test, T-29 human translation review, T-32 visual accessibility review remain pending based on the last student summary. GitHub profile and portrait were absent in the reported test. Do not invent URLs, images, feedback, or failures. T-11 is not proof of portrait alt correctness when no image exists. No teacher checkpoint is inferred.

## Integration

Extract the Session 4 archive at the repository root. Review the diff. This package deliberately does not overwrite the latest test results/report. Keep original Session 3 evidence and the separate regression log. Reference this record from the final report's defect and quality-improvement section. After running the recommended checks, commit the patch and actual updated evidence separately from the first implementation.
