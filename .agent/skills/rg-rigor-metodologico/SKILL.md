---
name: rg-rigor-metodologico
description: Use na Fase 3 para auditar estratégia de identificação, endogeneidade, hipóteses formais e escopo inferencial antes da escrita de código.
phase: 3
subagent: empirical-agent
---

# RG — Rigor Metodológico

## Objetivo
Auditar ex-ante a validade interna da estratégia empírica ou teórica, classificando de forma vinculante o escopo inferencial permitido no artigo antes de qualquer estimação.

## Entradas Obrigatórias
- `STATE.md` (`gate_1_design == "APPROVED"`)
- `artifacts/01_design.md`
- `artifacts/02_lit_matrix.md`
- Skills de domínio listadas em `active_domains` (`STATE.md`)

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_1_design != "APPROVED"`.
2. Formalizar a equação estrutural/reduzida ou ambiente teórico de referência com subscritos explícitos (indivíduo $i$, firma $f$, município $m$, tempo $t$).
3. Diagnosticar sistematicamente ameaças à identificação: variável omitida, causalidade reversa/simultaneidade, seleção amostral, atrito, erro de medida, antecipação e *spillovers* (violação de SUTVA).
4. Classificar `Escopo Inferencial Permitido` em uma única categoria vinculante:
   - `CAUSAL` (exige variação exógena crível + testes diagnósticos formalizados)
   - `ASSOCIACAO_CONDICIONAL` (modelos controlados sem exogeneidade estrita)
   - `DESCRITIVO_PREDITIVO` (decomposições, *forecasting* ou aprendizado supervisionado)
   - `TEORICO_DEDUTIVO` (modelos formais sem estimação causal)
5. Especificar a matriz de variância-covariância exigida (nível de *cluster*, HAC/Newey-West, bootstrap) e a bateria mínima de testes de robustez/falsificação.

## Regras e Restrições
- Proibido atribuir `CAUSAL` a regressões OLS em corte transversal ou painel com efeitos fixos sem fonte explícita de variação quase-experimental ou instrumento defensável.
- Proibido escrever scripts em `code/` ou editar `paper/` durante esta auditoria.
- Proibido alterar `gate_2_lit_rigor` para `APPROVED` em `STATE.md`.

## Formato de Saída
- Arquivo alvo: `artifacts/03_rigor_audit.md`
- Estrutura obrigatória:
  - Cabeçalho com `Status: READY_FOR_REVIEW` e `Escopo Inferencial Permitido: <CATEGORIA>`
  - `## 1. Especificação / Modelo de Referência`
  - `## 2. Hipóteses de Identificação e Ameaças à Validade`
  - `## 3. Inferência e Plano de Robustez Pré-Código`

## Critério de Conclusão
- `artifacts/03_rigor_audit.md` completo, com escopo inferencial único declarado, hipóteses testáveis e plano de inferência/robustez fechado em até ~1.500 tokens.
