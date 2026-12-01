---
description: Fase 6 — Verifica gate_a_empirical_in == PASS e gate_3_results == APPROVED; invoca writing-agent com EC seguida de DN para uma única seção.
---

# Workflow `/phase-6-redacao`

1. Leia `STATE.md`:
   - Se `gate_a_empirical_in != "PASS"` ou `gate_3_results != "APPROVED"`, recuse a execução imediatamente indicando qual gate está pendente ou vetado.
2. Confirme qual seção única de `paper/sections/` deve ser redigida nesta chamada (ex.: `01_intro.tex`, `02_lit.tex`, `03_method.tex`, `04_results.tex` ou `05_conclusion.tex`).
3. Atualize `current_phase: 6` em `STATE.md`.
4. Invoque o subagente `writing-agent` carregando `.agent/rules/core.md`, `.agent/skills/ec-redacao-cientifica/SKILL.md`, `.agent/skills/dn-escrita-densa-anti-ia/SKILL.md` e `active_domains`:
   - Redigir a seção ancorada exclusivamente em `artifacts/01..04*`, `code/outputs/`, `paper/tables/`, `paper/figures/` e `paper/refs.bib`.
   - Executar `python3 tools/check_ai_cliches.py` na seção, remover clichês mecânicos e inserir marcações `% [REESCRITA HUMANA | motivo: ...]` nos pontos centrais de voz autoral.
5. Apresente ao pesquisador a lista numerada de pontos `[REESCRITA HUMANA]`. Quando todas as seções forem revisadas pelo autor (`gate_human_voice: "COMPLETED"`), oriente a execução de `/gate-integridade` (Auto Gate B).
