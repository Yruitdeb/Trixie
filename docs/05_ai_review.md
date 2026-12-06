# T7 — Independent engineering review

Date: 2026-12-06 | AI reviewer: ChatGPT (GPT-6.2) | Stage: Session 6

## Scope and evidence boundary

Reviewed the instructor's TSIS #01 Submission Guide (pp. 1–4), Lesson 11 slides 10–35, 47–51, original course ZIP, Session 1 requirements/CSV, content inventory, AGENTS.md, design and editable diagrams; Session 2 source, README, licenses, revised design and first-usable-output evidence; Session 3 test CSV, runner and manual checklist; Session 4 bootstrap patch; Session 5 frontend patch, unit tests and candidate QA records. These are archived deliverables, not a clone of the actual GitHub repository. The operator's pasted actual run at 20:17:36 UTC+5 reports 27 PASS, 0 FAIL, 5 pending, but the individual local evidence files and commits are not available to the reviewer. The operator has not reported applying the Session 5 patch or rerunning it. No public URL has been supplied. No release approval, manual test, teacher checkpoint, or deployment is inferred.

### Baselines (do not combine results)

| Baseline | Source SHA-256 | Evidence |
|---|---|---|
| Session 2 archived source | `49e4d0c69daccc3b5f8cc7ea34c41137a2551022e9230f8287b65fec83537ccc` | Reviewer recomputed fingerprint: 9 files, 61,046 bytes |
| Operator's actual Session 3 run | `3363aba238124ef9d7c647f23ac488436671d5b483d65bac1da916111962cd26` | User-supplied summary: 27 PASS, 0 FAIL, 5 pending |
| Session 5 refactoring candidate | `1f8b6a996bd98851c7f776b7d7498c841a79b3b3e5a4c62ca7d72098e0d820de` | Archived candidate QA summary: 13 PASS, 19 pending; separate 6 mocked-DOM tests passed |

Reviewer resolved the original hash discrepancy: adding the empty `src/.gitkeep` from the original course template to the nine archived Session 2 files reproduces the operator hash exactly. Thus the reported run is consistent with the original source plus that empty scaffold file, not evidence of altered frontend code. The candidate reconstructed with the same `.gitkeep` hashes to `cc0ea25b84a9bb49b2ece69495606ba419f4f92dca34de58fc8715bb152300ea`. Do not apply the reported 27 passes to the refactored candidate without rerunning. The Session 4 infrastructure defect was reproduced and fixed in the archived patch; three isolated regression tests passed, but application to the live checkout is unconfirmed.

## Coverage assessment

| Area | Evidence and assessment |
|---|---|
| FR-01–FR-02; NFR-03 | Five pages and shared navigation; T-03–T-07 passed in operator report, 25 navigation paths, 15 page/locale combinations. |
| FR-03–FR-07 | All eight section markers present; T-02, T-17–T-21 reported PASS. 12 completed and 5 current course groups; project statuses and team attribution preserved. Portrait optional; GitHub conditional on confirmed URL; neither absence is a requirement failure. |
| FR-08–FR-10 | T-22–T-24 reported PASS; themes, storage reset, disabled JS and blocked storage verified on reported baseline. Candidate adds missing-dictionary/control guards; real browser rerun pending. |
| Language quality | 106 keys in each EN/RU/KK dictionary, 318 entries; 199 bound elements/attributes match English baseline according to QA records. Source inspection found only invariant names, locale codes, technology names and terminal path text outside visible translated strings; decorative prompt labels are aria-hidden. This supports structural completeness, not owner-confirmed wording or factual accuracy. T-29 pending. |
| NFR-01–NFR-02 | T-08/T-09 reported 120 page/width/language/theme combinations, T-10 keyboard checks, T-11 semantics and T-30 contrast tokens PASS. No portrait `<img>` to exercise; visual, zoom and independent-user tests T-28/T-32 pending. No WCAG certification or physical-device/screen-reader test claimed. |
| NFR-04–NFR-05 | T-14 limited source scan passed; T-12 local links checked; static code uses textContent and allowlisted attributes, local preference keys only, no authentication/forms/backend/analytics. Git history, permissions and public HTTPS not verified: T-27/T-16 pending. |
| NFR-06 | Reported page response-body sizes 40,266–42,534 bytes, within 500 KiB; archived source 61,046 bytes and candidate 62,483 bytes. No claim of measured compressed transfer or faster load. |
| NFR-07–NFR-08 | Shared CSS/scripts, centralized locales, no runtime dependency or build. T-15 reported both Chromium 143.0.7499.4 and Firefox 144.0.2, ten page/viewport combinations per engine; T-26 PASS. Candidate unit tests and static checks passed in Session 5, browser checks pending. |
| Traceability | Independently parsed archived CSVs: 10 FR, 8 NFR, 17 US, 17 AC; 32 tests; every AC mapped, no unknown AC references. Mapping is not full acceptance: AC-14 unexecuted on reported run; manual portions of AC-01/12/13 outstanding. |
| Automated markers | Eight `data-section` values; 15 language buttons across five pages; no mobile menu (wrapped nav), so menu marker is conditional and not applicable. UTF-8, viewport, titles and locale binding checked by archived T-13/T-26. |
| Repository compliance | Template names and generated working files are consistent with guide; five diagrams available, six AI exchanges once this package is added. Actual public repository name/visibility, complete history, release tag, submission metadata, final artifacts, full transcript evidence and genuine checkpoints not verified. |

