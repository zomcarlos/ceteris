---
description: Fase 5 — Verifica gate_2_lit_rigor == APPROVED e invoca empirical-agent com VZ para gerar tabelas booktabs e figuras a partir de code/outputs/.
---

# Workflow `/phase-5-visualizacao`

1. Leia `STATE.md`:
   - Se `gate_2_lit_rigor != "APPROVED"`, recuse a execução imediatamente.
   - Verifique que `code/outputs/` contém saídas reais geradas na Fase 4; caso contrário, interrompa e solicite `/phase-4-analise`.
2. Atualize `current_phase: 5` em `STATE.md`.
3. Invoque o subagente `empirical-agent` carregando `.agent/rules/core.md`, `.agent/skills/vz-visualizacao-tabelas/SKILL.md` e `active_domains`:
   - Gerar tabelas em `paper/tables/*.tex` e figuras em `paper/figures/` estritamente a partir de `code/outputs/`.
4. Oriente a execução imediata de `/gate-integridade` (Auto Gate A) seguida da aprovação humana de `gate_3_results: "APPROVED"` em `STATE.md`.
