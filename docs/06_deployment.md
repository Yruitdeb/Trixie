# Deployment and launch evidence

Date: 2026-12-06 (UTC+5). Hosting: GitHub Pages using GitHub Actions. The student reported that GitHub Pages is allowed for the assignment; the original lecture named InfinityFree. No instructor approval document was supplied. Repository: https://github.com/Yruitdeb/tsis01-24B031023. Public HTTPS URL: https://yruitdeb.github.io/tsis01-24B031023/.

## Actual deployment sequence

1. Initial branch-root/Jekyll publication rendered README at the root. Student's curl output showed Jekyll v3.10.0 and the wrong title. The portfolio was accessible at `/src/index.html`.
2. Workflow initially contained shell commands and a heredoc delimiter, causing a failed run at `fa8ab0f`. The corrected YAML at `776cfbfbd4f7ee094dc39ee241aab27d2344909f` uses GitHub Actions and uploads `./src` only.
3. Student's screenshot shows a successful corrected workflow (19 seconds) at `776cfbf`. The student subsequently confirmed that the correct homepage works.
4. During final documentation, all five public HTTPS pages were independently opened as text via web retrieval. Home showed the introduction, controls, profile image reference and featured work; Education displayed completed/current subjects; Projects displayed project statuses; About displayed activities and plans; Contact showed email and privacy. This is a public reachability/content check, not an interactive Playwright test, image decoding check or proof of exact file identity.

## Evidence

- `docs/evidence/deployment/workflow-success.png` — actual student-provided Actions screenshot (failed and successful runs).
- `docs/evidence/deployment/initial-wrong-homepage.png` — actual screenshot of the Jekyll/README issue.
- `docs/evidence/finalization/public-check.md` — public repository and page verification, source URLs and limitations.
- `docs/evidence/qa/summary.txt` — latest committed refactored baseline QA evidence (20:47:43 UTC+5, before portrait), fingerprint `cc0ea25b84a9bb49b2ece69495606ba419f4f92dca34de58fc8715bb152300ea`.

## Final release gate

Run the local QA suite on the portrait-bearing release, then `bash tests/run-qa.sh --public https://yruitdeb.github.io/tsis01-24B031023/`. Compare deployed file bytes against local `src/` using `tests/final_release_check.py`. T-16 remains pending until the actual hosted browser run is recorded. Review T-27, T-28, T-29, T-32 and portrait permission. Do not infer these from page reachability. Tag `v1.0` only on the final committed repository and use `git rev-parse v1.0` in Microsoft Forms. The successful workflow commit above is evidence, NOT the final release SHA.
<!-- FINALIZATION_AMENDMENT -->

## Local final verification (actual run)

Actual final release check: 2026-12-06T22:53:13+05:00

Source SHA-256: 1b04c0b704bde5e994d77163f85a647d0f56c86e4be02698ad4d23bbe176dc1b

Current evidence: 28 PASS | 0 FAIL | 4 pending (32 total)

Stale or absent evidence not counted: none

Public byte comparison (including root): 11/11 exact matches

Current per-test results: T-01 PASS, T-02 PASS, T-03 PASS, T-04 PASS, T-05 PASS, T-06 PASS, T-07 PASS, T-08 PASS, T-09 PASS, T-10 PASS, T-11 PASS, T-12 PASS, T-13 PASS, T-14 PASS, T-15 PASS, T-16 PASS, T-17 PASS, T-18 PASS, T-19 PASS, T-20 PASS, T-21 PASS, T-22 PASS, T-23 PASS, T-24 PASS, T-25 PASS, T-26 PASS, T-27 PENDING, T-28 PENDING, T-29 PENDING, T-30 PASS, T-31 PASS, T-32 PENDING

Pending tests: T-27, T-28, T-29, T-32

Failed tests: none

Byte comparison is not T-16. Only runner evidence establishes T-16. Peer, teacher and permission facts require real human evidence.

See `docs/evidence/finalization/final-release-check.txt` for individual asset comparisons.
