---
description: Fase 3 — Verifica gate_1_design == APPROVED e orquestra research-agent (LT) + empirical-agent (RG) com os domínios ativos.
---

# Workflow `/phase-3-literatura`

1. Leia `STATE.md`:
   - Se `gate_1_design != "APPROVED"`, recuse a execução imediatamente e informe que a aprovação manual de `gate_1_design` em `STATE.md` é obrigatória.
   - Identifique as skills de domínio em `active_domains` (`TE`, `EM`, `DV`, `EI`).
2. Atualize `current_phase: 3` em `STATE.md`.
3. **Etapa 3A (`research-agent`):** invoque subagente isolado carregando `.agent/rules/core.md`, `.agent/skills/lt-literatura/SKILL.md` e as skills de `active_domains`.
   - Deve usar `python3 tools/query_openalex.py` (e/ou Zotero local) para popular `paper/refs.bib` (com `doi`/`url`) e `artifacts/02_lit_matrix.md`.
4. **Etapa 3B (`empirical-agent`):** após conclusão de `02_lit_matrix.md`, invoque subagente isolado carregando `.agent/rules/core.md`, `.agent/skills/rg-rigor-metodologico/SKILL.md` e as skills de `active_domains`.
   - Deve ler `artifacts/01_design.md` e `artifacts/02_lit_matrix.md` e gravar `artifacts/03_rigor_audit.md` com o `Escopo Inferencial Permitido` vinculante.
5. Solicite ao pesquisador a revisão humana de `02_lit_matrix.md`, `refs.bib` e `03_rigor_audit.md` para marcar `gate_2_lit_rigor: "APPROVED"` em `STATE.md`.
