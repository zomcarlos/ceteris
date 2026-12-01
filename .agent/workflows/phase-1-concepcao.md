---
description: Fase 1 — Invoca research-agent com as skills OR e RV para estruturar pergunta de pesquisa, escopo, JEL e periódico-alvo em artifacts/01_design.md.
---

# Workflow `/phase-1-concepcao`

1. Leia `STATE.md` e confirme os metadados básicos e o tema do pesquisador.
2. Invoque um subagente isolado (`research-agent`) instruído a:
   - Ler `.agent/rules/core.md`, `STATE.md`, `.agent/skills/or-orientador/SKILL.md` e `.agent/skills/rv-periodicos-jel/SKILL.md`.
   - Escrever exclusivamente em `artifacts/01_design.md` (e atualizar apenas `jel_codes`, `target_journal` e sugestão de `active_domains` em `STATE.md`, mantendo `gate_1_design: "PENDING"`).
3. Ao concluir, apresente um resumo objetivo de `artifacts/01_design.md` ao pesquisador e instrua-o a revisar e aprovar manualmente `gate_1_design: "APPROVED"` e `active_domains` em `STATE.md` antes de avançar para `/phase-3-literatura`.
