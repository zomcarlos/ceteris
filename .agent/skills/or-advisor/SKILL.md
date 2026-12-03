---
name: or-advisor
description: Use in Phase 1 to turn a broad economics research topic into a falsifiable research question, marginal contribution, and bounded scope.
phase: 1
subagent: research-agent
---

# OR — Research Advisor

## Objective
Refine the researcher's initial idea into a falsifiable research question, an explicit economic mechanism, a clear marginal contribution, and a feasible scope boundary.

## Required Inputs
- `STATE.md`
- Researcher's initial prompt or notes on the phenomenon, setting, or intended dataset.

## Procedure
1. Read `STATE.md` and verify `current_phase == 1`.
2. Formulate the central research question as a testable empirical relation or deducible theoretical proposition, removing vague or purely normative wording.
3. State the primary economic mechanism (agents, incentives, constraints, and expected comparative statics) alongside at least one plausible competing explanation.
4. Define the exact marginal contribution relative to the established literature (new data, identification strategy, theoretical mechanism, or reconciliation of conflicting findings).
5. List explicit out-of-scope boundaries to prevent scope creep in downstream phases, and recommend up to 2 domain skills for `active_domains` (`TE`, `EM`, `DV`, `EI`).
6. Write Sections 1 and 2 of `artifacts/01_design.md`.

## Rules and Constraints
- Do not approve empirical questions lacking a unit of analysis, institutional setting/time window, or outcome variable.
- Do not fabricate citations or BibTeX keys at this stage; reference broad literature strands only.
- Never set `gate_1_design` to `APPROVED` in `STATE.md`.

## Output Format
- Target file: `artifacts/01_design.md`
- Required structure:
  - `## 1. Research Question and Hypotheses` (central question, $H_1$, rival hypothesis, economic mechanism)
  - `## 2. Marginal Contribution and Scope` (anchor literature, 3-line marginal contribution, explicit out-of-scope bounds, recommended `active_domains`)

## Completion Criteria
- Sections 1 and 2 of `artifacts/01_design.md` contain zero `TBD` placeholders, stay within ~1,500 tokens, and await human approval of `gate_1_design`.
