---
name: ei-industrial-organization
description: Inject across Phases 3 to 7 when active_domains includes EI to structure market definition, market power, regulation, demand estimation, and auctions.
phase: domain
subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
---

# EI — Industrial Organization & Regulation

## Objective
Enforce theoretical and empirical rigor in Empirical Industrial Organization (NEIO), competition policy, economic regulation, structural demand/production estimation, and market/auction design.

## Required Inputs
- `STATE.md` (`"EI"` present in `active_domains`)
- Active phase artifacts (`artifacts/01..04*`, `code/`, `paper/`)

## Procedure
1. **Market Definition & Institutional Environment:** define relevant product and geographic markets, regulatory regime (price cap, rate of return, regulated auctions, centralized dispatch), entry barriers, and horizontal/vertical structure.
2. **Reject Naive SCP Regressions:** never regress prices or profits directly on concentration indices (HHI, $CR_4$) while claiming causal market-power effects, since market structure and markups are jointly determined in equilibrium.
3. **Demand & Markup Estimation (when applicable):**
   - Explicitly treat price endogeneity ($\mathbb{E}[\xi_{jt} p_{jt}] \neq 0$) and justify instruments (cost shifters, Hausman instruments, BLP rival characteristics, or Gandhi-Houde differentiation IVs).
   - In Logit/Nested Logit/BLP models, define the outside good, report own- and cross-price elasticities, and specify supply conduct used to recover marginal costs.
4. **Production Functions & Productivity (TFP):** address input simultaneity and exit selection via control-function methods (Olley-Pakes, Levinsohn-Petrin, Ackerberg-Cave-Frazer, or Gandhi-Navarro-Rivers), distinguishing physical productivity (TFPQ) from revenue productivity (TFPR) when firm-level prices are unobserved.
5. **Regulation & Auctions:** formalize asymmetric information (adverse selection / moral hazard), auction format (first-price, second-price, uniform, multi-unit), reserve-price rules, and strategic bidding incentives.

## Rules and Constraints
- Never equate observed accounting margins with economic markups ($(P - MC)/P$) without justifying marginal-cost measurement (including opportunity cost).
- Never claim welfare gains without decomposing consumer surplus, producer profits, and fiscal cost/deadweight loss.

## Output Format
- Target file: integrated into active artifacts, scripts, and `.tex` sections.
- Required structure: institutional/regulatory characterization -> firm conduct & equilibrium -> demand/cost/conduct identification -> efficiency and welfare implications.

## Completion Criteria
- Price/quantity/concentration simultaneity and sector-specific regulatory rules are formally addressed with zero invalid SCP shortcuts.
