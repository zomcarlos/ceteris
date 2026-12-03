---
description: Phase 5 — Verify gate_2_lit_rigor == APPROVED and invoke empirical-agent with vz-tables-figures to build booktabs tables and vector figures from code/outputs/.
---

# Workflow `phase-5-visualization`

1. Read `STATE.md`:
   - If `gate_2_lit_rigor != "APPROVED"`, refuse execution immediately.
   - Verify `code/outputs/` contains real outputs generated in Phase 4; otherwise halt and request Phase 4 first.
2. Set `current_phase: 5` in `STATE.md`.
3. Invoke isolated `empirical-agent` loading `.agent/rules/core.md`, `.agent/skills/vz-tables-figures/SKILL.md`, and active domain skills:
   - Generate LaTeX tables in `paper/tables/*.tex` and figures in `paper/figures/` programmatically from `code/outputs/`.
4. Direct the researcher to run `.agent/workflows/integrity-gate.md` (Auto Gate A) followed by manual approval of `gate_3_results: "APPROVED"` in `STATE.md`.
