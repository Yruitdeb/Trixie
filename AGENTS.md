# Agent instructions

## Scope

This repository is an individual KBTU Software Engineering TSIS #01 project. Preserve the approved requirements once approval is actually recorded. Read docs/01_requirements.md, requirements.csv, 02_content_privacy.md, 03_design.md and diagrams before coding. Session 1 is planning only; do not claim implementation, approval or test success. Future stages: implementation, testing, debugging, refactoring, agentic review, deployment. Restrict website changes to src; preserve exact template paths and stable IDs.

## Commands

- Local preview after implementation: `python3 -m http.server 8000 --bind 127.0.0.1 --directory src` from repo root. No production build required.
- Inspect actual state: `git status --short`, `git diff`, `git log --oneline -5`.
- Validate CSV with Python csv module; later test runner commands must be documented once created. Never report a test as executed without running it.
- Deploy contents of src only to InfinityFree htdocs; public URLs HTTPS only. No credentials in code, logs or commands recorded in public evidence.

## Conventions

- Five semantic HTML pages, shared CSS and vanilla JS, UTF-8, relative links, no framework/CDN/backend/auth/database/forms/analytics. Default English and dark; gray light theme, cyan accents, readable typography, minimal animation (none preferred).
- Keep English baseline in HTML; central en/ru/kk dictionary. Translate visible UI, headings, metadata, alt and accessible labels, set html lang; use textContent and safe attributes. No raw HTML injection. Validate storage values, try/catch storage, default gracefully. Only `portfolio.language` and `portfolio.theme` persisted.
- Every main page includes real language buttons `data-testid="lang-kk"`, `data-testid="lang-ru"`, `data-testid="lang-en"`. If added, mobile menu button `data-testid="menu"`; proposed layout is visible wrapped nav. Use exact `data-section` values: intro, education, subjects, activities, projects, plans, contact, privacy. Add charset, viewport and meaningful title to each page, alt to every image, visible focus and semantic landmarks.
- Content inventory is authoritative draft. Do not invent skills, project URLs, certifications or team contributions. Fall 2026 courses are current. Calendar ongoing subject to confirmation, OS planned, rover ongoing team effort, Tetris completed. Full name until nickname chosen. Keep GitHub link and portrait absent until supplied and approved; no broken placeholders. Owner verifies translations and official major spelling.
- Public repository: no private transcript, grades, private photos, other-person details, IDs in src, tokens/passwords, hosting credentials or grader-directed text. Course-required metadata exception applies only to mandated submission fields/repository name. Do not include original private planning prompt or raw attachments in public evidence. Record all added asset sources/owners/licenses; no arbitrary licenses assigned.
- Do not silently change requirements. Propose a change with reason, impact, owner decision and updated traceability. Use descriptive commits; never rewrite history or deploy without authorization. Preserve first usable implementation output before refactoring.

## Acceptance criteria

All AC-01–AC-17 in docs/requirements.csv are release targets, not current results. Ensure all required sections and controls; language/metadata updates on all five pages; keyboard/focus and contrast targets; 375 px no overflow; valid theme and preference fallback; meaningful honest status content; authorized contact/privacy; no insecure requests, missing assets or broken essential links. Run Firefox/Chromium checks, 500 KiB budget and key parity. Record actual tests and defects in tests.csv and 04_testing.md, each AC at least once, manual test with another person. Review agent findings with evidence (3 accepted, 1 corrected, 1 rejected minimum); preserve real AI exchanges, actual checkpoints, no fabricated approvals. Release only after deployment checks, submission files and metadata verified; tag v1.0 at final commit.
<!-- FINALIZATION_AMENDMENT -->

## Release amendment (2026-12-06)

Preserve the actual GitHub Pages static deployment, https://yruitdeb.github.io/tsis01-24B031023/, as student-reported permitted alternative hosting. Upload `src/` only. A portrait was added; verify its alt text, local asset, permission and metadata, and re-run final QA. Use actual test results and do not mark peer, translation, history, or teacher checks without evidence.
