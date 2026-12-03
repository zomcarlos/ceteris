---
name: vz-tables-figures
description: Use in Phase 5 to generate publication-grade booktabs LaTeX tables and vector figures directly from code/outputs/ into paper/tables/ and paper/figures/.
phase: 5
subagent: empirical-agent
---

# VZ — Visualization & Tables

## Objective
Convert audited outputs from `code/outputs/` into publication-grade Economics LaTeX tables (`booktabs`) and readable vector figures in `paper/tables/` and `paper/figures/`.

## Required Inputs
- `STATE.md` (`gate_2_lit_rigor == "APPROVED"`)
- `code/outputs/` (real estimation outputs generated in Phase 4)
- `artifacts/01_design.md` (target journal style rules)

## Procedure
1. Read `STATE.md` and refuse execution if `gate_2_lit_rigor != "APPROVED"` or `code/outputs/` contains no real outputs.
2. Generate `paper/tables/*.tex` programmatically from `code/outputs/`:
   - Use `booktabs` exclusively (`\toprule`, `\midrule`, `\bottomrule`) with zero vertical rules.
   - Standardize decimal precision (typically 3 or 4 decimals), standard errors in parentheses directly below coefficients, explicit fixed-effect/control rows (`Yes`/`No`), sample size $N$, and fit/diagnostic metrics.
   - Include self-contained table notes (`\footnotesize \textit{Notes:}`) defining dependent-variable units, standard-error estimator, and significance stars (`* p<0.10, ** p<0.05, *** p<0.01`) only when accepted by the target journal.
3. Generate figures in `paper/figures/` (vector `.pdf`/`.eps`, plus high-DPI `.png` if required):
   - Use restrained, colorblind-safe, grayscale-legible palettes, no heavy chartjunk, explicit axis units, and visible confidence intervals for event-study or IRF plots.

## Rules and Constraints
- Never transcribe numbers manually into tables without programmatic binding to `code/outputs/`.
- Never truncate vertical axes misleadingly or omit confidence bands on estimated graphical points.

## Output Format
- Target files: `paper/tables/*.tex`, `paper/figures/*`, and generator script in `code/scripts/`.
- Required structure: standalone `.tex` fragments ready for `\input{tables/...}` in `paper/main.tex`.

## Completion Criteria
- All tables and figures compile cleanly in `paper/main.tex` without critical overfull `\hbox` warnings and match `code/outputs/` exactly.
