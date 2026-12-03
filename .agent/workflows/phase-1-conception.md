---
description: Phase 1 — Invoke research-agent with or-advisor and rv-journals-jel to define research question, scope, JEL codes, and target journal in artifacts/01_design.md.
---

# Workflow `phase-1-conception`

1. Read `STATE.md` and confirm paper metadata and the researcher's topic prompt.
2. Invoke an isolated `research-agent` subagent instructed to:
   - Read `.agent/rules/core.md`, `STATE.md`, `.agent/skills/or-advisor/SKILL.md`, and `.agent/skills/rv-journals-jel/SKILL.md`.
   - Write exclusively to `artifacts/01_design.md` (and update only `jel_codes`, `target_journal`, and suggested `active_domains` in `STATE.md`, keeping `gate_1_design: "PENDING"`).
3. Present an executive summary of `artifacts/01_design.md` and ask the researcher to manually approve `gate_1_design: "APPROVED"` and lock `active_domains` in `STATE.md` before Phase 3 (`.agent/workflows/phase-3-literature.md`).
