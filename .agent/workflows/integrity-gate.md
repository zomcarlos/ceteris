---
description: Cross-Cutting Gate — Invoke read-only audit-agent with in-integrity-veto and deterministic tools to emit PASS or VETO in artifacts/06_integrity_audit.md.
---

# Workflow `integrity-gate`

1. Read `STATE.md` and identify the audit stage:
   - **Auto Gate A (`gate_a_empirical_in`):** applicable after Phases 4–5 (`current_phase` 4 or 5).
   - **Auto Gate B (`gate_b_manuscript_in`):** applicable after Phase 6 (`current_phase >= 6`).
2. Invoke isolated `audit-agent` in strictly **read-only** mode over `paper/`, `code/`, and `artifacts/01..05*`, loading `.agent/rules/core.md`, `.agent/skills/in-integrity-veto/SKILL.md`, and active domain skills:
   - Run `python3 tools/check_bib.py` and `python3 tools/check_ai_cliches.py` (or `ceteris check`).
   - Cross-check every number in `paper/tables/*.tex` and `paper/sections/*.tex` against `code/outputs/`.
   - Contrast causal verbs in prose against `Permitted Inferential Scope` in `artifacts/03_rigor_audit.md`.
   - Verify zero `[HUMAN REWRITE]`, `[REESCRITA HUMANA]`, or `TBD` markers remain (Gate B).
   - Write `PASS` or `VETO` with line-level evidence to `artifacts/06_integrity_audit.md` and sync `gate_a_empirical_in` or `gate_b_manuscript_in` in `STATE.md`.
3. Report the binary verdict and, on `VETO`, list every violation blocking the next phase.
