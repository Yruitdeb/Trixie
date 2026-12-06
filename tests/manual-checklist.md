# Manual verification checklist (unexecuted)

Record actual observations only. Use the short smoke test below to minimize active effort. Full verification is still required by the assignment; do not mark a partial check PASS for a broader case. Leave unverified cases blank in tests.csv. The independent tester may be a classmate or friend; no private name/contact is needed.

## T-28 — Another person (about 1–2 minutes of active smoke testing)

Open the local website (`python3 -m http.server 8000 --bind 127.0.0.1 --directory src`; browser `http://localhost:8000`). Ask another person to try the following, without coaching:

- [ ] Find Projects and identify an ongoing project.
- [ ] Find Contact and the email address.
- [ ] Change language and theme.
- [ ] At about 375 px (responsive browser view or physical phone on the deployed site), navigate again. Ask if anything is difficult to read or use.

Record date, actual tester role (e.g. classmate), observed tasks succeeded/failed, any difficulty and browser/device/width. Ask for real feedback; do not write a preselected PASS. Run from the repo root, replacing the example fields with truthful observations:

```bash
bash tests/run-qa.sh --record T-28 --result PASS --actual 'REPLACE with actual tester role, browser/width, completed tasks and observations'
```

Use FAIL instead if an expected task failed; use neither if not executed. This command creates dated text evidence and updates the CSV; optional screenshots may be added with consent. No separate screenshot is required to invent evidence.

## T-29 — Owner content review

- [ ] Read all five pages in EN, RU and KK, including navigation, metadata, status and privacy text; verify natural wording and Cyrillic/Kazakh rendering.
- [ ] Check KBTU major, current vs completed courses, project status, team attribution and skill levels against the content inventory.
- [ ] Confirm public contact, and verify portrait/GitHub URL only if supplied; do not invent missing details.
- [ ] Record language/content issues. If only some languages are reviewed, leave T-29 pending.

## T-27 — Actual repository and history

- [ ] Inspect `git status --short`, `git ls-files`, `git log --oneline --all`, and `git log --all --stat`; inspect changes and history for any sensitive content. The filename/commit listing is not a complete secret scan; examine relevant patches privately and use a secret scanner if available.
- [ ] No transcript, grades, private prompt, personal/hosting credentials, tokens, private photos or third-party material without permission. Only mandated student metadata outside src is exempt.
- [ ] Confirm asset sources/rights and LICENSES.md. Do not paste secrets into evidence, terminal transcripts or the chat. If detected, revoke exposed credentials and handle history remediation separately.

## T-32 — Visual/accessibility review

- [ ] At desktop and 375 px in dark/light, check text clipping, contrast, wrapping, overlap and readability; sample all languages.
- [ ] Zoom to 200%, use Tab/Enter, check focus visibility and skip link; use a screen reader if available and report if not used.
- [ ] Record actual limitations or failures. Automated checks are helpful but do not replace this visual inspection.

For any completed manual case, run `bash tests/run-qa.sh --record T-27 --result PASS --actual 'your actual observations'` (substitute T-29 or T-32 and PASS/FAIL). Never use the literal placeholder/example. The runner does not independently validate a human report. Record only what happened.

## Later: T-16 public hosting

- [ ] Use the deployed InfinityFree HTTPS URL; do not expose hosting credentials.
- [ ] Run the public test command in docs/04_testing.md and check screenshots/actual results. Verify desktop/mobile and all 3 locales, links and HTTPS.

## Defect handoff (Session 4)

For each FAIL: record test ID, page, language, theme, width/browser, expected vs actual, evidence, likely cause if known. Fix and commit separately, rerun relevant IDs, preserve original failure evidence in Git history. If no test fails, do not fabricate a bug.
