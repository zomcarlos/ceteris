---
description: Phase 6 — Verify gate_a_empirical_in == PASS and gate_3_results == APPROVED; invoke writing-agent with ec-scientific-writing followed by dn-dense-anti-ai-prose for one section.
---

# Workflow `phase-6-writing`

1. Read `STATE.md`:
   - If `gate_a_empirical_in != "PASS"` or `gate_3_results != "APPROVED"`, refuse execution immediately and report the blocking gate.
2. Confirm the single section in `paper/sections/` to draft in this run (`01_intro.tex`, `02_lit.tex`, `03_method.tex`, `04_results.tex`, or `05_conclusion.tex`).
3. Set `current_phase: 6` in `STATE.md`.
4. Invoke isolated `writing-agent` loading `.agent/rules/core.md`, `.agent/skills/ec-scientific-writing/SKILL.md`, `.agent/skills/dn-dense-anti-ai-prose/SKILL.md`, and active domain skills:
   - Draft the section strictly grounded in `artifacts/01..04*`, `code/outputs/`, `paper/tables/`, `paper/figures/`, and `paper/refs.bib`.
   - Run `python3 tools/check_ai_cliches.py` on the section, strip mechanical clichés, and insert `% [HUMAN REWRITE | reason: ...]` markers on high-authorship passages.
5. Present the numbered list of `[HUMAN REWRITE]` items to the researcher. Once all sections are author-revised (`gate_human_voice: "COMPLETED"`), proceed to `.agent/workflows/integrity-gate.md` (Auto Gate B).
