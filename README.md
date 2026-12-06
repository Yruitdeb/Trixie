# TSIS #01 — Personal engineering portfolio

## Student

Yerdauit Yerlanuly — third-year Computer Systems and Software student at Kazakh-British Technical University. Course: Software Engineering, TSIS #01. Required student ID/group belong in submission.json and the course submission, not the portfolio itself.

## Links

- GitHub repository: use this repository's actual public URL (not yet verified in this AI session).
- Live site: InfinityFree HTTPS URL pending deployment.
- Professional contact: yruitdeb@gmail.com; GitHub profile link pending owner confirmation.

## Scope

Five-page, terminal-inspired static personal portfolio for embedded, robotics and space-industry recruiters. EN (default), RU, KK; dark and gray light themes; responsive accessible layout; truthful project and learning statuses. No database, authentication, forms or tracking. Session 2: first source version generated. Formal tests, deployment and release remain pending.

## How to run

From repository root run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory src
```

Open the local development address shown by the server in a browser. This loopback-only HTTP server is for development, not a public deployment. Stop with Ctrl+C. No production build is expected; upload contents of src (not the folder itself) to InfinityFree htdocs. Do not upload docs, ai, submission or git metadata.

Planning CSV check (Python standard library):

```sh
python3 -c "import csv; from collections import Counter; print(Counter(r['type'] for r in csv.DictReader(open('docs/requirements.csv', encoding='utf-8'))))"
```

Expected baseline counts: 10 FR, 8 NFR, 17 US, 17 AC. Future test commands and actual results belong in docs/04_testing.md; do not claim they exist yet.

## Repository map

```text
README.md / AGENTS.md / LICENSES.md / submission.json
src/                  static deployable site (first implementation)
docs/                 requirements, privacy, design, testing, review, deployment,
                      reflection, checkpoints; requirements.csv and tests.csv
  diagrams/           editable sitemap, UML and wireframes
  evidence/           real implementation prompt/output, screenshots and test evidence
ai/                   six or more actual AI exchange records
submission/           final five course submission artifacts
```

## Conventions and acceptance criteria

UTF-8, relative internal links, shared CSS/JS, no generated build committed unless design is explicitly changed. Stable IDs in docs/requirements.csv; every AC must trace to executed tests.csv rows. See docs/03_design.md and AGENTS.md for exact marker rules. Final release requires all content markers, complete language switch, no overflow at 375 px, accessibility checks, no broken essential links, public HTTPS, manual test with another person and honest evidence. Keep meaningful commits; tag v1.0 only after final verification and submission.json completion. Group must use the exact course form format. Never commit secrets or private data, including raw transcript images and private AI prompts.

## First implementation (Session 2)

The five HTML pages share `src/style.css`, `src/translations.js`, and `src/script.js`; `src/assets/favicon.svg` is an original local SVG. These root-level names follow the implementation prompt, superseding the proposed nested CSS/JS paths only. The English baseline is readable without JS; language and theme are progressive enhancements. The profile portrait and verified GitHub URL remain absent until supplied. Review translations before release. The preliminary static check results and browser limitation are recorded in `docs/evidence/implementation-checks.md`. Formal tests remain pending. The exact text prompt and frozen source archive are in `docs/evidence/`.
<!-- FINALIZATION_AMENDMENT -->

## Final documentation and deployment (2026-12-06)

The earlier sections describe historical planning and implementation. Current public portfolio: https://yruitdeb.github.io/tsis01-24B031023/. Repository: https://github.com/Yruitdeb/tsis01-24B031023. GitHub Pages is used with student-reported permission; `.github/workflows/deploy.yml` uploads `./src`. The portrait now exists at `src/assets/profile.jpg`; the public email is the contact method. Run `bash tests/run-qa.sh` for local verification and `bash tests/run-qa.sh --public https://yruitdeb.github.io/tsis01-24B031023/` for hosted checks. Latest actual evidence: `docs/evidence/qa/summary.txt` and `docs/tests.csv`; see `docs/06_deployment.md` and `docs/evidence/finalization/` for release checks. The five final-format files are in `submission/`. No teacher or peer approval is inferred. Tag v1.0 only after reviewing current evidence and committing all final files.
