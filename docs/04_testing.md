# T6 — Testing, security and quality improvement

## Scope and baseline

AI session 3, 2026-12-06. Tested the Session 2 first usable source (`src/`), not a live GitHub repository or deployed URL. Inputs: Session 1 `docs/requirements.csv` (AC-01–AC-17), requirements/design, content/privacy inventory, AGENTS.md; Session 2 design revision and source; TSIS #01 Submission Guide pp. 2–4; Lesson 11 slides 28–29 (T6). No website source was changed. No teacher approval is implied.

32 test cases use the exact required `tests.csv` columns. Every AC has at least one mapped test; coverage means traceability, not passing the entire AC. Some ACs require multiple source/browser/manual checks. A PASS applies only to that test's stated scope. Blank result/actual/date/evidence/fix fields mean unexecuted or blocked; only PASS or FAIL are recorded for actually evaluated checks. Source-level results are based on the delivered first implementation, not unverified subsequent edits. The runner clears CSV results if the source fingerprint changes. Rerun manual and deployment tests if conditions change even when src does not change.

## Actual results and traceability

<!-- QA_RESULTS_START -->
Last runner invocation: 2026-12-06T22:51:17+05:00. Source SHA-256: `1b04c0b704bde5e994d77163f85a647d0f56c86e4be02698ad4d23bbe176dc1b`.

**32 total; 28 PASS; 0 FAIL; 4 pending.**

| Test | AC | Result | Evidence |
|---|---|---|---|
| T-01 | — | PASS | docs/evidence/qa/T-01.txt |
| T-02 | — | PASS | docs/evidence/qa/T-02.txt |
| T-03 | AC-02 | PASS | docs/evidence/qa/T-03.txt |
| T-04 | AC-01 | PASS | docs/evidence/qa/T-04.txt |
| T-05 | AC-01 | PASS | docs/evidence/qa/T-05.txt |
| T-06 | AC-01 | PASS | docs/evidence/qa/T-06.txt |
| T-07 | AC-01 | PASS | docs/evidence/qa/T-07.txt |
| T-08 | AC-11 | PASS | docs/evidence/qa/T-08.txt |
| T-09 | AC-11 | PASS | docs/evidence/qa/T-09.txt |
| T-10 | AC-12 | PASS | docs/evidence/qa/T-10.txt |
| T-11 | AC-12 | PASS | docs/evidence/qa/T-11.txt |
| T-12 | — | PASS | docs/evidence/qa/T-12.txt |
| T-13 | AC-01 | PASS | docs/evidence/qa/T-13.txt |
| T-14 | AC-13 | PASS | docs/evidence/qa/T-14.txt |
| T-15 | AC-17 | PASS | docs/evidence/qa/T-15.txt |
| T-16 | AC-14 | PASS | docs/evidence/qa/T-16.txt |
| T-17 | AC-03 | PASS | docs/evidence/qa/T-17.txt |
| T-18 | AC-04 | PASS | docs/evidence/qa/T-18.txt |
| T-19 | AC-05 | PASS | docs/evidence/qa/T-19.txt |
| T-20 | AC-06 | PASS | docs/evidence/qa/T-20.txt |
| T-21 | AC-07 | PASS | docs/evidence/qa/T-21.txt |
| T-22 | AC-08 | PASS | docs/evidence/qa/T-22.txt |
| T-23 | AC-09 | PASS | docs/evidence/qa/T-23.txt |
| T-24 | AC-10 | PASS | docs/evidence/qa/T-24.txt |
| T-25 | AC-15 | PASS | docs/evidence/qa/T-25.txt |
| T-26 | AC-16 | PASS | docs/evidence/qa/T-26.txt |
| T-27 | AC-13 | Pending | — |
| T-28 | AC-12 | Pending | — |
| T-29 | AC-01 | Pending | — |
| T-30 | AC-12 | PASS | docs/evidence/qa/T-30.txt |
| T-31 | AC-15 | PASS | docs/evidence/qa/T-31.txt |
| T-32 | AC-12 | Pending | — |
<!-- QA_RESULTS_END -->

Each source-level evidence file records the actual assertion results, execution date/time and source fingerprint. `docs/evidence/qa/summary.txt` has the latest detailed run summary. Browser checks save textual evidence after execution; representative viewport screenshots are saved only if those checks actually reach the screenshot step. `runner-limitations.txt` preserves the observed environment blocker from the most recent blocked invocation. Actual results and evidence must not be filled from anticipated outcomes. Keep failing evidence and commit fixes separately in Session 4; save prior logs before rerunning if needed for defect history.

## Method and observations

