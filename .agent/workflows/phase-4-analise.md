---
description: Fase 4 — Verifica gate_2_lit_rigor == APPROVED e invoca empirical-agent com DD, MT, CD e domínios ativos para linhagem, equações e estimação.
---

# Workflow `/phase-4-analise`

1. Leia `STATE.md`:
   - Se `gate_2_lit_rigor != "APPROVED"`, recuse a execução imediatamente e informe o bloqueio.
   - Identifique as skills em `active_domains`.
2. Atualize `current_phase: 4` em `STATE.md`.
3. Invoque o subagente isolado `empirical-agent` carregando `.agent/rules/core.md`, `.agent/skills/dd-dados-proveniencia/SKILL.md`, `.agent/skills/mt-formalizacao-matematica/SKILL.md`, `.agent/skills/cd-codigo-econometrico/SKILL.md` e `active_domains`:
   - Documentar linhagem e variáveis em `artifacts/04_data_lineage.md`.
   - Formalizar equações/proposições em `paper/sections/03_method.tex` (quando aplicável).
   - Implementar e executar scripts reprodutíveis em `code/scripts/`, gravando saídas auditáveis em `code/outputs/`.
4. Informe os resultados gerados em `code/outputs/` e oriente a seguir para `/phase-5-visualizacao`.
