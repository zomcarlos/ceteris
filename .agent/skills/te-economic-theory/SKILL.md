---
name: te-economic-theory
description: Inject across Phases 3 to 7 when active_domains includes TE to enforce axiomatic rigor, equilibrium existence/uniqueness, and comparative statics.
phase: domain
subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
---

# TE — Economic Theory

## Objective
Enforce formal rigor in microeconomic, macroeconomic, and game-theoretic models: explicit primitives, equilibrium existence/uniqueness, and verifiable proofs.

## Required Inputs
- `STATE.md` (`"TE"` present in `active_domains`)
- Active phase artifacts (`artifacts/01..04*` or `paper/sections/*.tex`)

## Procedure
1. Verify that the economic environment explicitly defines: set of agents, action/choice spaces, preferences/payoffs, endowments, technology, information structure, and timing.
2. Require explicit `Assumption` statements for continuity, concavity/quasi-concavity, monotonicity, Inada conditions, or single-crossing properties.
3. Name the exact equilibrium concept (Walrasian, Nash, Subgame Perfect, Perfect Bayesian, Markov Perfect, Recursive Competitive / DSGE) and separate existence from uniqueness.
4. Verify comparative statics derivations (Implicit Function Theorem, Envelope Theorem, or Milgrom-Shannon/Topkis monotone comparative statics), noting ambiguous signs when income and substitution effects compete.
5. Pair every formal proposition with concise economic intuition grounded in agents' marginal incentives.

## Rules and Constraints
- Never state a `Proposition`, `Theorem`, or `Lemma` without a complete proof (in-text or appendix) or an exact citation to the canonical result in `paper/refs.bib`.
- Never overload the same mathematical symbol for distinct objects without clear indexing.
- Never assume interior solutions without checking boundary, non-negativity, or participation/incentive-compatibility constraints (IR/IC).

## Output Format
- Target file: integrated into the active process skill's artifact or `.tex` section.
- Required structure (for formal models): Primitives -> Timing/Information -> Equilibrium Definition -> Propositions + Proofs -> Comparative Statics.

## Completion Criteria
- Every assumption, optimality/equilibrium condition, and comparative static sign is explicitly proved with zero hand-waving steps.