## Required review decision table

The owner requested the AI to evaluate the recommendations on their behalf. The decisions below are **AI-recommended dispositions**, not a statement that the student has independently approved, implemented or verified them. They meet the required review decision categories in draft form (5 accepted, 1 corrected, 1 rejected). Retain the actual student decision if it differs; evidence must be updated after execution. Essential means release evidence or required functionality, not necessarily a verified frontend bug.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Revalidate the actual final source and ensure results match its hash. | accepted | Required traceability; original hash discrepancy resolved as empty template file; candidate still differs. | Session 3 pasted summary; Session 5 `candidate-qa-summary.txt`; `tests/qa_runner.py`; all automated tests pending for final checkout. |
| R-02 | Review actual public repository and history for private material/credentials. | accepted | Source-only scan cannot establish history safety. | `AGENTS.md`; `02_content_privacy.md`; T-14 limited PASS; T-27 pending. |
| R-03 | Complete release metadata, evidence and submission package; reconcile stale README. | accepted | Guide requires final artifacts and real checkpoints; archived README still says formal tests pending. | Guide pp. 1–4; `README.md`; `docs/diagrams/components.mmd`; template `submission.json`; release artifacts not supplied. |
| R-04 | Treat a successful T-16 hosted smoke test as sufficient proof of release identity. | corrected | Retain T-16 but also compare hosted deployable file bytes to the final local release, and verify the public root and record URL. T-16 checks behavior, not content identity. | `tests/qa_runner.py` function `deployed`; AC-14; T-16 pending. |
| R-05 | Complete independent usability and visual/zoom checks. | accepted | Required peer test is not replaceable by automation; automated focus/contrast checks are scoped. | T-10/T-30 reported PASS; T-28/T-32 pending; guide p. 3. |
| R-06 | Perform human multilingual and factual content review. | accepted | Dictionary equality is not linguistic or factual verification; official major/status still need confirmation. | `translations.js`; `02_content_privacy.md`; T-29 pending. |
| R-07 | Replace repeated static headers with a JS-only component or framework. | rejected | Would add unnecessary runtime dependency or remove native navigation when JS fails; repetition is an intentional trade-off. | Design decisions D-01/D-02; FR-10, NFR-07; T-24/T-26. |

## Detailed findings and verification plan

