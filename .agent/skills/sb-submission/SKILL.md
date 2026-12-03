---
name: sb-submission
description: Use at the end of Phase 7 to align final formatting with the target journal, draft the cover letter, and build the referee response matrix.
phase: 7
subagent: writing-agent
---

# SB — Submission Package

## Objective
Assemble the final journal submission package compliant with `target_journal` guidelines, producing an executive cover letter and a point-by-point response matrix to `05_referee_report.md`.

## Required Inputs
- `STATE.md` (`gate_b_manuscript_in == "PASS"`)
- `artifacts/01_design.md` (target journal guidelines)
- `artifacts/05_referee_report.md`
- `artifacts/06_integrity_audit.md` (`Verdict: PASS`)
- `paper/main.tex`, `paper/sections/*.tex`, `paper/refs.bib`

## Procedure
1. Read `STATE.md` and refuse execution if `gate_b_manuscript_in != "PASS"`.
2. Audit formal journal compliance against `artifacts/01_design.md`: abstract and main-text word limits, JEL codes, keywords, double-blind anonymization (when required), and clean `pdflatex` + `bibtex` compilation.
3. Populate `paper/submission/response_to_referees.md` mapping every item (`M1..Mk`, `m1..mj`) in `artifacts/05_referee_report.md` to the exact revision or technical justification, citing exact section/table locations.
4. Draft `paper/submission/cover_letter.md` (max 1 page): title, JEL codes, research question and headline magnitude, journal fit, and originality/conflict-of-interest statement.

## Rules and Constraints
- Any substantive revision to `paper/sections/*.tex` in response to Referee #2 requires re-running `.agent/workflows/integrity-gate.md` (`IN`) before finalizing submission.
- Never alter `gate_4_submission` to `APPROVED` in `STATE.md` (exclusive to the researcher).

## Output Format
- Target files: `paper/submission/cover_letter.md`, `paper/submission/response_to_referees.md`, and final formatting adjustments in `paper/main.tex`.
- Required structure: concise cliché-free cover letter and traceable response table in `response_to_referees.md`.

## Completion Criteria
- `paper/main.tex` compiles with zero errors or undefined citations, and `cover_letter.md` + `response_to_referees.md` contain zero `TBD` entries, awaiting human approval at `gate_4_submission`.
