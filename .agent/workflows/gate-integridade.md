---
description: Gate Transversal — Invoca audit-agent (read-only) com a skill IN e tools/check_bib.py para emitir PASS ou VETO em artifacts/06_integrity_audit.md.
---

# Workflow `/gate-integridade`

1. Leia `STATE.md` e identifique o estágio de auditoria:
   - **Auto Gate A (`gate_a_empirical_in`):** aplicável após Fases 4–5 (`current_phase` 4 ou 5).
   - **Auto Gate B (`gate_b_manuscript_in`):** aplicável após Fase 6 (`current_phase >= 6`).
2. Invoque o subagente `audit-agent` em modo estritamente **read-only** sobre `paper/`, `code/` e `artifacts/01..05*`, carregando `.agent/rules/core.md`, `.agent/skills/in-integridade-veto/SKILL.md` e `active_domains`:
   - Executar `python3 tools/check_bib.py` (obrigatório no Gate B; também executado no Gate A se houver citações).
   - Cruzar todos os números em `paper/tables/*.tex` e `paper/sections/*.tex` contra `code/outputs/`.
   - Confrontar verbos causais no manuscrito com `Escopo Inferencial Permitido` em `artifacts/03_rigor_audit.md`.
   - Verificar ausência de `[REESCRITA HUMANA]` e `TBD` no manuscrito (Gate B).
   - Gravar `PASS` ou `VETO` fundamentado em `artifacts/06_integrity_audit.md` e atualizar o gate correspondente (`gate_a_empirical_in` ou `gate_b_manuscript_in`) e o histórico em `STATE.md`.
3. Reporte o veredito binário e, em caso de `VETO`, liste exatamente as violações que bloqueiam a próxima fase.