### R-01 — High / essential: final-source regression evidence
- Affected: `src/`, `docs/tests.csv`, `docs/04_testing.md`, `docs/evidence/qa/`, `tests/session05-refactor.patch`, `tests/qa_runner.py`.
- Requirements: FR-01–FR-10, NFR-01/02/06/07/08, AC-01–12/15–17; T6 and release definition of done.
- Observation: reported run exactly matches archived baseline plus empty template `.gitkeep`; candidate still differs. The runner invalidates old rows by source hash; blocked reruns on the same hash can preserve prior evidence, so check timestamps and limitations as well. Not a confirmed frontend failure.
- Correction: confirm patch application or safely retain local source if patch conflicts. Commit prior evidence before reruns. Run the entire QA suite on the final intended source, inspect every result and runner limitation, verify fingerprint and per-test evidence. Do not replace live results with candidate records.
- Verification: `bash tests/run-qa.sh`; read `docs/evidence/qa/summary.txt`, compare with `python3 tests/review_preflight.py`. All relevant automated tests must be current. Retain actual failures, investigate separately.

### R-02 — High / essential: actual public-repository privacy/security
- Affected: repository root, `.git` history, `src/`, `ai/`, `docs/evidence/`, `LICENSES.md`.
- Requirements: NFR-04, AC-13; guide p. 4; AGENTS.md.
- Observation: T-14 scans deployable files only; raw transcript/private prompt, access tokens and hosting credentials must not be published anywhere in tracked files/history. No live repo inspected; no leak alleged. Some AI exchange records contain marked redactions, as intended.
- Correction: use the read-only preflight for a limited pattern/path scan, then inspect actual history and permissions privately. Revoke any exposed credential before remediation; do not include secret values in evidence. Confirm only course-mandated identifiers appear in allowed metadata and no private attachments are tracked.
- Verification: T-27 based on actual review, T-14 rerun if source changes; inspect repository tree/history and licenses. A zero-match preflight is not a security guarantee or T-27 PASS.

### R-03 — High / essential: submission compliance and evidence integrity
- Affected: `README.md`, `submission.json`, `docs/06_deployment.md`, `docs/07_reflection.md`, `docs/08_checkpoints.md`, `docs/diagrams/components.mmd`, `ai/exchange-01.md`–`06.md`, `submission/`.
- Requirements: guide pp. 1–4, T7/T8, AGENTS.md acceptance criteria.
- Observation: original template contains unfilled metadata and demo/source stubs; no final submission files, public URL, or actual checkpoints supplied for review. Archived README retains obsolete instructions that formal tests are pending; `docs/diagrams/components.mmd` still labels the shared assets `app.js` and `styles.css`, although the revised design and source use `script.js` and `style.css`. Sessions 1–5 records contain substantive outputs but explicitly are not verbatim chat exports; planning prompt has privacy redactions. Guide requires exact prompts and complete responses, 400–600 word reflection and five submission files.
- Correction: synchronize README with actual test state and update the component diagram filenames; fill mandated metadata from verified repository/hosting URLs and actual platform; generate final reports from working sources and actual evidence; preserve verbatim permissible prompts/responses or explicitly label omissions and ask instructor how to provide restricted material safely. Do not publish transcript image/private prompt or fabricate approval. Record checkpoint status as pending/not held when appropriate. Tag `v1.0` only after all final files are committed; check form SHA and public visibility.
- Verification: preflight checks file presence and metadata shape, then manually inspect final PDFs/slides, real checkpoint records, release tag/SHA, links and form receipt. Presence alone is not completeness.

### R-04 — High / essential: deployment identity (corrected recommendation)
- Affected: `tests/qa_runner.py`, `docs/06_deployment.md`, `submission/04_Demo.txt`, `submission.json`.
- Requirements: NFR-05, AC-14, T8, guide HTTPS and release requirements.
- Observation: `deployed()` loads each named page and follows HTTPS links, checking errors, locales/themes and overflow; it does not explicitly test the bare root URL, compare hosted assets to local bytes, or bind its result to a URL-specific release fingerprint. A different compatible website version could satisfy the behavior checks. No deployed defect established.
- Correction: supplement, not replace, T-16. Open exact public root; compare every deployed source file (excluding `.gitkeep`) with the final local file bytes, accounting for any documented host transformations; record URL, commit and mismatch details, then run T-16. Repeat when deployment changes even if local source hash does not. Do not mark T-16 passed based solely on local tests.
- Verification: `bash tests/run-qa.sh --public 'https://YOUR-VERIFIED-SUBDOMAIN/'` after InfinityFree upload; compare HTTP responses and local file digests and record results; confirm desktop/mobile and all languages. No URL supplied yet.

