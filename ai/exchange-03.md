---
id: 3
date: 2026-12-06
tool: ChatGPT
model: GPT-6.2
stage: testing
---

## Prompt summary

The student requested a software QA review of the Session 2 portfolio against the Session 1 requirements and TSIS guide, at least 12 tests, traceability to all acceptance criteria, executable Playwright automation, a manual checklist, honest results, and minimal remaining student work.

## Exact prompt

Transcribed from the actual chat message below; Markdown whitespace may differ from the original editor. No private material was added.

```text
Act as a software quality assurance engineer.

Analyze my website source code, requirements.csv, design documents and the TSIS submission guide.

Create at least 12 meaningful test cases covering navigation, all three languages, HTML language attributes, desktop and mobile responsiveness, accessibility, links, metadata, security, browser compatibility and error handling.

Map every acceptance criterion to at least one test using the required tests.csv format.

Generate automated Playwright browser tests where appropriate and a manual testing checklist. Include instructions for installing and running the tests.

Do not mark a test PASS or FAIL unless it has actually been executed. Leave actual results and evidence pending until verification.

Identify any requirements that cannot currently be verified or are not satisfied.


### **Suggested test plan**

|   |
| - |

ID

|   |
| - |

Test

|   |
| - |

T-01

|   |
| - |

Website loads correctly

|   |
| - |

T-02

|   |
| - |

Required eight sections exist

|   |
| - |

T-03

|   |
| - |

Navigation links work

|   |
| - |

T-04

|   |
| - |

Kazakh language switching

|   |
| - |

T-05

|   |
| - |

Russian language switching

|   |
| - |

T-06

|   |
| - |

English language switching

|   |
| - |

T-07

|   |
| - |

HTML `lang` attribute updates

|   |
| - |

T-08

|   |
| - |

No horizontal scrolling at 375px

|   |
| - |

T-09

|   |
| - |

Desktop layout works

|   |
| - |

T-10

|   |
| - |

Keyboard navigation and accessibility

|   |
| - |

T-11

|   |
| - |

All images have alternative text

|   |
| - |

T-12

|   |
| - |

Links and assets work

|   |
| - |

T-13

|   |
| - |

Page title and metadata are correct

|   |
| - |

T-14

|   |
| - |

Privacy and secret-handling check

|   |
| - |

T-15

|   |
| - |

Browser compatibility

|   |
| - |

T-16

|   |
| - |

Public HTTPS deployment

could you make minimum my work ? iwant you to do most of it, and only simple tasks for me(no longer than 3 minutes)
```

## Complete response

The AI produced the Session 3 QA package. The complete generated artifacts are preserved as repository files in this session's commit: `docs/tests.csv`, `docs/04_testing.md`, `tests/qa_runner.py`, `tests/run-qa.sh`, `tests/requirements-qa.txt`, `tests/manual-checklist.md`, and `docs/evidence/qa/`. The source-level test evidence and source fingerprint are included. The following is the substantive response record; the conversational UI formatting and progress messages are not a verbatim export, so preserve the original chat separately if required for exact conversational evidence.

32 test cases cover all 17 acceptance criteria, keeping the suggested IDs T-01 through T-16. 13 source checks actually passed; zero failed; 19 remain pending (14 local browser, 4 manual and 1 deployed). This is 40.6% test execution, not a 100% product pass. Eight required markers, 73 local references, 106 translation keys per language, 199 English bindings, valid semantic structure and metadata, appropriate project/course status, scoped privacy scan, CSS token contrast, and 61,046-byte source budget were verified. There are no img elements in the baseline, so alt text for the future portrait is not verified. All actual results have corresponding dated text evidence. The CSV preserves the exact template header and all pending result/actual/date/evidence/fix fields are blank.

The runner uses Python Playwright and BeautifulSoup only for development; production remains static and dependency-free. It automatically serves `src/` locally, runs source and browser checks, records actual PASS/FAIL, leaves blocked cases pending, and updates both tests.csv and the report result table. Screenshots are produced only when browser checks reach those steps. Browser compatibility requires both Chromium and Firefox. The student can run `bash tests/run-qa.sh` from the root. Browser downloads may exceed three minutes of elapsed time. The other-person test and owner/security/visual reviews must be genuine, and public testing must occur after InfinityFree deployment. No claim is made that these checks happened.

No website source was changed in this session. The existing requirements and statuses are preserved. The GitHub profile and portrait are omitted intentionally until supplied/approved. The real repository, history, owner translation confirmation and deployment URL are not available to the AI. No teacher approval or manual participant was fabricated. Next: run local checks, inspect actual failures, preserve results, commit Session 3, and provide failure evidence for debugging in Session 4.

## Output used

- `docs/tests.csv` — 32 test cases with requirement traceability and 13 observed source-check results.
- `docs/04_testing.md` — method, status table, limitations, commands, risks and handoff.
- `tests/qa_runner.py`, `tests/run-qa.sh`, `tests/requirements-qa.txt` — executable QA tooling.
- `tests/manual-checklist.md` — real peer, owner, security and visual review instructions.
- `docs/evidence/qa/` — real source check evidence, summary and observed browser blocker.

Student acceptance, local browser run and repository commit are pending. Preserve the original version in Git before fixing any website defects.

## Problems found

Chromium launches but page navigation is blocked by an administrator policy in the AI execution environment; Firefox's required binary is absent. Thus browser tests could not be executed end-to-end. No site defect was confirmed in the source checks. Tests do not establish human translation quality, actual Git history security, complete accessibility or production HTTPS behavior. The generated browser suite was syntax-checked but not end-to-end verified. T-21 assumes the baseline without a verified GitHub URL; update the expectation if the owner later provides and approves one. The source parser follows the current translations.js object structure and should be revised if a future refactor changes the format.

## Changes made

Added QA-only files, preserved original source and stable AC IDs. Expanded the suggested 16 tests to 32 to cover every AC, including graceful error handling, storage, theme, content truthfulness, maintainability, accessibility and performance. Set only genuinely evaluated source checks to PASS; left other fields blank. Added a single-command runner and an evidence/CSV update mechanism to reduce manual transcription. No website bug fixes were made because this is the testing stage.

## Verification sources

- Actual Session 1 requirements.csv and content/privacy inventory, AGENTS.md, requirements and design documents; Session 2 source and design revision.
- TSIS #01 Submission Guide, pages 2–4: CSV format, minimum 12, every AC mapped, browser markers, integrity and manual peer requirements.
- Lesson 11 Software Engineering Practice, slides 28–29 (T6), 30–31 (T7), 49–50 (checkpoints and done).
- Actual Python static assertions, Node JS syntax checks, runner syntax check, evidence in `docs/evidence/qa/`, and attempted browser preflight. No external web sources or fabricated browser screenshots.
