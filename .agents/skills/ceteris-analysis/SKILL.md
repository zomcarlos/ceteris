---
name: ceteris-analysis
description: Stage 3 of 5 — Document data lineage (artifacts/04_data_lineage.md), formalize equations, run reproducible econometric code (code/scripts -> code/outputs), and generate publication booktabs tables and vector figures.
kind: stage
stage: 3
---

# Stage 3: Ceteris Analysis — Data, Formal Model, Code & Visuals

## Objective
Execute the complete empirical and/or formal-modeling pipeline modularly: document data provenance (`artifacts/04_data_lineage.md`), verify mathematical equations (`paper/sections/03_method.tex`), run deterministic estimation scripts (`code/scripts/` -> `code/outputs/`), and generate publication-grade LaTeX tables (`paper/tables/`) and figures (`paper/figures/`).

## Required Inputs
- `STATE.md` (`stages.stage_2_literature == "APPROVED"`, plus `active_domains`)
- `artifacts/01_design.md`, `artifacts/03_rigor_audit.md`
- Source data in `data/` (for empirical papers) and active domain skills in `.agents/skills/domain-*/SKILL.md`

## Procedure
1. Read `STATE.md` and `artifacts/03_rigor_audit.md`. If `stages.stage_2_literature != "APPROVED"`, warn concisely and ask whether to confirm Stage 2 first or proceed anyway.
2. Load active domain skills (`active_domains`). Set `current_stage: 3` and `stages.stage_3_analysis: "IN_PROGRESS"`.
3. **Interactive-First Intake:** Because Stage 3 often spans multiple turns, check which sub-deliverables already exist and ask only 1–2 brief questions if unclear (e.g., where the raw dataset resides, preferred language Python/R/Julia/Stata, or which sub-task to work on next: Data Lineage, Formal Math, Estimation Code, or Tables & Figures).
4. **Sub-task A — Data Lineage (`artifacts/04_data_lineage.md`):**
   - Catalog primary sources (institution, frequency, granularity, span, public URL), exact cleaning/merge sequence, missing-value handling, outlier rules, monetary deflation (index + base period), dropped-observation counts, and operational variable dictionary. Update `data/README.md` if needed.
5. **Sub-task B — Mathematical Formalization (when applicable, formal blocks in `paper/sections/03_method.tex`):**
   - Enforce one-to-one symbol mapping (italic scalars, Greek population parameters vs. hatted estimators $\hat{\beta}$), verify FOC/SOC/Kuhn-Tucker/Jacobian derivations and dimensional consistency (e.g., exact $\exp(\hat{\beta})-1$ vs. log-point approximations), and insert only verified formal LaTeX environments (`equation`, `align`, `assumption`, `proposition`, `proof`).
6. **Sub-task C — Reproducible Econometric Code (`code/scripts/` -> `code/outputs/`):**
   - Create numbered scripts (`01_prepare_data`, `02_descriptives`, `03_main_models`, `04_robustness`) with fixed random seeds and relative paths from repo root.
   - Implement the exact specification, variance-covariance estimator, and robustness battery from `artifacts/03_rigor_audit.md`.
   - Run scripts locally and export machine-readable auditable outputs (`.csv`, `.json`, clean `.log` with exit code `0`) containing point estimates, SEs, $t$/$z$-stats, $p$-values, CIs, $N$, $R^2$, and diagnostics. Verify clean reruns reproduce byte-consistent numbers.
7. **Sub-task D — Publication Tables & Figures (`paper/tables/`, `paper/figures/`):**
   - Generate `paper/tables/*.tex` programmatically from `code/outputs/` using `booktabs` (`\toprule`, `\midrule`, `\bottomrule`, zero vertical rules), consistent decimal precision, SEs in parentheses below coefficients, FE/control indicator rows (`Yes`/`No`), $N$, diagnostics, and self-contained `\footnotesize \textit{Notes:}`.
   - Generate figures in `paper/figures/` (vector `.pdf`/`.eps`, grayscale-legible, colorblind-safe, explicit axis units, visible confidence intervals for event studies/IRFs).
8. Update `## Current Focus` in `STATE.md` at the end of each working turn.
9. **Empirical Integrity Check & Approval:** Once outputs and tables/figures are complete, prompt the researcher to run `ceteris-check` (Empirical Check) so `integrity.empirical_check` reaches `"PASS"`, then ask in chat for confirmation to mark `stage_3_analysis: "APPROVED"` and move to `ceteris-write`.

## Rules and Constraints
- Strictly forbidden to simulate, fabricate, or manipulate data, estimates, or $p$-values (except explicit Monte Carlo designs declared in `01_design.md`).
- Never omit scheduled robustness checks in `03_rigor_audit.md` because results weaken $H_1$.
- Never transcribe numbers manually into tables without programmatic binding to `code/outputs/`.
- Never commit raw datasets under `data/raw/` (except `.gitkeep`) or expose restricted microdata/PII.
- Never impute dependent or primary treatment variables without explicit authorization logged in `STATE.md`.
- Never mix population parameters ($\beta, \varepsilon_{it}$) with sample analogs ($\hat{\beta}, \hat{u}_{it}$) in the same equation, or overload summation indices ($\sum_{t=1}^{t}$).
- Never draft narrative Introduction, Literature, or Discussion prose during Stage 3.

## Output Format
- Target files: `artifacts/04_data_lineage.md` (`## 1. Primary Sources`, `## 2. Filters, Deflators, and Transformations`, `## 3. Analytical Variable Dictionary`), formal math blocks in `paper/sections/03_method.tex`, runnable scripts in `code/scripts/`, auditable outputs in `code/outputs/`, standalone `\input{tables/...}` fragments in `paper/tables/`, and vector plots in `paper/figures/`.

## Completion Criteria
- All scripts exit `0`, outputs in `code/outputs/` match `paper/tables/` verbatim, `integrity.empirical_check == "PASS"` via `ceteris-check`, and the researcher confirms approval of `stage_3_analysis`.