### R-05 — High / essential: independent usability and visual accessibility
- Affected: `tests/manual-checklist.md`, `docs/tests.csv`, `docs/evidence/qa/`, HTML/CSS only if actual issue found.
- Requirements: NFR-01/02, AC-11/12, guide p. 3 and T6.
- Observation: reported T-08–T-11 and T-30 support responsive geometry, keyboard and color tokens; they do not establish visual appearance, zoom, real peer usability or screen-reader behavior. T-28 and T-32 pending.
- Correction: have a real second person navigate, switch language/theme and use mobile layout; capture genuine feedback. Inspect desktop/mobile in both themes, zoom to 200%, sample locales, focus, wrapping and clipping; disclose if assistive technology not used. Only change code for observed issues.
- Verification: T-28 and T-32 with dated actual observations; rerun T-08–T-11/T-30 if changes are made. No simulated tester or fabricated PASS.

### R-06 — Medium / essential: translation and factual review
- Affected: `src/translations.js`, five HTML pages, `docs/02_content_privacy.md`, `docs/tests.csv`.
- Requirements: FR-01/04/05/06, AC-01/04/05/06; T5.
- Observation: all three dictionaries have matching keys, and automated switches passed in the operator report; source scan found no obvious unbound prose outside invariant identity/technical tokens. Some draft content (major spelling, calendar status, course wording) is explicitly pending owner review. No claim that any particular translation is wrong.
- Correction: read all locales against inventory and verify names, statuses, technical vocabulary and privacy wording; correct only confirmed inaccuracies. Preserve English HTML baseline and key parity. Do not invent GitHub URL or portrait rights.
- Verification: T-29 with actual review; T-04–T-07/T-13/T-17–T-21/T-26 after any content change.

### R-07 — Low / optional: component extraction (rejected)
- Affected: five HTML pages, `src/script.js`, `docs/03_design.md`.
- Requirements: FR-10, NFR-07, AC-10/16; design D-01/D-02.
- Observation: static shared header is intentionally repeated; refactoring candidate makes it readable, while CSS and behavior are already shared.
- Proposed alternative: use a JS-only header or framework to remove markup duplication. Rejected because it would compromise graceful JS-disabled navigation or introduce unnecessary tooling. Keep static shell and use shared-shell consistency checks instead. Optional future offline generation could be considered separately, not needed for this release.
- Verification: T-03/T-24/T-26; keep unchanged unless a future approved architecture change is justified.

## Release conclusion

The archived implementation is a credible static portfolio with substantial reported automated verification. No confirmed frontend failure emerged from the available evidence. It is a **release candidate, not yet a verified release**: final-source QA, public deployment, actual repository security, peer/visual/linguistic review and submission compliance are unresolved. No frontend, test runner, requirements, actual results or previous evidence were changed during this review. The accompanying preflight is new read-only tooling; its outputs are advisory and do not assign PASS/FAIL to TSIS cases. Recommendation implementation and final acceptance remain unverified. The owner has asked the AI to propose the decisions, not to fabricate evidence or human review.
<!-- FINALIZATION_AMENDMENT -->

## Finalization follow-up (2026-12-06)

The committed refactored QA run at 20:47:43 UTC+5 was retrieved: 27 PASS, 0 FAIL, 5 pending; source hash cc0ea25b84a9bb49b2ece69495606ba419f4f92dca34de58fc8715bb152300ea. The portrait was added afterwards, so R-01 requires fresh evidence. R-03 documentation package was generated; R-04 public page reachability independently observed, hosted interaction and file identity require local checks. R-02, R-05 and R-06 remain subject to genuine verification. The disposition table is AI-proposed, not independent student approval.
