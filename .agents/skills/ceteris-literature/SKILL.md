---
name: ceteris-literature
description: Stage 2 of 5 — Build a verified bibliography (OpenAlex/Crossref) in paper/refs.bib, synthesize gaps in artifacts/02_lit_matrix.md, and audit identification & locked inferential scope in artifacts/03_rigor_audit.md.
kind: stage
stage: 2
---

# Stage 2: Ceteris Literature — Verified Literature & Methodological Rigor

## Objective
Curate a 100% verified bibliography in `paper/refs.bib`, map the exact literature gap in `artifacts/02_lit_matrix.md`, and complete an ex-ante methodological rigor audit locking the paper's `Permitted Inferential Scope` in `artifacts/03_rigor_audit.md` before writing code.

## Required Inputs
- `STATE.md` (`stages.stage_1_design == "APPROVED"`, plus `active_domains`)
- `artifacts/01_design.md`
- Active domain skills in `.agents/skills/domain-*/SKILL.md` matching `active_domains`

## Procedure
1. Read `STATE.md` and `artifacts/01_design.md`. If `stages.stage_1_design != "APPROVED"`, warn concisely and ask whether the researcher wants to confirm Stage 1 now or proceed anyway.
2. Load every domain skill matching `active_domains` (max 2, e.g., `domain-econometrics`, `domain-development`) and apply its subfield checklists throughout this stage. Set `current_stage: 2` and `stages.stage_2_literature: "IN_PROGRESS"`.
3. **Interactive-First Intake:** If the researcher has seed papers, local Zotero entries, or a preferred identification/dataset idea, absorb them immediately; otherwise ask at most 1–2 targeted questions (e.g., preferred data source or candidate identification strategy) and proceed.
4. **Verified Literature Search (`paper/refs.bib` & `artifacts/02_lit_matrix.md`):**
   - Query real seminal and frontier papers via `python3 tools/query_openalex.py --query "<terms>" --limit 5` (or `--doi "<doi>"`) and append selected works with `--append <INDEX> --bib paper/refs.bib`.
   - Verify every reference has exact metadata and a valid `doi` or institutional `url`, using clean lowercase ASCII keys (`lastnameyearword`).
   - Populate `artifacts/02_lit_matrix.md` grouped by methodological/theoretical strand, contrasting data, identification strategy, findings, and the exact gap addressed.
5. **Ex-Ante Methodological Rigor Audit (`artifacts/03_rigor_audit.md`):**
   - Formalize the baseline structural/reduced-form equation or theoretical environment with explicit subscripts ($i, f, m, t$).
   - Diagnose threats to internal/external validity: omitted variable bias, reverse causality/simultaneity, sample selection, attrition, measurement error, anticipation, and spillovers (SUTVA).
   - Lock `Permitted Inferential Scope` to exactly one binding category:
     - `CAUSAL` (requires credible exogenous variation + formal validity tests)
     - `CONDITIONAL_ASSOCIATION` (controlled specifications without strict exogeneity)
     - `DESCRIPTIVE_PREDICTIVE` (decompositions, forecasting, or supervised prediction)
     - `THEORETICAL_DEDUCTIVE` (formal theoretical models without causal estimation)
   - Specify the variance-covariance estimator (clustering level, HAC/Newey-West, bootstrap) and mandatory pre-code robustness/falsification battery.
6. Update `## Current Focus` and `## Locked Decisions` in `STATE.md`.
7. **Conversational Approval:** Summarize the curated literature gap and locked `Permitted Inferential Scope`, and ask the researcher in chat whether to revise or approve Stage 2 (`stage_2_literature: "APPROVED"`) and move to `ceteris-analysis`.

## Rules and Constraints
- Never insert any entry into `paper/refs.bib` from model memory without querying OpenAlex/Crossref or verified local Zotero data.
- Never keep entries in `paper/refs.bib` lacking both `doi` and `url`.
- Never assign `CAUSAL` to cross-sectional OLS or fixed-effects panel regressions lacking an explicit quasi-experimental design or defensible instrument.
- Never write econometric scripts (`code/`) or draft manuscript prose (`paper/sections/`) during Stage 2.
- Never mark `stage_2_literature: "APPROVED"` without explicit researcher confirmation in chat.

## Output Format
- Target files: `paper/refs.bib`, `artifacts/02_lit_matrix.md`, `artifacts/03_rigor_audit.md`.
- Required structure:
  - `02_lit_matrix.md`: comparative table (`BibTeX Key | Year | Venue | Method / Data | Main Finding | Gap / Relation | DOI / URL`) + `## Gap Synthesis`.
  - `03_rigor_audit.md`: header with `Status: READY_FOR_REVIEW` and `Permitted Inferential Scope: <CATEGORY>`, followed by `## 1. Baseline Specification / Model`, `## 2. Identification Assumptions and Threats to Validity`, and `## 3. Inference and Pre-Code Robustness Plan`.

## Completion Criteria
- Every key in `artifacts/02_lit_matrix.md` exists in `paper/refs.bib` with a verifiable `doi`/`url`, `artifacts/03_rigor_audit.md` locks a single binding inferential scope (~1,500 tokens), and the researcher confirms approval of `stage_2_literature`.
