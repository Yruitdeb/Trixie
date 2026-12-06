---
id: 1
date: 2026-12-06
tool: ChatGPT
model: GPT-6.2
stage: planning
---
## Prompt summary

Student provided the workflow, personal portfolio content, styling and multilingual preferences, course transcript image, course guide, lecture and template; requested 13 files for planning and design only.

## Exact prompt

Public evidence copy: original message text transcribed below, with explicit privacy redactions. No transcript image or restricted source attachments reproduced. Original chat and separate private text copy retain the unredacted wording. Do not commit the private copy. The redactions are intentional, not presented as an exact unredacted transcript; ask the instructor how to provide private evidence if needed.

````text
this is an ai assisted project. That is why i am going to use this chat for said reasons.

First of all here is the workflow we are going to follow:

1. **Initialize the project**

   Extract the template, rename the directory, create a public GitHub repository and commit the initial structure.
2. **AI session 1 — Planning and design**

   Provide AI with the assignment requirements and your personal information. Generate the requirements, user stories, backlog, privacy documentation, wireframes and UML diagrams.
3. **AI session 2 — Implementation**

   Generate the first website version based on the approved requirements where approval exists. Save the exact prompt and first usable output.
4. **AI session 3 — Testing**

   Ask AI to create automated tests and a manual testing checklist. Execute the tests and record actual results.
5. **AI session 4 — Debugging**

   Provide the actual problems discovered during testing. Fix them and rerun the relevant tests.
6. **AI session 5 — Refactoring**

   Improve code organization, responsiveness, translations, accessibility and maintainability.
7. **AI session 6 — Agentic review**

   Ask AI to review the complete repository against the assignment requirements. Evaluate its suggestions and implement justified improvements.
8. **Deployment**

   Upload the contents of `src/` into InfinityFree's `htdocs/` directory. Verify HTTPS and test the public website.
9. **Documentation and final submission**

   Complete the reports, presentation, reflection and metadata. Commit the final version, create the release tag and submit Microsoft Forms.

i already created the projcet and initalized the structure, now we are gonig through AI session 1

My name is Yerdauit Yerlanuly, [REDACTED: undecided aliases].

[REDACTED: student ID]

[REDACTED: class timetable]

i study at Kazakh-British Technical University

My major is CSS(computer Systems and Software)

i am at my 3rd year of study.

i finished school 54 in Astana and graduated at 2024&#x20;

i am a space lover and wanna work in space companies in future. I also like embedded systems and want to participate in the development of a satellite. I am a member of KBTU engineering(KunTech) club and we are currently developing Mars Rover.

also, i've sent you information about completed subjects. The ones from 2026-2027 are the ones i am currently studying.

You do not have to include every course from transcript, only ones that might interest my future recruiters.

Do not present unfunushed coures as completed.

I have experience in C++, Pascal, Nasm, Java, Python, a bit of C.

Development: HTML, CSS

Operating System: Linux(primary, debian 13(trixie)), Windows

Tools: Git, Github, Hydra, GDB, Vim,&#x20;

Cybersecurity: Reverse Engineering Fundamentals.&#x20;

Mathematics and engineering. Deep understanding of Calculus, DE, circuit analysis, mathematical simulations in CAD.

I wrote tetris in nasm, reverse engineered simple CTFs, writingcalendar in nasm. Planning to combine both C and nasm and create operating system, I am a member of Software part of Mars Rover project. Have worked with esp, arduino, raspberry, jetson, pixhawk.

I am interested in Reverse engineering, mathematics, space exploration, played KSP xd, reading, gaming[REDACTED: gaming rating].

I really like to walk and listen to some music or podcasts, knitting[REDACTED: relationship detail]

I am plannig to further enhance my experience with Embedded programming, Study how rocket engines work.

I spend many time in terminal and would like web page to be terminal inspired. but i don't like green, better to use cyan, black, and grey(instead of white, because white makes eyes tired faster).

i want it to be minimalist, and work both on phones and laptops.

it should contain multiple pages.

only a little animation(or ever without it, i really like minimalistic style)

It is going to contain black and white profile picture( i will insect in myself)

The default language is English, but should support also Russian, and Kazakh.

I want it to contain dark and light theme. But make light theme with grey colors if possible

My target audience are job recruiters, and i want to apply space jop vacancies.

it's purpose is to introduce myself.

No database or authentication. It will most probable be hosted in git pages or Infinity free.

Contact method is my git. and email: yruitdeb@gmail.com

no private informaiton like phone number, address,

Two agile iteractions: core functionality, then quality improvements and deployment.&#x20;



Once i provide this information, the first session(you right now) should produce the following files.

|   |
| - |

File

|   |
| - |

Generated content

|   |
| - |

`docs/01_requirements.md`

|   |
| - |

Audience, goals, scope, constraints, risks, exclusions, backlog

|   |
| - |

`docs/requirements.csv`

|   |
| - |

Functional requirements, non-functional requirements, user stories and acceptance criteria

|   |
| - |

`docs/02_content_privacy.md`

|   |
| - |

Content inventory, privacy classification, permissions and ethical risks

|   |
| - |

`docs/03_design.md`

|   |
| - |

Architecture, navigation, language switching, storage and design decisions

|   |
| - |

`docs/diagrams/sitemap.mmd`

|   |
| - |

Website sitemap

|   |
| - |

`docs/diagrams/use-case.puml`

|   |
| - |

Use-case diagram

|   |
| - |

`docs/diagrams/components.mmd`

|   |
| - |

Component diagram

|   |
| - |

`docs/diagrams/wireframe-desktop.svg`

|   |
| - |

Desktop wireframe

|   |
| - |

`docs/diagrams/wireframe-mobile.svg`

|   |
| - |

Mobile wireframe

|   |
| - |

`README.md`

|   |
| - |

Project overview and instructions

|   |
| - |

`AGENTS.md`

|   |
| - |

Instructions for future AI coding sessions

|   |
| - |

`LICENSES.md`

|   |
| - |

Initial source and licensing inventory

|   |
| - |

`ai/exchange-01.md`

|   |
| - |

Record of this AI interaction
````

## Complete response

The substantive AI response is the planning package generated in this exchange. It proposes a five-page static engineering portfolio with English default, Russian/Kazakh translations, cyan/charcoal terminal styling and a gray light theme. InfinityFree is the primary release host per the lecture, not GitHub Pages alone. Requirements: 10 FR, 8 NFR, 17 US, 17 AC; two iterations. The output is a proposed baseline, not an approval or implementation. The following embedded snapshots preserve all twelve non-log output files exactly as generated, with SHA-256 hashes for verification. This log is the thirteenth file; it is not recursively embedded. Chat delivery message is summarized here; the live chat is the authoritative transcript of conversational text.

