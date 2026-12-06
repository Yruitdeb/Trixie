# Requirements baseline

Status: proposed baseline, 2026-12-06; student and teacher approval not recorded. Stage 1 only. Source of truth for requirement IDs and acceptance criteria: [requirements.csv](requirements.csv).

## Target audience

Primary: recruiters and technical hiring managers in space, satellite, embedded systems and robotics companies, particularly those evaluating student internships and junior candidates. Secondary: engineering teams, peers and teachers. Visitors may use English, Russian or Kazakh, and phones or laptops.

## User goals

- Understand Yerdauit Yerlanuly's professional identity in seconds, without overstating industry experience.
- Find credible evidence of low-level programming, robotics, education and relevant skills; distinguish individual work, team work and future plans.
- Contact the owner via email or an approved GitHub profile, switch language and read comfortably in either theme.
- Enable the owner to maintain a lightweight portfolio without a backend or paid hosting.

## Scope

Five static pages: Home (intro), Education (education and subjects), Projects (projects and skills), About (activities and plans), Contact (contact and privacy). Required blocks use exact `data-section` values. English default, complete KK/RU/EN coverage, dark default and gray light theme, optional owner-provided grayscale portrait. Responsive, accessible, terminal-inspired design; no simulated command entry. The portfolio highlights student work, not claimed professional aerospace employment.

## Constraints

- Course: TSIS #01 Submission Guide, pp. 1–4; Lesson 11 slides 7, 10–13, 18–35, 49–53. Public repository named `tsis01-<StudentID>`, exact template paths, meaningful commits, final `v1.0` tag and 40-character SHA. Required student metadata is restricted to course submission/repository naming, not site content. Deadline 6 Dec 2026 23:59 UTC+5.
- Primary deployment: free InfinityFree subdomain with HTTPS; upload only contents of `src/` to `htdocs/`. GitHub Pages is optional preview, not a substitute without teacher approval.
- HTML/CSS/vanilla JS, UTF-8, no build/dependency runtime, no database or authentication; use browser storage only for preferences.
- Every main page: language controls with `data-testid="lang-kk"`, `lang-ru`, `lang-en`; update `<html lang>`; if controls are inside a mobile menu, its button must use `data-testid="menu"`. The proposed layout keeps controls visible, no menu required.
- Meaningful localized title, viewport and charset, alt on all images, no overflow at 375 px, HTTPS external resources, no missing assets or broken links.
- Do not publish private data, grades, restricted screenshots, private photos, secrets or grader-directed content. The transcript image and raw planning prompt are not public assets.
- No teacher checkpoint, test or deployment success may be claimed until it occurs.

## Risks

| Risk | Likelihood / impact | Mitigation |
|---|---|---|
| Inaccurate course/project claims | M / H | Owner verifies content inventory; current and planned items labeled. |
| Incomplete KK/RU translation | M / H | Central locale keys, compare key sets, owner reviews all pages. |
| Public exposure of personal data or credentials | M / H | Minimize content, inspect changes and history; redact AI evidence, never add transcript or tokens. |
| Mobile overflow with long translations | M / H | Wrap links and controls; check 375 px and other widths in each locale/theme. |
| Terminal style harms readability | M / M | High contrast, ordinary links, readable typography, visible focus, no blinking cursor. |
| Free hosting/HTTPS not ready before deadline | M / H | Set up InfinityFree early; verify HTTPS and every page after upload. |
| Missing GitHub URL or portrait | H / M | No guessed links or broken image; ask owner to provide and verify before release. |
| AI generates unnecessary dependencies or false evidence | M / H | Review diff, test real behavior, preserve actual AI outputs, no invented results. |

## Exclusions

Authentication, databases, server-side APIs, contact forms, analytics, ads, embedded third-party widgets, downloadable private CV/transcript, fake terminal shell, complex animation, paid domains, and unapproved team assets. No detailed timetable, private relationship details or personal gaming score. No additional languages in this release.

## Backlog and iterations

| Backlog | Deliverable / requirement IDs | Priority | Iteration | Exit evidence (planned) |
|---|---|---|---|---|
| B01 | Shared navigation and five pages (FR-02, FR-03, NFR-03) | High | 1 | AC-02,03 |
| B02 | Verified education and skills/projects (FR-04,05) | High | 1 | AC-04,05 |
| B03 | Activities, plans, contact/privacy (FR-06,07,NFR-04) | High | 1 | AC-06,07,13 |
| B04 | Complete locale switching (FR-01) | High | 1 | AC-01 |
| B05 | Dark/light theme (FR-08) | Medium | 1 | AC-08 |
| B06 | Preference persistence and graceful fallback (FR-09,10) | High | 2 | AC-09,10 |
| B07 | Responsive and accessible polishing (NFR-01,02) | High | 2 | AC-11,12 |
| B08 | Browser checks, security, HTTPS and hosting (NFR-05,08) | High | 2 | AC-14,17 |
| B09 | Performance and source organization (NFR-06,07) | Medium | 2 | AC-15,16 |
| B10 | Real tests, debugging, review, deployment and submission evidence | High | 2 | tests.csv; review; release evidence |

Iteration 1 goal: all core pages, truthful content, complete translations, navigation and theme switching; local prototype. Iteration 2 goal: persistence, fallbacks, accessibility, performance, tests/fixes, agentic review and InfinityFree deployment. Items are planned, not done. Priorities use high/medium, stable IDs must not be renumbered after baseline.

## Checkpoints and definition of done

Checkpoint 01 requirements and 02 design: request actual supervisor feedback before implementation where possible. Checkpoint 03 prototype after first output; 04 quality after testing and review; 05 launch after deployment. Record actual dates, decisions and evidence in `08_checkpoints.md`; if unavailable say so. Update backlog/criteria through explicit change records. No approvals inferred.

Release requires every AC mapped to at least one executed test; at least 12 total tests (17 ACs here, so at least 17 traceability rows); automated and manual testing with at least one other person, real fixes/retests, HTTPS checks, completed licensing and public privacy audit, owner-reviewed translations, all five submission files, committed submission.json and v1.0 tag. First implementation prompt/output saved in docs/evidence; six real AI exchanges; review includes at least 3 accepted, 1 corrected and 1 rejected suggestions with evidence. Reflection 400–600 words. Final report must match working sources.
<!-- FINALIZATION_AMENDMENT -->

## Hosting and content amendment (2026-12-06)

The student reports that GitHub Pages is permitted. The deployed release uses GitHub Actions publishing only `src/`; the same HTTPS and privacy requirements apply. The home portrait was added after the last committed refactored test run. It is optional under FR-03; verify it and its rights now. No requirement IDs or acceptance criteria have changed. Teacher checkpoint evidence remains unavailable.
