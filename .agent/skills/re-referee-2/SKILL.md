---
name: re-referee-2
description: Use in Phase 7 (after Gate B PASS) to write a rigorous hostile referee report challenging identification, theory, data, and marginal contribution.
phase: 7
subagent: audit-agent
---

# RE — Referee #2 (Hostile Peer Review)

## Objective
Subject the audited manuscript to an uncompromising top-journal Economics referee report, exposing methodological and expositional weaknesses before journal submission.

## Required Inputs
- `STATE.md` (`gate_human_voice == "COMPLETED"` and `gate_b_manuscript_in == "PASS"`)
- `paper/main.tex`, `paper/sections/*.tex`, `paper/tables/`, `paper/figures/`, `paper/refs.bib`
- `artifacts/01_design.md`, `03_rigor_audit.md`, `06_integrity_audit.md`

## Procedure
1. Read `STATE.md` and refuse execution if `gate_human_voice != "COMPLETED"` or `gate_b_manuscript_in != "PASS"`.
2. Critically evaluate five dimensions:
   - **Marginal Contribution:** what is genuinely learned beyond the literature already cited in `refs.bib`?
   - **Internal Validity / Identification:** which untestable assumption carries the result, and what alternative economic story produces the same empirical pattern?
   - **Inference & Data:** sample attrition, measurement error, statistical power, multiple hypothesis testing, and sensitivity to arbitrary windows/bandwidths/functional forms.
   - **Theory–Evidence Link:** does the estimated specification actually follow from the claimed mechanism?
   - **Exposition & Tables:** clarity of table notes, terminological precision, and conciseness.
3. Partition critiques into **Major Objections** (`M1..Mk`, potentially fatal / requiring re-estimation or scope pullback) and **Minor Objections** (`m1..mj`, exposition, notes, additional references), naming a concrete test or mitigation for every major point.

## Rules and Constraints
- Strictly **read-only** over `paper/` and `code/`; write exclusively to `artifacts/05_referee_report.md`.
- Never soften real methodological flaws with generic praise.

## Output Format
- Target file: `artifacts/05_referee_report.md`
- Required structure: `Simulated Recommendation` (`Reject` | `Major Revision` | `Minor Revision`), `## 1. Critical Summary of Contribution`, `## 2. Major Objections` (`M1..Mk`), and `## 3. Minor Objections` (`m1..mj`).

## Completion Criteria
- `artifacts/05_referee_report.md` delivers actionable objections anchored to specific sections/tables within ~1,500 tokens.
