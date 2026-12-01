---
name: ec-redacao-cientifica
description: Use na Fase 6 para redigir uma seção por vez em paper/sections/*.tex estritamente ancorada nos artefatos aprovados, code/outputs/ e paper/refs.bib.
phase: 6
subagent: writing-agent
---

# EC — Redação Científica em Economia

## Objetivo
Redigir prosa acadêmica rigorosa, concisa e factual em `paper/sections/*.tex`, uma única seção por invocação, ancorada exclusivamente nos contratos em `artifacts/`, `code/outputs/` e `paper/refs.bib`.

## Entradas Obrigatórias
- `STATE.md` (`gate_a_empirical_in == "PASS"` e `gate_3_results == "APPROVED"`)
- `artifacts/01_design.md`, `02_lit_matrix.md`, `03_rigor_audit.md`, `04_data_lineage.md`
- `code/outputs/`, `paper/tables/`, `paper/figures/` e `paper/refs.bib`

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_a_empirical_in != "PASS"` ou `gate_3_results != "APPROVED"`.
2. Identificar a seção única solicitada nesta execução (`01_intro.tex`, `02_lit.tex`, `03_method.tex`, `04_results.tex` ou `05_conclusion.tex`) e o idioma configurado em `STATE.md` (`pt-BR` ou `en-US`).
3. Estruturar a seção segundo a retórica canônica de Economia:
   - **Introdução:** pergunta concreta -> motivação empírica/teórica -> estratégia e dados -> resultados principais com magnitudes -> contribuição marginal frente a 3–5 referências diretas -> mapa das seções.
   - **Literatura:** organização temática por mecanismo/método (nunca fichamento cronológico autor-por-parágrafo), fechando com a lacuna exata.
   - **Método e Dados:** transição fluida entre contexto institucional, dados (`04_data_lineage.md`) e identificação/hipóteses (`03_rigor_audit.md`), preservando blocos formais gerados por `mt`.
   - **Resultados:** magnitude econômica antes da significância estatística, referência cruzada exata (`Table~\ref{...}`, `Figure~\ref{...}`), mecanismos e robustez (incluindo resultados nulos ou limites).
   - **Conclusão:** síntese enxuta do achado, implicações de política/regulação estritamente suportadas pelo escopo inferencial e limitações reais.
4. Acionar em seguida `dn-escrita-densa-anti-ia` sobre a seção recém-escrita.

## Regras e Restrições
- Proibido redigir múltiplas seções de uma só vez sem validação intermediária.
- Proibido citar qualquer chave ausente de `paper/refs.bib` ou qualquer número ausente de `code/outputs/` e `paper/tables/`.
- Proibido usar verbos causais se `Escopo Inferencial Permitido` em `03_rigor_audit.md` não for `CAUSAL`.

## Formato de Saída
- Arquivo alvo: seção específica em `paper/sections/<secao>.tex` (e `paper/main.tex` para título/resumo quando solicitado).
- Estrutura obrigatória: LaTeX válido com `\section`, `\label`, `\citet`/`\citep` (`natbib`) e `\ref` consistentes.

## Critério de Conclusão
- Seção compila sem erros em `paper/main.tex`, respeita 100% do escopo inferencial de `03_rigor_audit.md` e foi submetida na sequência à skill `DN`.
