---
name: ec-scientific-writing
description: Use in Phase 6 to draft one section at a time in paper/sections/*.tex strictly grounded in approved artifacts, code/outputs/, and paper/refs.bib.
phase: 6
subagent: writing-agent
---

# EC — Scientific Writing

## Objective
Draft concise, rigorous academic Economics prose in `paper/sections/*.tex`, one single section per invocation, anchored exclusively to `artifacts/`, `code/outputs/`, and `paper/refs.bib`.

## Required Inputs
- `STATE.md` (`gate_a_empirical_in == "PASS"` and `gate_3_results == "APPROVED"`)
- `artifacts/01_design.md`, `02_lit_matrix.md`, `03_rigor_audit.md`, `04_data_lineage.md`
- `code/outputs/`, `paper/tables/`, `paper/figures/`, and `paper/refs.bib`

## Procedure
1. Read `STATE.md` and refuse execution if `gate_a_empirical_in != "PASS"` or `gate_3_results != "APPROVED"`.
2. Confirm the single target section (`01_intro.tex`, `02_lit.tex`, `03_method.tex`, `04_results.tex`, or `05_conclusion.tex`) and manuscript language from `STATE.md` (`en-US` or `pt-BR`).
3. Follow canonical Economics paper rhetoric:
   - **Introduction:** sharp research question -> economic/empirical motivation -> design & data -> headline magnitudes -> marginal contribution vs. 3–5 core papers -> roadmap.
   - **Related Literature:** thematic organization by mechanism/method (never chronological author-by-paragraph summaries), ending on the exact gap.
   - **Empirical Strategy & Data:** seamless link between institutional setting, data (`04_data_lineage.md`), and identification (`03_rigor_audit.md`), preserving formal math blocks from `mt-math-formalization`.
   - **Results:** economic magnitude before statistical significance, exact cross-references (`Table~\ref{...}`, `Figure~\ref{...}`), mechanisms, and robustness (including null findings/limits).
   - **Conclusion:** tight synthesis of findings, policy/regulatory implications strictly bounded by the inferential scope, and honest limitations.
4. Immediately run `dn-dense-anti-ai-prose` on the newly drafted section.

## Rules and Constraints
- Never draft multiple sections in a single invocation without intermediate review.
- Never cite keys absent from `paper/refs.bib` or numbers absent from `code/outputs/` and `paper/tables/`.
- Never use causal verbs when `Permitted Inferential Scope` in `03_rigor_audit.md` is not `CAUSAL`.

## Output Format
- Target file: target section in `paper/sections/<section>.tex` (and `paper/main.tex` abstract/title when requested).
- Required structure: valid LaTeX with `\section`, `\label`, `natbib` `\citet`/`\citep`, and consistent `\ref` tags.

## Completion Criteria
- Section compiles cleanly in `paper/main.tex`, respects 100% of `03_rigor_audit.md`'s inferential scope, and has been processed by `dn-dense-anti-ai-prose`.
