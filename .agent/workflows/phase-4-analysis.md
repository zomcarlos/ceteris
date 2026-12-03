---
description: Phase 4 — Verify gate_2_lit_rigor == APPROVED and invoke empirical-agent with dd-data-lineage, mt-math-formalization, cd-econometric-code, and active domains.
---

# Workflow `phase-4-analysis`

1. Read `STATE.md`:
   - If `gate_2_lit_rigor != "APPROVED"`, refuse execution immediately and report the blocking gate.
   - Resolve active domain skills from `active_domains`.
2. Set `current_phase: 4` in `STATE.md`.
3. Invoke isolated `empirical-agent` loading `.agent/rules/core.md`, `.agent/skills/dd-data-lineage/SKILL.md`, `.agent/skills/mt-math-formalization/SKILL.md`, `.agent/skills/cd-econometric-code/SKILL.md`, and active domain skills:
   - Document provenance and variable dictionary in `artifacts/04_data_lineage.md`.
   - Formalize equations/propositions in `paper/sections/03_method.tex` (when applicable).
   - Write and run reproducible scripts in `code/scripts/`, exporting auditable outputs to `code/outputs/`.
4. Report generated files in `code/outputs/` and direct the researcher to Phase 5 (`.agent/workflows/phase-5-visualization.md`).