- Source inspection: eight section markers; 73 local href/src references including fragment targets; required HTML metadata; 5 pages and 106 keys per locale; 199 English bindings; JavaScript syntax via Node; semantic landmarks/heading order/skip targets; content status checks; limited privacy/security scan; CSS token contrast; source size.
- Source-size upper bound: 61,046 bytes of deployable source, below the 500 KiB budget. Actual browser transfer is still T-25. No remote production dependencies or autoplay found by the scoped static check.
- Color-token checks passed. Minimum tested text ratio is 5.37:1 (light accent/active); minimum tested border ratio is 3.46:1 (dark border/surface). This is not a complete rendered WCAG audit or a screen-reader test.
- No `<img>` elements in baseline. Alternative-text check confirms there are no missing alt attributes; it does not validate an actual portrait. Repeat T-11 and review image rights/metadata if an image is added.
- T-14 is a limited pattern/element scan of src only. It does not establish the safety of Git history, real hosting credentials, permissions or all possible secrets. T-27 remains required. No forms, accounts or database by design, so input-validation/authentication tests are not applicable; storage error handling is T-24.
- Content checks compare source to the supplied draft inventory, not external certification. Owner must confirm claims and Russian/Kazakh wording (T-29). GitHub profile absent intentionally until verified, as FR-07 permits; portrait optional in FR-03. Calendar remains ongoing subject to owner confirmation. No unverified URLs were invented.

## Browser automation

Python Playwright runs on Chromium and Firefox; no Node/npm or production build is required. The runner starts a loopback-only static HTTP server on an available port and stops it afterwards. Tests exercise navigation, three-language content and metadata, `html lang`, both themes, persistence, 120 page/language/theme/width combinations across 320/375/768/1440, keyboard/skip link behavior, missing requests, disabled JS and blocked/invalid localStorage. Compatibility requires both engines before T-15 can pass. It measures loaded response body sizes (conservative for compressed transfer). This checks behavior, not native device or assistive technology equivalence. All browser checks remain pending from the initial run because Chromium page navigation returned `ERR_BLOCKED_BY_ADMINISTRATOR` and Playwright Firefox was not installed. The suite is generated and syntax-checked, but its browser assertions have not been end-to-end validated here. Infrastructure failures/unexpected runner exceptions leave rows pending; inspect console output before deciding a product defect. A failed assertion after execution records FAIL.

## How to run

From the repository root on Linux:

```bash
bash tests/run-qa.sh
```

It creates/reuses a virtual environment outside the repository, installs QA-only dependencies, installs Playwright browser binaries, starts the local server and updates CSV/results automatically. Initial downloads require network access and can take longer than three minutes. If `venv` is missing, install `python3-venv`; if browser system libraries are missing, follow Playwright's error message (e.g. use its `install-deps` command with appropriate administrator permissions). No need to run a second server for automation. Alternative: use `bash tests/run-qa.sh --static` to rerun source checks without downloading browsers; `bash tests/run-qa.sh --browser` runs browser checks only. For targeted regression use `--only T-08 T-09` with the desired mode. Runner uses pinned development-only dependency versions from this environment. Keep QA tools and downloaded browsers out of `src/` and do not publish the virtual environment. Browser installations may need an environment supported by Playwright; if the host cannot run Firefox, keep compatibility pending and use another permitted machine.

Manual local preview: `python3 -m http.server 8000 --bind 127.0.0.1 --directory src` then open `http://localhost:8000` in a normal browser. Use browser dev tools to emulate 375 px. For public deployment, after uploading to InfinityFree and verifying HTTPS, run `bash tests/run-qa.sh --public https://YOUR-ACTUAL-SUBDOMAIN/` (replace with actual URL; no URL yet). T-16 is only evaluated against a supplied public HTTPS origin; no public deployment result was invented.

## Manual checklist and actual observations

See `tests/manual-checklist.md`. T-27 (repository security), T-28 (independent peer), T-29 (language and factual review) and T-32 (visual/accessibility review) remain pending. Manual result fields may only be recorded after an actual check, by the person operating the runner. The guide requires a genuine other-person test. Do not substitute AI output or a hypothetical participant. A brief peer smoke test can be done rapidly, but complete language and security reviews may take longer. Do not claim completion merely because the allotted time has expired.

## Defects, risks and next session

No product defect was confirmed by the 13 executed source checks. The browser setup blocker is an infrastructure limitation, not a failed website test. Potential issues still requiring verification: responsive overflow/clipping, keyboard focus and contrast in rendered pages, storage persistence/fallback, translation quality, link behavior after hosting, cross-browser errors and actual public history/asset rights. GitHub contact is intentionally incomplete until the owner provides a verified profile. This is a missing optional-by-baseline item, not an invented link or broken-link defect. Do not change requirements or mark unresolved tests PASS. In Session 4 use actual failing test IDs and evidence, document a fix and rerun affected tests. At deployment rerun T-16 and final checks on the public website. Record real supervisor feedback separately in `docs/08_checkpoints.md` if received.
