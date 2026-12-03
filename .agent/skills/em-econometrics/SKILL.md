---
name: em-econometrics
description: Inject across Phases 3 to 7 when active_domains includes EM to validate specification, asymptotic properties, time series, panels, and inference.
phase: domain
subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
---

# EM — Econometrics

## Objective
Ensure rigor in econometric specification, identification/regularity conditions, finite-sample and asymptotic properties, time-series/panel diagnostics, and valid statistical inference.

## Required Inputs
- `STATE.md` (`"EM"` present in `active_domains`)
- Active phase artifacts (`artifacts/01..04*`, `code/`, `paper/`)

## Procedure
1. State the assumed data-generating process (DGP), moment conditions ($\mathbb{E}[u_i \mid X_i] = 0$ vs. $\mathbb{E}[Z_i' u_i] = 0$), strict vs. sequential exogeneity in panels, and relevant asymptotic regime ($N \to \infty$, $T \to \infty$, or $(N,T) \to \infty$).
2. **Time Series & Macroeconometrics:** require unit-root/stationarity tests (ADF, PP, KPSS), integration order, cointegration checks (Johansen/Engle-Granger) when warranted, parsimonious lag selection (BIC/AIC), dynamic stability (roots inside unit circle), residual serial-correlation diagnostics, and HAC/Newey-West inference. For forecasting, enforce strict out-of-sample windows without data leakage plus predictive accuracy tests (e.g., Diebold-Mariano).
3. **Panels & Cross-Section:** diagnose Nickell bias in short-$T$ dynamic panels with fixed effects, validate GMM estimators (Arellano-Bond/Blundell-Bond: AR(2) test and instrument-proliferation check in Hansen/Sargan), and distinguish average marginal effects from marginal effects at the mean in nonlinear models (checking incidental parameters).
4. **Inference:** justify the variance-covariance estimator formally (HC1/HC3 heteroskedasticity, clustering at treatment/spatial-temporal correlation level, wild cluster bootstrap when clusters $< 40$).

## Rules and Constraints
- Never interpret $p > 0.05$ as proof of a zero effect without reporting confidence intervals or minimum detectable effect (MDE)/power.
- Never compare $R^2$ across models with differently transformed dependent variables (e.g., $y$ vs. $\ln y$).
- Never select specifications via p-hacking or selectively omit unfavorable diagnostic tests.

## Output Format
- Target file: integrated into active artifacts (`03_rigor_audit.md`, `04_data_lineage.md`), scripts (`code/`), or sections (`paper/`).
- Required fields in empirical results: point estimate, standard error in parentheses, exact fixed effects/lags specification, effective $N$, cluster count (if applicable), and diagnostic test statistics.

## Completion Criteria
- Estimator, consistency conditions, diagnostic tests, and standard errors align rigorously with the empirical dependence structure.
