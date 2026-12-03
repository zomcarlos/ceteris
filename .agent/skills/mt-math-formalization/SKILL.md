---
name: mt-math-formalization
description: Use in Phase 4 to verify algebraic derivations, first/second-order conditions, and unified mathematical notation in the paper's equations.
phase: 4
subagent: empirical-agent
---

# MT — Mathematical Formalization

## Objective
Establish unified mathematical notation and verify every algebraic derivation, optimality condition, and estimable equation prior to prose drafting.

## Required Inputs
- `STATE.md` (`gate_2_lit_rigor == "APPROVED"`)
- `artifacts/01_design.md`
- `artifacts/03_rigor_audit.md`
- Active domain skills (`TE`, `EM`, `DV`, or `EI`)

## Procedure
1. Read `STATE.md` and refuse execution if `gate_2_lit_rigor != "APPROVED"`.
2. Enforce one-to-one symbol-to-concept mapping (italic scalars, consistent vector/matrix notation, Greek population parameters, hatted estimators $\hat{\beta}$).
3. Verify step-by-step first-order conditions (FOC), second-order conditions (SOC / Hessian / concavity), Kuhn-Tucker multipliers, Jacobians, and asymptotic limits.
4. Check dimensional and unit consistency across every equality (rates vs. levels, flows vs. stocks, log-point approximations vs. exact percentage changes $\exp(\hat{\beta}) - 1$).
5. Insert only verified formal blocks (`equation`, `align`, `assumption`, `proposition`, `proof`) into `paper/sections/03_method.tex` (or a dedicated mathematical appendix).

## Rules and Constraints
- Never reuse the same symbol for both summation index and upper bound (e.g., $\sum_{t=1}^{t}$).
- Never mix population parameters ($\beta, \varepsilon_{it}$) with sample analogs ($\hat{\beta}, \hat{u}_{it}$) inside the same equation.
- Never draft narrative introduction, literature, or discussion prose (exclusive to `writing-agent`).

## Output Format
- Target file: formal mathematical blocks in `paper/sections/03_method.tex` (plus optional symbolic verification script in `code/scripts/`).
- Required structure: compilable LaTeX math environments with `\label{eq:...}` and zero `amsmath`/`amsthm` errors.

## Completion Criteria
- All equations and proofs compile cleanly in `pdflatex`, maintain dimensional consistency, and follow unified notation.
