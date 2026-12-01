---
name: mt-formalizacao-matematica
description: Use na Fase 4 para verificar derivações algébricas, condições de primeira e segunda ordem e padronizar notação matemática nas equações do artigo.
phase: 4
subagent: empirical-agent
---

# MT — Formalização Matemática

## Objetivo
Estabelecer notação matemática unificada e verificar todas as derivações algébricas, condições de otimalidade e equações estimáveis antes da redação final.

## Entradas Obrigatórias
- `STATE.md` (`gate_2_lit_rigor == "APPROVED"`)
- `artifacts/01_design.md`
- `artifacts/03_rigor_audit.md`
- Skills de domínio ativas (`TE`, `EM`, `DV` ou `EI`)

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_2_lit_rigor != "APPROVED"`.
2. Construir tabela interna de símbolos garantindo bijeção símbolo-conceito (escalares em itálico, vetores/matrizes padronizados, parâmetros em letras gregas, estimadores com circunflexo $\hat{\beta}$).
3. Verificar passo a passo condições de primeira ordem (CPO), condições de segunda ordem (CSO / Hessiana / concavidade), restrições de Kuhn-Tucker, Jacobianos e passagens assintóticas.
4. Checar consistência dimensional e de unidades em cada igualdade (ex.: taxas vs. níveis, fluxos vs. estoques, log-aproximações vs. variação percentual exata $\exp(\hat{\beta}) - 1$).
5. Escrever apenas os blocos formais validados (ambientes `equation`, `align`, `assumption`, `proposition`, `proof`) em `paper/sections/03_method.tex` (ou apêndice matemático dedicado).

## Regras e Restrições
- Proibido usar o mesmo índice para o somatório e para o limite superior da soma (ex.: $\sum_{t=1}^{t}$).
- Proibido misturar parâmetros populacionais ($\beta, \varepsilon_{it}$) com análogos amostrais ($\hat{\beta}, \hat{u}_{it}$) na mesma equação.
- Proibido redigir seções narrativas completas de introdução, literatura ou discussão (atribuição exclusiva do `writing-agent`).

## Formato de Saída
- Arquivo alvo: blocos matemáticos estruturados em `paper/sections/03_method.tex` (e `code/scripts/` caso haja verificação simbólica reprodutível).
- Estrutura obrigatória: ambientes LaTeX compiláveis com `\label{eq:...}` sem erros de `amsmath`/`amsthm`.

## Critério de Conclusão
- Todas as equações e provas compilam sem erro no `pdflatex`, possuem dimensões consistentes e seguem notação única.
