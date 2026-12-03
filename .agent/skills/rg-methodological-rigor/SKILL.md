---
name: rg-methodological-rigor
description: Use in Phase 3 to audit identification strategy, endogeneity threats, formal assumptions, and binding inferential scope before writing code.
phase: 3
subagent: empirical-agent
---

# RG — Methodological Rigor

## Objective
Audit ex-ante the internal validity of the empirical or theoretical strategy and lock the binding inferential scope permitted in the paper prior to any estimation.

## Required Inputs
- `STATE.md` (`gate_1_design == "APPROVED"`)
- `artifacts/01_design.md`
- `artifacts/02_lit_matrix.md`
- Domain skills listed in `active_domains` (`STATE.md`)

## Procedure
1. Read `STATE.md` and refuse execution if `gate_1_design != "APPROVED"`.
2. Formalize the baseline structural/reduced-form equation or theoretical environment with explicit subscripts (individual $i$, firm $f$, municipality $m$, period $t$).
3. Systematically diagnose threats to identification: omitted variable bias, reverse causality/simultaneity, sample selection, attrition, measurement error, anticipation, and spillovers (SUTVA violations).
4. Lock `Permitted Inferential Scope` to exactly one binding category:
   - `CAUSAL` (requires credible exogenous variation + formal validity tests)
   - `CONDITIONAL_ASSOCIATION` (controlled specifications without strict exogeneity)
   - `DESCRIPTIVE_PREDICTIVE` (decompositions, forecasting, or supervised prediction)
   - `THEORETICAL_DEDUCTIVE` (formal theoretical models without causal estimation)
5. Specify the required variance-covariance estimator (clustering level, HAC/Newey-West, bootstrap) and the mandatory pre-code robustness/falsification battery.

## Rules and Constraints
- Never assign `CAUSAL` to cross-sectional OLS or fixed-effects panel regressions lacking an explicit quasi-experimental design or defensible instrument.
- Never write scripts in `code/` or edit `paper/` during this audit.
- Never alter `gate_2_lit_rigor` to `APPROVED` in `STATE.md`.

## Output Format
- Target file: `artifacts/03_rigor_audit.md`
- Required structure:
  - Header with `Status: READY_FOR_REVIEW` and `Permitted Inferential Scope: <CATEGORY>`
  - `## 1. Baseline Specification / Model`
  - `## 2. Identification Assumptions and Threats to Validity`
  - `## 3. Inference and Pre-Code Robustness Plan`

## Completion Criteria
- `artifacts/03_rigor_audit.md` declares a single binding inferential scope, testable assumptions, and a complete inference/robustness plan within ~1,500 tokens.
