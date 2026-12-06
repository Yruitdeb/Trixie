---
id: 6
date: 2026-12-06
tool: ChatGPT
model: GPT-6.2
stage: review
---

## Prompt summary
Independent technical and submission review; provide evidence-based recommendations and AI-proposed decisions to minimize student work, without modifying existing files.

## Exact prompt

Act as an independent senior software engineering reviewer.



Review the complete TSIS repository against the official submission guide, requirements.csv, AGENTS.md, design documents and executed tests.



Evaluate:

- Functional requirement coverage.
- Kazakh, Russian and English language completeness.
- Accessibility and responsiveness.
- Security and privacy.
- Maintainability and code quality.
- Requirements traceability.
- Required automated checking attributes.
- Repository structure and submission compliance.
- Remaining risks and deployment readiness.

Provide at least five meaningful, evidence-based review suggestions.



For every suggestion, include its ID, severity, affected files, relevant requirement, explanation, proposed correction and verification method.



Distinguish essential corrections from optional improvements. Do not invent problems or evidence.



Do not modify files automatically. I will evaluate each recommendation before deciding whether to accept, correct or reject it.







i won't do anything, do everything yourself? Remember, all i do is copy pasting pre giver prompts.

## Complete response

The complete substantive review is in [05_ai_review.md](../docs/05_ai_review.md). It covers functional coverage, structural language completeness, accessibility, privacy/security, maintainability, traceability, marker compliance, repository compliance and deployment readiness. Seven recommendations have individual severity, affected paths, requirements, evidence, proposed correction, verification and proposed decision (five accepted, one corrected, one rejected). The decisions are AI recommendations, not falsely attributed student approval. No original files are automatically modified. The local audit helper `tests/review_preflight.py` is read-only and prints a limited fingerprint, traceability, evidence, metadata, required-path and Git history screening report. It does not assign official PASS/FAIL or print matched secrets. The original fingerprint mismatch was independently reconciled: the instructor template's empty src/.gitkeep exactly accounts for the operator's source hash. The 27 reported passes therefore correspond to the original frontend plus this empty file. Refactored browser verification, actual Git history, peer/visual/linguistic checks and deployment remain unresolved. No live repository or public URL supplied. The substantive generated response is preserved in the review report and audit source; this is not a verbatim export of the conversational UI.

## Output used
Review report, proposed decision table, audit helper and genuine reconstruction evidence. Local use and acceptance not yet observed.

## Problems found
Final-source evidence still needs rerun after any source change; T-16 does not prove deployed file identity; history security and real manual checks pending; template release artifacts and metadata incomplete in available reconstruction; archived README and component diagram have stale descriptions; previous AI records are not verbatim exports. No verified frontend regression or credential leak asserted.

## Changes made
Created new review documentation and a read-only audit tool only. No modifications to existing website, test runner, result CSV, requirements, earlier evidence, Git history or hosting.

## Verification sources
- TSIS #01 Submission Guide pp. 1–4 and Lesson 11 T1–T8 / checkpoints.
- Session 1 requirements, design, privacy inventory, diagrams and AGENTS.md; Session 2 source and metadata; Sessions 3–5 testing, debugging and candidate evidence.
- Operator's pasted Session 3 actual summary, 2026-12-06 20:17:36+05:00.
- [Fingerprint reconciliation](../docs/evidence/review/fingerprint-reconciliation.txt) and [actual reconstructed preflight](../docs/evidence/review/archived-preflight.txt).
