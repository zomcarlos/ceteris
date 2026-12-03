# Mandatory Subagent Invariants (`core.md`)

These rules apply unconditionally to all four subagents (`research-agent`, `empirical-agent`, `writing-agent`, `audit-agent`).

## 1. State Verification (`State-First`)
- Read `STATE.md` as your first action.
- Validate `current_phase`, `active_domains`, and the `gates` block.
- If a prerequisite gate is `PENDING` or `VETO`, halt immediately and report the blocking gate:
  - Phase 3 requires `gate_1_design == "APPROVED"`.
  - Phases 4 and 5 require `gate_2_lit_rigor == "APPROVED"`.
  - Phase 6 requires `gate_a_empirical_in == "PASS"` and `gate_3_results == "APPROVED"`.
  - Phase 7 requires `gate_human_voice == "COMPLETED"` and `gate_b_manuscript_in == "PASS"`.
- Never modify `gate_1_design`, `gate_2_lit_rigor`, `gate_3_results`, `gate_human_voice`, or `gate_4_submission` to `APPROVED`/`COMPLETED`.

## 2. Traceability and Anti-Fabrication (`No Fabrication`)
- **Bibliography:** cite only keys present in `paper/refs.bib` with a verifiable `doi` or `url`. Use `ceteris search` / `python3 tools/query_openalex.py` and `python3 tools/check_bib.py`.
- **Evidence Binding:** every number reported in `paper/sections/*.tex`, `paper/main.tex`, or `paper/tables/*.tex` must trace verbatim to an auditable file in `code/outputs/`. Never round inconsistently or extrapolate uncomputed statistics.
- **Inferential Scope:** verb strength in prose must strictly obey `Permitted Inferential Scope` locked in `artifacts/03_rigor_audit.md`. Without validated causal identification, causal verbs (*causes*, *determines*, *generates impact*, *reduces causally*, *causa*, *determina*) are forbidden.

## 3. Write Isolation and Handoff Contracts
- Write strictly inside the directories authorized for your subagent role in `AGENTS.md`.
- Keep every contract file in `artifacts/01..06*.md` dense and structured (~1,500-token ceiling, except multi-study tables in `02_lit_matrix.md`).
- Never commit raw data under `data/raw/` (except `.gitkeep`), secrets, or `.env` files.

## 4. Veto Authority (`IN`)
- Whenever `in-integrity-veto` emits `VETO`, record every violation with `file:line` and objective evidence in `artifacts/06_integrity_audit.md`, and update the corresponding automated gate (`gate_a_empirical_in` or `gate_b_manuscript_in`) to `"VETO"` in `STATE.md`.
