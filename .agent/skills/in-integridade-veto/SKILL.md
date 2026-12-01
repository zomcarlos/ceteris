---
name: in-integridade-veto
description: Use nos Gates Automáticos A e B (/gate-integridade) para auditoria binária PASS/VETO de citações, lastro numérico, escopo causal e tags pendentes.
phase: gate
subagent: audit-agent
---

# IN — Integridade (Veto)

## Objetivo
Executar auditoria cruzada determinística e binária (`PASS` ou `VETO`) sobre resultados empíricos (Gate A) ou manuscrito completo (Gate B), bloqueando alucinações bibliográficas, divergências numéricas e extrapolação causal.

## Entradas Obrigatórias
- `STATE.md`
- `artifacts/03_rigor_audit.md`
- `artifacts/04_data_lineage.md`
- `code/outputs/` e `paper/tables/`
- `paper/refs.bib`, `paper/main.tex` e `paper/sections/*.tex` (obrigatórios no Gate B)

## Procedimento
1. Ler `STATE.md` e identificar o alvo da auditoria (`Gate A - Empírico` após Fases 4–5, ou `Gate B - Manuscrito` após Fase 6 / edição humana).
2. **No Gate A (Empírico):**
   - Verificar existência e não-vacuidade dos logs/tabelas em `code/outputs/` gerados pelos scripts em `code/scripts/`.
   - Conferir correspondência exata entre números em `paper/tables/*.tex` e `code/outputs/`.
   - Verificar aderência dos testes de inferência/robustez executados ao plano em `artifacts/03_rigor_audit.md`.
3. **No Gate B (Manuscrito Completo), executar os 4 checks vinculantes:**
   - **Check 1 — Bibliografia:** rodar `python3 tools/check_bib.py`. Exit code diferente de `0` (chave órfã ou entrada citada sem `doi`/`url`) implica `VETO` imediato.
   - **Check 2 — Evidence Binding:** extrair todos os coeficientes, erros-padrão, $p$-valores, $R^2$, estatísticas descritivas e $N$ citados em `paper/sections/*.tex` e confrontar com `code/outputs/` e `paper/tables/`. Qualquer número sem lastro ou divergente implica `VETO`.
   - **Check 3 — Escopo Causal:** contrastar verbos de efeito (*causa*, *impacta*, *determina*, *reduz*, *induz*, *causes*, *leads to*, *reduces*) com `Escopo Inferencial Permitido` em `artifacts/03_rigor_audit.md`. Linguagem causal sob escopo não-causal implica `VETO`.
   - **Check 4 — Marcações Pendentes:** buscar ocorrências de `[REESCRITA HUMANA]` ou `TBD` em `paper/main.tex` e `paper/sections/*.tex`. Qualquer ocorrência implica `VETO`.
4. Gravar o relatório em `artifacts/06_integrity_audit.md` e atualizar `gate_a_empirical_in` ou `gate_b_manuscript_in` em `STATE.md` para `"PASS"` ou `"VETO"` (registrando resumo em `## Pendências / Histórico de Vetos`).

## Regras e Restrições
- Operação estritamente **read-only** sobre `paper/`, `code/` e `artifacts/01..05*`: proibido corrigir o texto, `.bib` ou scripts por conta própria.
- Proibido emitir aprovação condicional ("PASS com ressalvas"); qualquer falha objetiva nos checks exige `VETO`.

## Formato de Saída
- Arquivo alvo: `artifacts/06_integrity_audit.md` (e atualização do gate `IN` correspondente em `STATE.md`)
- Estrutura obrigatória:
  - `Veredito: PASS` ou `Veredito: VETO`
  - `Alvo Auditado: Gate A - Empírico | Gate B - Manuscrito`
  - `## Checklist Determinístico` (status `[x]` / `[ ]` de cada item aplicável)
  - `## Violações Encontradas` (lista exata com `arquivo:linha`, valor encontrado vs. esperado e regra violada, ou `Nenhuma violação detectada.`)

## Critério de Conclusão
- `artifacts/06_integrity_audit.md` gravado com veredito binário explícito (`PASS` ou `VETO`) apoiado por evidências verificáveis e `STATE.md` sincronizado.
