---
name: cd-econometric-code
description: Use in Phase 4 to write reproducible scripts in code/scripts/, run baseline and robustness estimations, and export auditable results to code/outputs/.
phase: 4
subagent: empirical-agent
---

# CD — Econometric Code

## Objective
Implement deterministic cleaning, descriptive statistics, baseline estimation, and robustness scripts in `code/scripts/`, exporting all auditable outputs to `code/outputs/`.

## Required Inputs
- `STATE.md` (`gate_2_lit_rigor == "APPROVED"`)
- `artifacts/03_rigor_audit.md`
- `artifacts/04_data_lineage.md`
- Raw/source data in `data/`

## Procedure
1. Read `STATE.md` and refuse execution if `gate_2_lit_rigor != "APPROVED"`.
2. Structure numbered scripts in `code/scripts/` (e.g., `01_prepare_data`, `02_descriptives`, `03_main_models`, `04_robustness`) in the project language (Python, R, Julia, or Stata), pinning a fixed random seed whenever resampling or simulation is used.
3. Implement the exact specification, variance-covariance estimator, and diagnostic/robustness battery mandated in `artifacts/03_rigor_audit.md` and `artifacts/04_data_lineage.md`.
4. Execute scripts locally and export machine-readable artifacts (`.csv`, `.json`, or clean `.log`) to `code/outputs/` containing point estimates, standard errors, $t$/$z$-statistics, $p$-values, confidence intervals, $N$, $R^2$, and diagnostics.
5. Verify that a clean end-to-end rerun reproduces byte-consistent numerical outputs in `code/outputs/`.

## Rules and Constraints
- Strictly forbidden to simulate, fabricate, or manipulate observations, estimates, or $p$-values to achieve significance (except explicit Monte Carlo designs declared in `01_design.md`).
- Never hardcode local absolute paths; always resolve paths relative to repository root.
- Never omit robustness checks scheduled in `03_rigor_audit.md` because results weaken $H_1$.

## Output Format
- Target files: executable scripts in `code/scripts/` and auditable tables/logs in `code/outputs/`.
- Required structure in `code/outputs/`: structured data files (`.csv`/`.json`) + clean execution log with exit code `0`.

## Completion Criteria
- Every script in `code/scripts/` exits with status `0` and populates `code/outputs/` with all empirical numbers required for tables and text.
