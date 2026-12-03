---
description: Initialize STATE.md with paper metadata, language, active domains, and clean template artifacts for a new research project.
---

# Workflow `init-paper`

1. Gather from the researcher (if not already provided in the prompt):
   - `paper_id` (e.g., `credit-panel-2026`)
   - Provisional `title`
   - `language` (`en-US` or `pt-BR`)
   - Initial `target_journal` (or `"TBD"`)
   - `active_domains`: up to 2 domain codes from installed `phase: domain` skills (`TE`, `EM`, `DV`, `EI`)
2. Update `STATE.md` (or run `ceteris init` locally):
   - Populate metadata fields.
   - Set `current_phase: 1` and reset all entries under `gates` to `"PENDING"`.
3. Confirm that `artifacts/01..06*.md` are in clean `PENDING` state and update the provisional title in `paper/main.tex`.
4. Notify the researcher that the repository is initialized and ready for Phase 1 (`.agent/workflows/phase-1-conception.md`).
