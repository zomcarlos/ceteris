---
name: dd-data-lineage
description: Use in Phase 4 to document data provenance, temporal coverage, sample filters, deflators, and operational variable definitions in 04_data_lineage.md.
phase: 4
subagent: empirical-agent
---

# DD — Data & Provenance

## Objective
Document complete end-to-end lineage from `data/raw/` to the final analytical dataset, guaranteeing full reproducibility of merges, sample filters, deflators, and variable definitions.

## Required Inputs
- `STATE.md` (`gate_2_lit_rigor == "APPROVED"`)
- `artifacts/01_design.md`
- `artifacts/03_rigor_audit.md`
- `data/README.md` and available source schema in `data/`

## Procedure
1. Read `STATE.md` and refuse execution if `gate_2_lit_rigor != "APPROVED"`.
2. Catalog each primary source (producing institution, frequency, spatial/individual granularity, time span, and public access URL).
3. Specify the exact cleaning sequence: merge keys and match rates, missing-value handling, justified outlier rules (winsorizing/trimming), monetary deflation (official price index and base period), and observation counts dropped at each step.
4. Build the operational variable dictionary covering dependent, treatment/explanatory, control, fixed-effect, weight, and instrumental variables.
5. Update `data/README.md` whenever new public download instructions or checksums are needed.

## Rules and Constraints
- Never commit raw datasets in `data/raw/` or expose individual identifiers (tax IDs, personal names, restricted microdata).
- Never impute missing values in the dependent variable or primary treatment variable without explicit authorization recorded in `STATE.md`.

## Output Format
- Target file: `artifacts/04_data_lineage.md`
- Required structure: `## 1. Primary Sources`, `## 2. Filters, Deflators, and Transformations`, and `## 3. Analytical Variable Dictionary`.

## Completion Criteria
- `artifacts/04_data_lineage.md` enables reconstructing the analytical sample from scratch with zero implicit decisions and within ~1,500 tokens.