### `AGENTS.md`

SHA-256: `2df2cebb0ddfb65686f4061040a66e7a2b17d7c97226dd4e094a672ad5120270`

````text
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
````

### `LICENSES.md`

SHA-256: `0d6ab888b4c581b73639fb904d78d268b5e7150387d8ddd25fedbcc52af8b951`

````text
# Sources and licenses

Initial inventory — 2026-12-06, planning stage. This is not a grant of an open-source license. Do not assume public GitHub visibility permits reuse.

| Item | Source | Owner | License |
| --- | --- | --- | --- |
| Course repository scaffold | Instructor-provided TSIS #01 template ZIP | Course template authors / KBTU (exact rights holder unverified) | No explicit license identified in archive; supplied for coursework, confirm before redistribution beyond course purpose. |
| Course guide and lecture | Instructor-provided assignment PDFs; reference only, not copied as site assets | Course authors / KBTU | No explicit license verified; do not commit raw PDFs. |
| Biographical facts and selected course titles | Student-provided description and transcript-derived titles; raw image excluded | Yerdauit Yerlanuly (personal facts); course title source KBTU | Student authorizes selected facts for portfolio; no blanket license for transcript. |
| Planning prose, translations, diagrams and SVG wireframes | Generated in ChatGPT planning session, based on student requirements | Student project materials, AI-assisted | No third-party component copied; project license not selected; owner review required. |
| Profile portrait (planned, not included) | Owner to provide | Photographer / rights holder to confirm | Permission and applicable license pending; do not publish before confirmation. |
| System fonts | Visitor device installed fonts; no bundled font files | Respective font vendors | OS-provided, no font redistribution in project. |
| Website source / third-party components | No implementation or external dependencies included in this session | To be recorded in implementation | Pending; record actual sources and license terms. |

No stock images, third-party logos, icon sets, certificates, copied site components, external fonts or rover team assets included. Before release update this inventory for every reused photo, icon, code component and dependency, including attribution and permission where needed. Do not add an MIT or other project license without owner choice.
````

### `README.md`

SHA-256: `317a24744f13b0b14c2c1fcd408b3cc8e472df4e6551842956d1014ee76d8da9`

````text
# TSIS #01 — Personal engineering portfolio

## Student

Yerdauit Yerlanuly — third-year Computer Systems and Software student at Kazakh-British Technical University. Course: Software Engineering, TSIS #01. Required student ID/group belong in submission.json and the course submission, not the portfolio itself.

## Links

- GitHub repository: use this repository's actual public URL (not yet verified in this AI session).
- Live site: InfinityFree HTTPS URL pending deployment.
- Professional contact: yruitdeb@gmail.com; GitHub profile link pending owner confirmation.

## Scope

Five-page, terminal-inspired static personal portfolio for embedded, robotics and space-industry recruiters. EN (default), RU, KK; dark and gray light themes; responsive accessible layout; truthful project and learning statuses. No database, authentication, forms or tracking. Planning stage only: source implementation, tests, deployment and final release remain pending.

## How to run

After Session 2 creates `src/index.html`, from repository root run:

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
src/                  static deployable site (implementation pending)
docs/                 requirements, privacy, design, testing, review, deployment,
                      reflection, checkpoints; requirements.csv and tests.csv
  diagrams/           editable sitemap, UML and wireframes
  evidence/           real implementation prompt/output, screenshots and test evidence
