---
name: dv-development-economics
description: Inject across Phases 3 to 7 when active_domains includes DV to audit microdata, causal identification (DiD, IV, RDD, Matching), and external validity.
phase: domain
subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
---

# DV — Development & Applied Microeconometrics

## Objective
Enforce identification rigor and microdata best practices in Development Economics, Public Policy, Labor, and Human Capital research.

## Required Inputs
- `STATE.md` (`"DV"` present in `active_domains`)
- Active phase artifacts (`artifacts/01..04*`, `code/`, `paper/`)

## Procedure
1. **Causal Identification Checklist (by design):**
   - **DiD / Event Study:** test pre-trends via dynamic event studies, verify no-anticipation, and diagnose staggered adoption. Under staggered treatment with heterogeneous effects, require heterogeneity-robust estimators (Callaway & Sant'Anna, Sun & Abraham, Borusyak et al., or de Chaisemartin & D'Haultfoeuille) rather than static TWFE alone.
   - **Instrumental Variables (IV):** establish relevance (Olea-Pflueger effective $F$ / Kleibergen-Paap $F$), exclusion restriction (institutional argument + placebo tests on untreated subsamples), monotonicity (LATE vs. ATE interpretation), and shift-share/Bartik share-vs.-shock assumptions when applicable.
   - **RDD:** report running-variable manipulation test (McCrary / Cattaneo-Jansson-Ma), covariate continuity at the cutoff, MSE-optimal bandwidth (Calonico-Cattaneo-Titiunik), and sensitivity to bandwidths and local polynomial order (prefer local linear over high-order global polynomials).
   - **Matching / Selection on Observables:** classify strictly as `CONDITIONAL_ASSOCIATION` unless supported by extraordinary institutional exogeneity; report common support, standardized balance tables, and sensitivity to unobservables (Oster $\delta$ or Rosenbaum bounds).
2. **Microdata & Complex Surveys:** account for survey weights, stratification/clustering (e.g., census/household surveys), differential panel attrition, spatial/temporal price deflation, and justified trimming/winsorizing rules.
3. **Mechanisms & Heterogeneity:** distinguish reduced-form effects, intermediate channels, geographic/general-equilibrium spillovers, and external validity limits.

## Rules and Constraints
- Never include post-treatment outcomes ("bad controls") in the baseline specification.
- Never extrapolate a local LATE to the full population without characterizing the complier group.
- Never omit economic magnitude relative to the control/pre-treatment mean and standard deviation.

## Output Format
- Target file: integrated into active artifacts, scripts, and `.tex` sections.
- Required empirical elements: control/pre-treatment outcome mean, identification validity diagnostics (pre-trends, first-stage $F$, or McCrary), and relative economic magnitude.

## Completion Criteria
- All quasi-experimental identification assumptions and complex survey/microdata adjustments are verified and documented.
