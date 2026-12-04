---
name: ceteris-review
description: Stage 5 of 5 — Run a hostile Referee #2 peer review (artifacts/05_referee_report.md, read-only on manuscript) and assemble the journal submission package (cover_letter.md, response_to_referees.md).
kind: stage
stage: 5
---

# Stage 5: Ceteris Review — Referee #2 & Submission Package

## Objective
Subject the audited manuscript to an uncompromising top-journal Economics peer review (`artifacts/05_referee_report.md`) and, once major objections are resolved and `ceteris-check` passes, assemble the journal-compliant submission package (`paper/submission/cover_letter.md` and `paper/submission/response_to_referees.md`).

## Required Inputs
- `STATE.md` (`integrity.manuscript_check == "PASS"`, plus `active_domains`)
- `artifacts/01_design.md`, `03_rigor_audit.md`, `06_integrity_audit.md`
- `paper/main.tex`, `paper/sections/*.tex`, `paper/tables/`, `paper/figures/`, `paper/refs.bib`
- Active domain skills in `.agents/skills/domain-*/SKILL.md`

## Procedure
1. Read `STATE.md` and `artifacts/06_integrity_audit.md`.
   - **Hard Integrity Gate:** If `integrity.manuscript_check != "PASS"`, halt submission assembly immediately and direct the researcher to resolve violations and run `ceteris-check` first.
2. Load active domain skills (`active_domains`). Set `current_stage: 5` and `stages.stage_5_submission: "IN_PROGRESS"`.
3. **Interactive-First Intake:** Check whether `artifacts/05_referee_report.md` already contains a completed review. If not, start with **Sub-task A (Referee #2)**. If already completed and revisions were applied, ask whether to re-audit (`ceteris-check`) or proceed directly to **Sub-task B (Submission Package)**.
4. **Sub-task A — Hostile Referee #2 Review (`artifacts/05_referee_report.md`, strictly read-only on `paper/` and `code/`):**
   - *(Optional isolation)* If the host AI supports isolated subagents, execute the critique in a fresh read-only context.
   - Evaluate five dimensions rigorously:
     1. **Marginal Contribution:** what is genuinely learned beyond `paper/refs.bib`?
     2. **Internal Validity / Identification:** which untestable assumption carries the result, and what rival economic story yields the same pattern?
     3. **Inference & Data:** attrition, measurement error, statistical power, multiple hypothesis testing, and sensitivity to arbitrary windows/bandwidths/functional forms.
     4. **Theory–Evidence Link:** does the estimated specification actually follow from the claimed mechanism?
     5. **Exposition & Tables:** table notes, terminological precision, conciseness.
   - Partition objections into **Major Objections** (`M1..Mk`, potentially fatal / requiring re-estimation or scope pullback) and **Minor Objections** (`m1..mj`), naming a concrete test or mitigation for every major point.
   - Write `artifacts/05_referee_report.md` (~1,500 tokens max) and summarize the key points for the researcher to decide which revisions to apply before submission.
   - *(Important)* If the researcher edits `paper/` or `code/` in response to Referee #2, require re-running `ceteris-check` (`integrity.manuscript_check: "PASS"`) before Sub-task B.
5. **Sub-task B — Final Submission Package (`paper/submission/`):**
   - Confirm `integrity.manuscript_check == "PASS"` after the latest manuscript edit.
   - Audit formal compliance against `artifacts/01_design.md`: abstract and main-text word/page limits, JEL codes, keywords, double-blind anonymization (when required), replication package readiness, and clean `pdflatex` + `bibtex` compilation.
   - Populate `paper/submission/response_to_referees.md` mapping every item (`M1..Mk`, `m1..mj`) to the exact revision or technical justification with section/table references.
   - Draft `paper/submission/cover_letter.md` (max 1 page, zero clichés): title, JEL codes, research question and headline magnitude, journal fit, and originality/conflict-of-interest statement.
6. Update `## Current Focus` in `STATE.md`.
7. **Conversational Approval:** Present the submission readiness checklist and ask the researcher in chat whether to confirm `stage_5_submission: "APPROVED"`.

## Rules and Constraints
- During Referee #2 critique (Sub-task A), remain strictly **read-only** over `paper/` and `code/`; never soften real methodological flaws with generic praise.
- Never finalize the submission package while `integrity.manuscript_check != "PASS"` or after unverified edits to `paper/sections/*.tex`.
- Never mark `stage_5_submission: "APPROVED"` without explicit researcher confirmation in chat.

## Output Format
- Target files:
  - `artifacts/05_referee_report.md` (`Simulated Recommendation: Reject | Major Revision | Minor Revision`, `## 1. Critical Summary of Contribution`, `## 2. Major Objections`, `## 3. Minor Objections`).
  - `paper/submission/cover_letter.md` and `paper/submission/response_to_referees.md`.

## Completion Criteria
- `artifacts/05_referee_report.md` delivers actionable objections, all substantive revisions pass `ceteris-check`, `paper/main.tex` compiles with zero errors or undefined citations, `cover_letter.md` and `response_to_referees.md` contain zero `TBD` entries, and the researcher confirms `stage_5_submission: "APPROVED"`.
