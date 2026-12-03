---
description: Phase 3 — Verify gate_1_design == APPROVED and orchestrate research-agent (lt-literature-review) + empirical-agent (rg-methodological-rigor) with active domains.
---

# Workflow `phase-3-literature`

1. Read `STATE.md`:
   - If `gate_1_design != "APPROVED"`, refuse execution immediately and report that manual human approval of `gate_1_design` in `STATE.md` is required.
   - Resolve installed domain skills matching `active_domains` (`TE`, `EM`, `DV`, `EI`, or community domains).
2. Set `current_phase: 3` in `STATE.md`.
3. **Step 3A (`research-agent`):** invoke isolated subagent loading `.agent/rules/core.md`, `.agent/skills/lt-literature-review/SKILL.md`, and active domain skills.
   - Use `python3 tools/query_openalex.py` / `ceteris search` (and/or local Zotero) to populate `paper/refs.bib` (mandatory `doi`/`url`) and `artifacts/02_lit_matrix.md`.
4. **Step 3B (`empirical-agent`):** after `02_lit_matrix.md` completes, invoke isolated subagent loading `.agent/rules/core.md`, `.agent/skills/rg-methodological-rigor/SKILL.md`, and active domain skills.
   - Read `artifacts/01_design.md` and `artifacts/02_lit_matrix.md`, then write `artifacts/03_rigor_audit.md` locking `Permitted Inferential Scope`.
5. Ask the researcher to review `02_lit_matrix.md`, `paper/refs.bib`, and `03_rigor_audit.md`, then manually set `gate_2_lit_rigor: "APPROVED"` in `STATE.md`.
