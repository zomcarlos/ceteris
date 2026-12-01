---
description: Inicializa STATE.md com metadados do artigo, idioma, domínios ativos e restaura templates limpos para um novo projeto.
---

# Workflow `/init-paper`

1. Pergunte ao pesquisador (se ainda não informado no prompt):
   - `paper_id` (ex.: `ufsm-pld-2026`)
   - `title` provisório
   - `language` (`pt-BR` ou `en-US`)
   - `target_journal` inicial (ou `"TBD"`)
   - `active_domains`: até 2 códigos entre `TE`, `EM`, `DV`, `EI`
2. Atualize `STATE.md`:
   - Preencha os metadados informados.
   - Defina `current_phase: 1` e reinicie todos os campos em `gates` para `"PENDING"`.
3. Verifique que `artifacts/01..06*.md` estão no estado inicial `PENDING` e que `paper/main.tex` reflete o título provisório informado.
4. Informe ao pesquisador que o repositório está inicializado e pronto para `/phase-1-concepcao`.