ai/                   six or more actual AI exchange records
submission/           final five course submission artifacts
```

## Conventions and acceptance criteria

UTF-8, relative internal links, shared CSS/JS, no generated build committed unless design is explicitly changed. Stable IDs in docs/requirements.csv; every AC must trace to executed tests.csv rows. See docs/03_design.md and AGENTS.md for exact marker rules. Final release requires all content markers, complete language switch, no overflow at 375 px, accessibility checks, no broken essential links, public HTTPS, manual test with another person and honest evidence. Keep meaningful commits; tag v1.0 only after final verification and submission.json completion. Group must use the exact course form format. Never commit secrets or private data, including raw transcript images and private AI prompts.
````

### `docs/01_requirements.md`

SHA-256: `1cf765e52855885bf4387b41c6e36f231260558b2e1fbe3d7476b0a280779f6a`

````text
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
````

### `docs/02_content_privacy.md`

SHA-256: `389bfc404fda7b68909324c4fe0bcd8894fdd465bed352dce91fc855f74c1703`

````text
# Content, privacy and ethics

Status: proposed content for owner review. All claims below are from the student's self-description and supplied course list, not independently certified. The following is a trilingual content inventory and draft copy; names and technical terms may remain unchanged. Owner must verify translations, factual claims and permissions before publication.

## Content inventory (kk, ru, en)

| Page / block | English (default) | Russian | Kazakh | Source / status |
|---|---|---|---|---|
| Home / intro | Yerdauit Yerlanuly — third-year Computer Systems and Software (CSS) student interested in embedded systems, low-level programming and space technology. | Yerdauit Yerlanuly — студент 3-го курса направления «Компьютерные системы и программное обеспечение» (CSS). Интересуюсь встраиваемыми системами, низкоуровневым программированием и космическими технологиями. | Yerdauit Yerlanuly — «Компьютерлік жүйелер және бағдарламалық қамтамасыз ету» (CSS) бағытының 3-курс студенті. Ендірілген жүйелерге, төмен деңгейлі бағдарламалауға және ғарыш технологияларына қызығамын. | Owner, public; name spelling unchanged until owner supplies Cyrillic version. |
| Education / education | Kazakh-British Technical University (KBTU), CSS, third year. Graduated from School No. 54 in Astana in 2024. | Казахстанско-Британский технический университет (КБТУ), CSS, 3-й курс. Окончил школу № 54 в Астане в 2024 году. | Қазақстан-Британ техникалық университеті (ҚБТУ), CSS, 3-курс. 2024 жылы Астана қаласындағы № 54 мектепті бітірдім. | Owner, public; verify official program naming. |
| Projects / projects | Tetris in NASM — completed personal project. | Тетрис на NASM — завершённый личный проект. | NASM тіліндегі тетрис — аяқталған жеке жоба. | Owner; no repository link supplied. |
| Projects / projects | Calendar in NASM — in progress. | Календарь на NASM — в разработке. | NASM тіліндегі күнтізбе — әзірлену үстінде. | Owner; wording suggests ongoing, confirm. |
| Projects / projects | Reverse engineering — solved simple CTF challenges; fundamentals. | Реверс-инжиниринг — решил простые задания CTF; базовые навыки. | Кері инженерия — қарапайым CTF тапсырмаларын орындадым; бастапқы дағдылар. | Owner; no unauthorized targets or restricted write-ups. |
| Projects / projects | Mars Rover — ongoing team project; member of the KunTech software team. Experience working with ESP, Arduino, Raspberry Pi, Jetson and Pixhawk. | Mars Rover — текущий командный проект; участник команды разработки ПО KunTech. Опыт работы с ESP, Arduino, Raspberry Pi, Jetson и Pixhawk. | Mars Rover — жалғасып жатқан командалық жоба; KunTech бағдарламалық қамтамасыз ету командасының мүшесімін. ESP, Arduino, Raspberry Pi, Jetson және Pixhawk платформаларымен жұмыс тәжірибем бар. | Owner; do not imply all hardware was used on rover or claim specific subsystem ownership. |
| Projects / projects | Operating system using C and NASM — planned personal project. | Операционная система на C и NASM — запланированный личный проект. | C және NASM негізіндегі операциялық жүйе — жоспарланған жеке жоба. | Owner, planned, no implementation claim. |
| Projects / skills | Programming experience: C++, Pascal, NASM, Java, Python; basic C. Web: HTML, CSS. OS: Debian 13 (primary), Windows. Tools: Git, GitHub, GDB, Vim, Hydra. Reverse engineering fundamentals. | Опыт программирования: C++, Pascal, NASM, Java, Python; базовый C. Веб: HTML, CSS. ОС: Debian 13 (основная), Windows. Инструменты: Git, GitHub, GDB, Vim, Hydra. Основы реверс-инжиниринга. | Бағдарламалау тәжірибесі: C++, Pascal, NASM, Java, Python; C негіздері. Веб: HTML, CSS. ОЖ: Debian 13 (негізгі), Windows. Құралдар: Git, GitHub, GDB, Vim, Hydra. Кері инженерия негіздері. | Owner; no proficiency certification or offensive capability claims. Hydra is optional for recruiter focus. |
| Projects / skills | Mathematics and engineering interests: calculus, differential equations, circuit analysis and mathematical simulations in CAD. | Математика и инженерия: математический анализ, дифференциальные уравнения, анализ электрических цепей и математическое моделирование в CAD. | Математика және инженерия: математикалық талдау, дифференциалдық теңдеулер, электр тізбектерін талдау және CAD жүйелеріндегі математикалық модельдеу. | Owner self-assessed; not a claim of completed current courses or CAD certification. |
| About / activities | Member of KBTU engineering club KunTech, contributing to a Mars Rover team. Interests: space exploration, mathematics, reverse engineering, Kerbal Space Program, reading, walking, music, podcasts, knitting and gaming. | Участник инженерного клуба КБТУ KunTech, работаю в команде Mars Rover. Интересы: космос, математика, реверс-инжиниринг, Kerbal Space Program, чтение, прогулки, музыка, подкасты, вязание и игры. | ҚБТУ-дың KunTech инженерлік клубының мүшесімін, Mars Rover командасында жұмыс істеймін. Қызығушылықтарым: ғарыш, математика, кері инженерия, Kerbal Space Program, кітап оқу, серуендеу, музыка, подкасттар, тоқу және ойындар. | Owner; no private relationship details or third-party images. |
| About / plans | I aim to work in the space industry, contribute to satellite development, deepen embedded programming skills and learn how rocket engines work. | Хочу работать в космической отрасли, участвовать в разработке спутников, углубить знания во встраиваемом программировании и изучить принципы работы ракетных двигателей. | Ғарыш саласында жұмыс істеп, жерсерік жасауға қатысқым келеді, ендірілген бағдарламалау дағдыларымды дамытып, зымыран қозғалтқыштарының жұмыс істеу принциптерін зерттегім келеді. | Owner, future goals only. |
| Contact / contact | Email: yruitdeb@gmail.com. GitHub: add only an owner-confirmed public profile URL. | Электронная почта: yruitdeb@gmail.com. GitHub: только подтверждённая владельцем ссылка на открытый профиль. | Электрондық пошта: yruitdeb@gmail.com. GitHub: тек иесі растаған ашық профиль сілтемесі. | Email authorized; URL pending. Instructions about pending link are not website copy. |
| Contact / privacy | This static portfolio has no accounts, forms or site-operated analytics. Language and theme are stored locally in your browser. The hosting provider may process standard request data; email and GitHub are external services with their own policies. | На этом статическом сайте нет аккаунтов, форм и собственной аналитики. Язык и тема сохраняются локально в браузере. Хостинг-провайдер может обрабатывать стандартные данные запросов; почта и GitHub — внешние сервисы со своими правилами. | Бұл статикалық сайтта аккаунттар, формалар және сайттың жеке аналитикасы жоқ. Тіл мен тақырып браузерде жергілікті сақталады. Хостинг провайдері сұраулардың стандартты деректерін өңдеуі мүмкін; пошта мен GitHub — өз ережелері бар сыртқы қызметтер. | Proposed architecture; verify after implementation, avoid claiming host collects nothing. |

### Selected learning portfolio (subjects)

Selection is recruiter-focused, not a full transcript. Semester groupings follow the supplied image. Courses in past terms are treated as completed per owner description, subject to confirmation; no grades or original transcript reproduced. Short descriptions are neutral subject summaries, not assertions of mastery.

| Status | English | Russian | Kazakh |
|---|---|---|---|
| Completed | Calculus 1 & 2 — calculus foundations | Математический анализ 1 и 2 — основы матанализа | Математикалық талдау 1 және 2 — талдау негіздері |
| Completed | Linear Algebra for Engineers — vectors and matrices | Линейная алгебра для инженеров — векторы и матрицы | Инженерлерге арналған сызықтық алгебра — векторлар мен матрицалар |
| Completed | Discrete Structures — discrete mathematics | Дискретные структуры — дискретная математика | Дискретті құрылымдар — дискретті математика |
| Completed | Programming Principles I & II — programming foundations | Принципы программирования I и II — основы программирования | Бағдарламалау принциптері I және II — бағдарламалау негіздері |
| Completed | Algorithms and Data Structures — algorithmic problem solving | Алгоритмы и структуры данных — алгоритмические задачи | Алгоритмдер және деректер құрылымдары — алгоритмдік есептер |
| Completed | Databases — data organization | Базы данных — организация данных | Дерекқорлар — деректерді ұйымдастыру |
| Completed | Physics I — physics foundations | Физика I — основы физики | Физика I — физика негіздері |
| Completed | Statistics — statistical reasoning | Статистика — статистический анализ | Статистика — статистикалық талдау |
| Completed | Enumerative Combinatorics — counting methods | Перечислительная комбинаторика — методы подсчёта | Санамалау комбинаторикасы — санау әдістері |
| Completed | Object-Oriented Programming and Design — software modeling | Объектно-ориентированное программирование и проектирование — моделирование ПО | Объектіге бағытталған бағдарламалау және жобалау — БҚ модельдеу |
| Completed | Operating Systems and System programming — system software | Операционные системы и системное программирование — системное ПО | Операциялық жүйелер және жүйелік бағдарламалау — жүйелік БҚ |
| Completed | Web Development — web fundamentals | Веб-разработка — основы веба | Веб-әзірлеу — веб негіздері |
| Current, Fall 2026 | Autonomous Mobile Robot — mobile robotics | Автономный мобильный робот — мобильная робототехника | Автономды мобильді робот — мобильді робот техникасы |
| Current, Fall 2026 | Computer Architecture — computer organization | Архитектура компьютеров — организация компьютеров | Компьютер архитектурасы — компьютердің құрылымы |
| Current, Fall 2026 | Differential Equations — mathematical models | Дифференциальные уравнения — математические модели | Дифференциалдық теңдеулер — математикалық модельдер |
| Current, Fall 2026 | Foundations of Electrical Engineering I — circuit foundations | Основы электротехники I — основы электрических цепей | Электротехника негіздері I — электр тізбектерінің негіздері |
| Current, Fall 2026 | Software Engineering — development processes | Программная инженерия — процессы разработки | Бағдарламалық инженерия — әзірлеу процестері |

Status labels: Completed / Завершено / Аяқталған; In progress / В процессе / Орындалу үстінде; Planned / Запланировано / Жоспарланған; Current courses / Текущие дисциплины / Ағымдағы пәндер. Page labels: Home / Главная / Басты бет; Education / Образование / Білім; Projects / Проекты / Жобалар; About / Обо мне / Мен туралы; Contact / Контакты / Байланыс. Translate all remaining UI labels, metadata, skip links, theme state and portrait alt text during implementation.

## Public / private / omitted

| Information | Classification | Publication decision |
|---|---|---|
| Full name, university, major, year, school, graduation year | Public | Portfolio; owner explicitly supplied for this purpose. |
| Selected subjects, skills, project statuses, club membership, career plans and general hobbies | Public | Use accurate, concise wording from inventory. |
| Email and owner-confirmed GitHub URL | Public | Email authorized; URL pending; don't infer handle from email. |
| Nickname choices | Omitted until decided | Do not choose identity for owner; use full name or neutral brand. |
| Student ID and class group | Private for website; mandatory course metadata | Keep out of src. Required repository name and submission.json are course-mandated public exceptions; do not repeat elsewhere unnecessarily. |
| Transcript image, grades, full academic record and private documents | Private | Never commit or deploy source image; use only selected course titles. |
| Relationship details, gaming rating | Omitted | Not necessary for professional portfolio. |
| Phone, home address, birth date, credentials, keys, tokens | Private | Never publish, even in AI evidence or history. |
| Owner portrait | Private until public-use approval | Owner supplies a grayscale image voluntarily; remove metadata; use only with rights and public approval. Omit safely if absent. |
| Team photos, technical files, third-party personal information | Private until explicit permission | No publishing without permission and license; no unapproved rover files. |

## Permissions

Text: owner is source of biographical facts; AI drafted wording and translations for review. Portrait: source, photographer/rights holder, permission and license pending. No stock photos, logos, certificates, third-party icons, team images or external code planned. If added later record source, owner, license, attribution and permission in LICENSES.md before commit. Course files are references, not distributable assets. Use system fonts and simple original CSS shapes. Do not infer that a public repository is licensed for reuse.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | Control / verification |
|---|---|
| Oversharing / public history | Review diff and history; omit student records, private prompt details and EXIF; deploy only src. Public email may receive spam; owner accepts publication choice. |
| Copyright and team confidentiality | Use owner-approved assets only; no unauthorized project code, logos, screenshots or CTF material; record permissions. |
| False claims | Separate completed, current, ongoing and planned; confirm course status, hardware experience, role and school/program spelling; no invented project links, metrics, titles or certifications. |
| Bias or mistranslation | Keep equivalent content across locales, avoid exaggerated expertise and stereotyped language; native/owner review especially Kazakh. |
| Account security | No secrets or FTP/GitHub credentials in any file or history, use account security controls and HTTPS; if a secret leaks revoke it immediately and remove from history. |
| Third-party data | No trackers, external embeds or forms; external links and hosting have their own policies. Store only non-identifying language/theme values locally. |

## Contact method

Use `mailto:yruitdeb@gmail.com` and a verified HTTPS public GitHub profile link once provided. No contact form, phone, address or private login. Do not create a placeholder link or guess a URL. A missing GitHub URL is a release limitation to resolve or explicitly disclose. Provide localized link names and privacy notice.
````

### `docs/03_design.md`

SHA-256: `4725336a850c26d2dfbe3852f5d24ad4761932bd594a010562335198afa83eea`

````text
# Design

Proposed architecture, not implemented. Based on T3 and browser markers in the course guide. All paths below are relative to `src/` unless specified.

## Sitemap and wireframes

- [Sitemap](diagrams/sitemap.mmd)
- [Desktop wireframe](diagrams/wireframe-desktop.svg), 1280×800 conceptual viewport
- [Mobile wireframe](diagrams/wireframe-mobile.svg), 375 px wide scrolling layout (812 px target viewport)

Wireframes show Home with shared header/footer; the same shell applies to the four other pages. Content hierarchy: heading, supporting text, simple sections/cards and normal links. No interactive terminal, blinking cursor or required animation.

## UML diagrams

- [Use cases (PlantUML)](diagrams/use-case.puml): visitor interactions and owner content maintenance, not an authentication model.
- [Components (Mermaid)](diagrams/components.mmd): pages, shared assets, preference store and external links. Browser-only behavior; static HTTPS server.

## Architecture and page structure

| Page | File | Required markers and content |
|---|---|---|
| Home | index.html | intro; name, short focus, optional portrait, Projects/Contact calls to action |
| Education | education.html | education, subjects; university, school, completed/current lists |
| Projects | projects.html | projects; status-labeled work and skills |
| About | about.html | activities, plans; club, hobbies, future goals |
| Contact | contact.html | contact, privacy; email, verified GitHub, disclosure |

Proposed source map:

```text
src/
  index.html
  education.html
  projects.html
  about.html
  contact.html
  assets/
    css/styles.css
    js/translations.js
    js/app.js
    images/profile.webp   # only if supplied and approved
```

Use static HTML with complete English baseline content, semantic header/nav/main/footer and one h1 per page. Reuse the same shell markup (small deliberate duplication for five files); share CSS and JS. Scripts deferred and loaded in dependency order; no bundler. `translations.js` exposes a locale dictionary with stable keys for text, metadata, labels and alt text. `app.js` handles localization, theme and storage. Keep code and assets local. Relative links such as `projects.html` work from GitHub preview subpaths and InfinityFree root. Host serves files only; no API/database/authentication. Only src contents go to htdocs.

## Navigation

All five links always visible, wrap on smaller screens; no hidden menu required. Use `aria-current="page"` on current link. Header includes EN/RU/KK buttons with required test IDs and a labeled theme toggle; use a skip link before nav. Footer has compact contact/privacy links. Home links to Projects and Contact. All pages reachable from every page in one nav action. On mobile use stacked name/controls/nav and one-column content; no fixed-width panels. Avoid sticky headers that consume phone viewport. External links open normally; if new tab needed use `rel="noopener noreferrer"` and disclose it.

## Language switching

1. Fresh visit defaults to English (`en`); valid saved selection is applied when storage works. Language codes exactly `en`, `ru`, `kk` (not `kz`).
2. Provide three actual buttons every page: `data-testid="lang-en"`, `data-testid="lang-ru"`, `data-testid="lang-kk"`. Expose selection with `aria-pressed`. Accessible names identify languages.
3. On selection, update current page text, `<html lang>`, `<title>`, description, alt text, button names and status labels from dictionary; retain page URL and focus. Use `textContent` and safe attribute assignment, not HTML injection.
4. Validate translation key parity and owner-review all three versions. Fallback missing key to EN without crashing; any missing translation is a defect before release. Technical names may remain unchanged. If JS disabled, baseline English and native links remain; hide or disable nonfunctional enhancement controls using progressive enhancement.
5. All files UTF-8 with charset and viewport meta. If future mobile menu is introduced its toggle must have `data-testid="menu"` and keyboard support.

## Storage

Use two localStorage keys: `portfolio.language` with enum en/ru/kk and `portfolio.theme` with enum dark/light. Default EN/dark. Validate reads, wrap storage access in try/catch; maintain current selection in memory when blocked. No personal data, tracking, cookies created by app or cross-origin requests. On navigation with blocked storage defaults may reset; disclose as graceful limitation. Browser storage persists until cleared; preference is per origin.

## Visual system

Terminal-inspired, professional and minimal: restrained cyan accent, charcoal/gray surfaces, thin borders, prompt-like section labels (decorative only). Use system sans for long text and monospace for headings/technical labels. No pure white backgrounds or green accents. Proposed CSS tokens (verify contrast in tests):

| Token | Dark | Gray light |
|---|---|---|
| Background | #101418 | #E1E4E7 |
| Surface | #1B2229 | #D3D9DE |
| Main text | #DCE3E9 | #182129 |
| Muted text | #AAB8C4 | #45535F |
| Accent / link / focus | #67D9ED | #005B70 |
| Border | #657783 | #63727C |

Max content width 1080 px, responsive padding 16–32 px, 1.5 line height, 44 px target controls where practical, clear underlines for text links and visible outline. Use grid/flex with min-width:0, wrapping and `overflow-wrap` for long strings; images max-width:100%. Desktop portrait beside intro; mobile portrait above or below introduction. Grayscale only; omit image entirely if not supplied. No animation by default. Use logical heading order and meaningful alternative text. Status labels use text, not color alone.

## Design decisions and trade-offs

| ID | Decision / alternative | Benefits | Trade-off / mitigation |
|---|---|---|---|
| D-01 | Static multi-page HTML/CSS/JS instead of SPA/framework/PHP | Fits InfinityFree, transparent source, natural URLs, no build or backend | Shared shell repeated; maintain consistency using checklist and shared assets. |
| D-02 | Central locale dictionary + static EN baseline instead of 15 separate localized pages | Simple language switching on same page, less duplication, one translation source | JS needed for full localization; EN remains usable without JS; test key parity and all locales. |
| D-03 | localStorage preferences instead of cookies/accounts | No backend or identity collection, persistent choice | Storage may be blocked, settings may reset between pages; catch errors and preserve current page behavior. |
| D-04 | Restrained terminal look instead of simulated CLI or animation-heavy portfolio | Recruiter readability, accessible normal links, lower complexity | Less theatrical; cyan typography and prompt-inspired labels retain identity. |
| D-05 | Self-hosted approved portrait/system fonts instead of remote assets | Faster, simpler privacy/licensing | Portrait unavailable now; omit gracefully, add only approved file. |
| D-06 | Email and verified GitHub instead of contact form | No server/input validation or stored submissions | Email exposed to spam, depends on mail client; display readable address and disclose external services. |

## Reused components

Course template is scaffold only; source/license to be confirmed. No third-party UI libraries, icons, web fonts or copied website code planned. Reuse project-authored header structure, CSS tokens, translation dictionary and JS across pages. Record any later dependency or asset in LICENSES.md. References are assignment guidance, not copied designs.

## Verification and approvals

Design is a proposal, not teacher-approved. Compare to FR/NFR/AC IDs in requirements.csv; check every required marker from guide. Checkpoints 01/02 remain pending until real feedback. Testing and implementation occur in later sessions; no results asserted here.
````

### `docs/diagrams/components.mmd`

SHA-256: `147e52369afb52a3b4723e39589f41a64b3f6109984601790543cca383549f1b`

````text
flowchart LR
    Owner[Owner] --> Repo[GitHub public repository]
    Repo -->|manual upload src only| Host[InfinityFree static HTTPS host]
    subgraph Browser[Visitor browser]
      Pages[Five semantic HTML pages]
      UI[Shared UI logic / app.js]
      CSS[Shared styles / styles.css]
      Locale[Locale dictionary / translations.js]
      Store[(localStorage: language + theme)]
      Portrait[Optional approved local portrait]
      Pages --> CSS
      Pages --> UI
      Pages -. optional .-> Portrait
      UI --> Locale
      UI <-->|validated preference enums| Store
      UI -->|text and attributes| Pages
    end
    Host -->|HTML CSS JS local assets| Pages
    Pages -->|mailto| Email[Mail client]
    Pages -. verified HTTPS link .-> GitHub[Public GitHub profile]
````

### `docs/diagrams/sitemap.mmd`

SHA-256: `2f4b737ae4b82c92d815782ffdb10ffac9d3383350c497c198a88cb3ae5cb1b3`

````text
flowchart TD
    V[Visitor] --> H[Home / index.html / intro]
    H --> N[Shared navigation on every page]
    N --> H
    N --> E[Education / education.html]
    N --> P[Projects / projects.html]
    N --> A[About / about.html]
    N --> C[Contact / contact.html]
    E --> E1[education + subjects]
    P --> P1[projects + skills]
    A --> A1[activities + plans]
    C --> C1[contact + privacy]
    H --> P
    H --> C
    N -. controls .-> L[EN / RU / KK + theme]
    C1 --> M[Email client]
    C1 -. only verified .-> G[Public GitHub profile]
````

### `docs/diagrams/use-case.puml`

SHA-256: `44a8b1780d10d43f5937fcce66a6c96f3c026091d9f80e40840cb804114bfe80`

````text
@startuml
left to right direction
actor "Visitor / Recruiter" as V
actor "Portfolio owner" as O
rectangle "Static personal portfolio" {
  usecase "Read introduction" as Intro
  usecase "Browse pages" as Browse
  usecase "View education and subjects" as Edu
  usecase "View projects and skills" as Proj
  usecase "Read activities and plans" as About
  usecase "Switch language" as Lang
  usecase "Switch theme" as Theme
  usecase "Remember preferences" as Pref
  usecase "Read privacy statement" as Privacy
  usecase "Find contact methods" as Contact
  usecase "Update content and deploy" as Update
}
V --> Intro
V --> Browse
V --> Edu
V --> Proj
V --> About
V --> Lang
V --> Theme
V --> Privacy
V --> Contact
Pref ..> Lang : <<extend>> (storage available)
Pref ..> Theme : <<extend>> (storage available)
O --> Update
note right of Update
  Owner edits repository offline.
  No website login or admin panel.
end note
@enduml
````

### `docs/diagrams/wireframe-desktop.svg`

SHA-256: `461ad70f4d2893a178550fda86fb664466093b49f4bc9e92da195660e003e0b9`

````text
<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="800" viewBox="0 0 1280 800" role="img" aria-labelledby="title desc">
 <title id="title">Portfolio desktop wireframe</title>
 <desc id="desc">Proposed homepage with shared navigation, language and theme controls, introduction, optional portrait, project previews and footer.</desc>
 <style>text{font-family:monospace;fill:#dce3e9;font-size:14px} .muted{fill:#aab8c4;font-size:13px} .accent{fill:#67d9ed} .big{font-size:30px;font-weight:bold} .small{font-size:12px} .panel{fill:#1b2229;stroke:#657783;stroke-width:1} .line{stroke:#657783;stroke-width:1;fill:none}</style>
 <rect width="100%" height="100%" fill="#101418"/>

 <text x="32" y="32" class="muted">WIREFRAME / DESKTOP 1280 × 800 / HOME / DARK / EN</text>
 <rect x="80" y="54" width="1120" height="94" rx="4" class="panel"/>
 <text x="104" y="85" class="accent">~/ portfolio</text>
 <text x="104" y="122" class="muted">Home   Education   Projects   About   Contact</text>
 <rect x="868" y="72" width="154" height="42" rx="3" class="line"/><text x="885" y="98">EN   RU   KK</text>
 <rect x="1035" y="72" width="140" height="42" rx="3" class="line"/><text x="1055" y="98">Theme: dark</text>
 <rect x="80" y="172" width="1120" height="292" rx="4" class="panel"/>
 <text x="108" y="210" class="accent">01 / INTRO</text>
 <text x="108" y="259" class="big">Yerdauit Yerlanuly</text>
 <text x="108" y="293">CSS student / Embedded systems / Space technology</text>
 <text x="108" y="326" class="muted">Brief professional introduction and career direction.</text>
 <text x="108" y="352" class="muted">Low-level programming, robotics and satellite ambitions.</text>
 <rect x="108" y="386" width="162" height="44" rx="3" class="line"/><text x="125" y="413" class="accent">View projects →</text>
 <rect x="284" y="386" width="142" height="44" rx="3" class="line"/><text x="303" y="413">Contact →</text>
 <rect x="930" y="204" width="230" height="230" rx="3" class="line" stroke-dasharray="6 4"/>
 <path d="M930 204L1160 434M1160 204L930 434" class="line"/>
 <rect x="944" y="294" width="202" height="48" fill="#101418"/><text x="962" y="314">Optional B/W portrait</text><text x="979" y="331" class="small muted">Owner supplies image</text>
 <text x="80" y="504" class="accent">02 / SELECTED WORK</text>
 <rect x="80" y="520" width="350" height="155" rx="4" class="panel"/><text x="100" y="553">Tetris / NASM</text><text x="100" y="579" class="accent">Completed</text><text x="100" y="608" class="muted">Personal low-level project</text>
 <rect x="450" y="520" width="370" height="155" rx="4" class="panel"/><text x="470" y="553">Mars Rover / KunTech</text><text x="470" y="579" class="accent">In progress — team</text><text x="470" y="608" class="muted">Software team membership</text>
 <rect x="840" y="520" width="360" height="155" rx="4" class="panel"/><text x="860" y="553">Operating system / C + NASM</text><text x="860" y="579" class="accent">Planned</text><text x="860" y="608" class="muted">Future learning project</text>
 <path d="M80 710H1200" class="line"/><text x="80" y="744" class="muted">Yerdauit Yerlanuly</text><text x="974" y="744" class="accent">Contact / Privacy</text>

 </svg>
````

### `docs/diagrams/wireframe-mobile.svg`

SHA-256: `7e3efcbb75d46e7d43a89966423578d13c4007d41e0308cdd723063c40693411`

````text
<svg xmlns="http://www.w3.org/2000/svg" width="375" height="1120" viewBox="0 0 375 1120" role="img" aria-labelledby="title desc">
 <title id="title">Portfolio mobile wireframe</title>
 <desc id="desc">Proposed homepage with shared navigation, language and theme controls, introduction, optional portrait, project previews and footer.</desc>
 <style>text{font-family:monospace;fill:#dce3e9;font-size:14px} .muted{fill:#aab8c4;font-size:13px} .accent{fill:#67d9ed} .big{font-size:30px;font-weight:bold} .small{font-size:12px} .panel{fill:#1b2229;stroke:#657783;stroke-width:1} .line{stroke:#657783;stroke-width:1;fill:none}</style>
 <rect width="100%" height="100%" fill="#101418"/>

 <text x="16" y="22" class="small muted">MOBILE / 375 px / SCROLLING HOME</text>
 <rect x="12" y="36" width="351" height="184" rx="4" class="panel"/>
 <text x="26" y="65" class="accent">~/ portfolio</text>
 <rect x="26" y="80" width="48" height="44" class="line"/><text x="41" y="107">EN</text>
 <rect x="80" y="80" width="48" height="44" class="line"/><text x="95" y="107">RU</text>
 <rect x="134" y="80" width="48" height="44" class="line"/><text x="149" y="107">KK</text>
 <rect x="194" y="80" width="153" height="44" class="line"/><text x="215" y="107">Theme: dark</text>
 <text x="26" y="153">Home    Education    Projects</text><text x="26" y="191">About   Contact</text>
 <rect x="12" y="232" width="351" height="416" rx="4" class="panel"/>
 <text x="26" y="259" class="accent">01 / INTRO</text>
 <rect x="118" y="276" width="139" height="139" class="line" stroke-dasharray="5 3"/><path d="M118 276L257 415M257 276L118 415" class="line"/>
 <rect x="126" y="327" width="123" height="36" fill="#101418"/><text x="137" y="342" class="small">Optional B/W</text><text x="156" y="357" class="small">portrait</text>
 <text x="26" y="451" style="font-size:23px;font-weight:bold">Yerdauit Yerlanuly</text>
 <text x="26" y="480">CSS student / Embedded systems</text><text x="26" y="502">/ Space technology</text>
 <text x="26" y="529" class="muted">Short professional introduction.</text><text x="26" y="549" class="muted">Robotics and satellite ambitions.</text>
 <rect x="26" y="575" width="158" height="44" class="line"/><text x="37" y="602" class="accent">View projects →</text>
 <rect x="196" y="575" width="151" height="44" class="line"/><text x="221" y="602">Contact →</text>
 <text x="16" y="678" class="accent">02 / SELECTED WORK</text>
 <rect x="12" y="695" width="351" height="100" rx="4" class="panel"/><text x="26" y="723">Tetris / NASM</text><text x="26" y="750" class="accent">Completed</text><text x="26" y="775" class="muted">Personal project</text>
 <rect x="12" y="807" width="351" height="100" rx="4" class="panel"/><text x="26" y="835">Mars Rover / KunTech</text><text x="26" y="862" class="accent">In progress — team</text><text x="26" y="887" class="muted">Software team membership</text>
 <rect x="12" y="919" width="351" height="100" rx="4" class="panel"/><text x="26" y="947">Operating system / C + NASM</text><text x="26" y="974" class="accent">Planned</text><text x="26" y="999" class="muted">Future learning project</text>
 <path d="M12 1040H363" class="line"/><text x="16" y="1065" class="muted">Yerdauit Yerlanuly</text><text x="16" y="1090" class="accent">Contact / Privacy</text>

 </svg>
````

### `docs/requirements.csv`

SHA-256: `fa326dd1f5ac19e1793cd5a9b3114e87840f16469fdb4b3e42483d43e9ab47e3`

````text
id,type,parent,text,priority,iteration
FR-01,FR,,"Visitor can switch between EN, RU and KK on every main page; all essential UI, content, titles and image alternatives change together.",high,1
FR-02,FR,,"Visitor can navigate between Home, Education, Projects, About and Contact using normal links and identify the current page.",high,1
FR-03,FR,,"Home presents the owner, engineering focus, and links to projects and contact; a public grayscale portrait is optional.",high,1
FR-04,FR,,"Education shows KBTU, major, year, previous school and selected courses with completed and current status clearly separated.",high,1
FR-05,FR,,"Projects and skills show accurate individual/team contributions and distinct completed, ongoing and planned statuses.",high,1
FR-06,FR,,"About presents extracurricular activities, interests and future career/study plans.",high,1
FR-07,FR,,"Contact provides the authorized email, verified public GitHub profile when supplied, and a translated privacy statement.",high,1
FR-08,FR,,Visitor can choose dark or gray light theme using a labeled control on every page.,medium,1
FR-09,FR,,The selected language and theme persist across pages and reloads when browser storage is available; defaults are EN and dark.,medium,2
FR-10,FR,,"If JavaScript or storage fails, readable English content and ordinary navigation remain usable; absent portrait or project links are omitted.",high,2
NFR-01,NFR,,"Responsive layout has no horizontal overflow at 375 px and remains usable at 320, 768 and 1440 px in all three languages and both themes.",high,2
NFR-02,NFR,,"Accessible semantic landmarks, skip link, keyboard-operable controls, visible focus, meaningful alt text and heading order; text contrast at least 4.5:1 (3:1 for large text); control boundaries/focus at least 3:1 where needed.",high,2
NFR-03,NFR,,Recruiter can find projects and contact from every main page in one navigation action; no command input or animation is required.,high,1
NFR-04,NFR,,"No private identifiers on the website, grades, restricted documents, private photos, credentials or tracking; only authorized public content; required submission metadata stays outside src.",high,1
NFR-05,NFR,,"Public release uses HTTPS, no mixed content, missing files or broken essential links; no authentication, forms or backend; render translations as text, not untrusted HTML.",high,2
NFR-06,NFR,,"Performance budget: each initial page loads at most 500 KiB of first-party HTML/CSS/JS/images combined; no remote fonts, CDN dependencies or autoplay.",medium,2
NFR-07,NFR,,"Maintainability: shared CSS, centralized translations and UI logic, consistent page structure and readable source; no build required for deployment.",medium,2
NFR-08,NFR,,"Core navigation, language and theme work in current Firefox and Chromium on desktop and mobile viewport; no uncaught console errors in normal use.",high,2
US-01,US,FR-01,"As an international recruiter, I want to choose my language so I can understand the portfolio.",high,1
AC-01,AC,US-01,"Given any of the five pages, When I select each of EN, RU and KK, Then essential text, title, alt text and html lang match the selection and the current page remains open.",high,1
US-02,US,FR-02,"As a recruiter, I want clear navigation so I can find relevant information quickly.",high,1
AC-02,AC,US-02,"Given any main page, When I use each navigation link, Then the correct page loads, the current link is marked and Projects and Contact each require one navigation action.",high,1
US-03,US,FR-03,"As a first-time visitor, I want a concise introduction so I can understand the owner’s professional focus.",high,1
AC-03,AC,US-03,"Given Home, When I read the introduction, Then I see the full name, third-year CSS status, embedded/space focus and working project/contact links; any portrait has meaningful alt text.",high,1
US-04,US,FR-04,"As a recruiter, I want accurate education and course information so I can assess the candidate.",high,1
AC-04,AC,US-04,"Given Education in each language, When I inspect course lists, Then KBTU, major, school and graduation year appear; every selected 2026–2027 course is current, never completed.",high,1
US-05,US,FR-05,"As an engineering recruiter, I want to see relevant projects and skill levels so I can evaluate experience.",high,1
AC-05,AC,US-05,"Given Projects, When I inspect Tetris, calendar, CTF, rover and OS entries, Then their statuses match the content inventory, team work is identified and basic C/RE experience is not overstated.",high,1
US-06,US,FR-06,"As a recruiter, I want to understand the candidate’s interests and future goals.",high,1
AC-06,AC,US-06,"Given About, When I read activities, interests and plans, Then KunTech membership, selected hobbies and satellite/rocket-engine learning goals are present without implying completed future work.",high,1
US-07,US,FR-07,"As a recruiter, I want an appropriate way to contact the owner.",high,1
AC-07,AC,US-07,"Given Contact in any language, When I inspect the contact methods, Then the authorized mailto address is correct, a GitHub link is shown only if verified, and the privacy statement is readable.",high,1
US-08,US,FR-08,"As a visitor, I want a theme choice so I can read comfortably.",medium,1
AC-08,AC,US-08,"Given each main page, When I toggle the theme, Then dark and gray light palettes apply to all content and the control exposes its current state.",medium,1
US-09,US,FR-09,"As a returning visitor, I want my settings retained.",medium,2
AC-09,AC,US-09,"Given available localStorage and RU/light selected, When I navigate to another page and reload, Then RU/light persist; after clearing settings, a fresh visit uses EN/dark.",medium,2
US-10,US,FR-10,"As a visitor with limited browser support, I want basic content even when enhancements fail.",high,2
AC-10,AC,US-10,"Given JavaScript disabled, Then English content and links are readable; Given storage blocked, When I change language/theme, Then the current page changes without crashing; absent optional images and links create no broken requests.",high,2
US-11,US,NFR-01,"As a mobile visitor, I want all content to fit my screen.",high,2
AC-11,AC,US-11,"Given all five pages in EN/RU/KK and both themes, When viewed at 375 px, Then scrollWidth is no greater than viewport width and all controls are reachable; sample 320, 768 and 1440 px as well.",high,2
US-12,US,NFR-02,"As a keyboard user, I want to access every control and read text comfortably.",high,2
AC-12,AC,US-12,"Given each page and both themes, When I tab through controls and check landmarks, alt text, focus and contrast, Then all actions are reachable, focus is visible, headings are logical and contrast meets NFR-02.",high,2
US-13,US,NFR-04,"As the owner, I want my public portfolio to avoid unnecessary disclosure.",high,1
AC-13,AC,US-13,"Given src and public repository changes, When I inspect content, files and history for secrets, private identifiers, restricted documents and tracking, Then no prohibited material is found; only mandated submission identifiers outside src are retained.",high,1
US-14,US,NFR-05,"As a visitor, I want a dependable and secure public website.",high,2
AC-14,AC,US-14,"Given the deployed HTTPS URL, When I visit each page, check links, requests and console, Then there are no mixed-content requests, missing assets, broken essential links or normal-use errors.",high,2
US-15,US,NFR-06,"As a visitor on a limited connection, I want a lightweight website.",medium,2
AC-15,AC,US-15,"Given a cold load of each page, When I measure first-party HTML/CSS/JS/image transfer size, Then it is no more than 500 KiB per page and no remote fonts or autoplay requests occur.",medium,2
US-16,US,NFR-07,"As the maintainer, I want simple reusable code so I can update content safely.",medium,2
AC-16,AC,US-16,"Given the repository, When I inspect the five pages and translation keys, Then shared CSS and UI scripts are used, all locale key sets match, and src can be served without a build step.",medium,2
US-17,US,NFR-08,"As a visitor, I want consistent behavior in common browsers.",high,2
AC-17,AC,US-17,"Given Firefox and Chromium at desktop and 375 px widths, When I navigate and change language/theme, Then core controls work without uncaught console errors.",high,2
````

## Output used

Generated 13 requested files, including this record, for student review. No confirmation that the student extracted, adopted or committed any output yet. Embedded snapshots preserve the first planning output; later changes should be tracked via commits, not by rewriting this record.

## Problems found

- Lecture requires InfinityFree even though GitHub Pages was suggested by student.
- GitHub profile URL, portrait file and publication rights not supplied. Nickname undecided. Calendar status and official program spelling need confirmation. Kazakh/Russian translations need owner review.
- Exact prompt contains personal identifiers/timetable and other unnecessary private details; public evidence redacted. Raw transcript is not safe to commit.
- No teacher approvals, implementation, deployment or actual website tests in this exchange. Mermaid/PlantUML render not verified in this environment; source is editable.

## Changes made

AI created proposed requirements, content/privacy, architecture, diagrams, README, agent instructions, license inventory and this exchange record. Adopted five pages, vanilla static architecture, visible wrapped navigation, localStorage, optional portrait and verified links only, no animation by default. Selected technical courses and labeled current courses distinctly. No existing repository files were changed remotely; student needs to review and merge the package.

## Verification sources

- TSIS #01 Submission Guide pp. 1–4: repository paths, CSV schema/counts, exchange headings, automated browser markers, privacy and integrity rules.
- Lesson 11 – Software Engineering – Practice slides 10–13, 18–35, 47–53: content, hosting, tasks, checkpoint and release expectations.
- Instructor template ZIP: original structure, headings and schema; no license file beyond blank inventory.
- Student's current prompt and supplied course image: biographical facts, project claims and semester status. No independent verification of experience or translations.
- Local structural validation: CSV IDs, parent references, counts, iterations and XML well-formedness of both SVG files checked in the generation environment. This is document validation only, not website testing.
