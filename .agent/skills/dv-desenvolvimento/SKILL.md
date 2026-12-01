---
name: dv-desenvolvimento
description: Injete nas Fases 3 a 7 quando active_domains contiver DV para auditar microdados, identificação causal (DiD, IV, RDD, Matching) e validade externa.
phase: domain
subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
---

# DV — Economia do Desenvolvimento & Microeconometria Aplicada

## Objetivo
Garantir rigor em desenhos quase-experimentais e análise de microdados em Economia do Desenvolvimento, Políticas Públicas, Trabalho e Capital Humano.

## Entradas Obrigatórias
- `STATE.md` (`"DV"` presente em `active_domains`)
- Artefatos ativos da fase corrente (`artifacts/01..04*`, `code/`, `paper/`)

## Procedimento
1. **Desenho de Identificação Causal (aplicar checklist específico ao método):**
   - **DiD / Event Study:** testar pré-tendências via *event-study* dinâmico, verificar ausência de antecipação e diagnosticar adoção escalonada (*staggered treatment*). Havendo adoção escalonada e efeitos heterogêneos, exigir estimadores robustos a pesos negativos (Callaway & Sant'Anna, Sun & Abraham, Borusyak et al. ou de Chaisemartin & D'Haultfoeuille) em vez de TWFE estático puro.
   - **Variáveis Instrumentais (IV):** defender relevância (estatística $F$ de primeiro estágio efetiva de Olea-Pflueger / Kleibergen-Paap), restrição de exclusão (argumento institucional + testes de placebo em subamostras não tratadas), monotonicidade (interpretação LATE vs. ATE) e estrutura *shift-share*/Bartik quando aplicável.
   - **RDD:** reportar teste de manipulação da *running variable* (McCrary / Cattaneo-Jansson-Ma), continuidade de covariáveis pré-tratamento no *cutoff*, banda ótima MSE (Calonico-Cattaneo-Titiunik) e sensibilidade a larguras de banda e grau polinomial local (preferir linear local a polinômios globais de alta ordem).
   - **Matching / Seleção em Observáveis:** classificar estritamente como `ASSOCIACAO_CONDICIONAL` salvo justificativa institucional extraordinária; reportar suporte comum, tabelas de balanceamento padronizado e análise de sensibilidade a não-observáveis (Oster $\delta$ ou limites de Rosenbaum).
2. **Microdados e Pesquisas Amostrais:** verificar pesos amostrais, estratificação/conglomeração complexa (ex.: PNAD Contínua, POF, Censo), atrito diferencial em painéis longitudinais, deflação espacial/temporal e regras de *trimming*/*winsorizing*.
3. **Mecanismos e Heterogeneidade:** separar claramente efeito reduzido, canal econômico intermediário, *spillovers* geográficos/de equilíbrio parcial e limites de validade externa.

## Regras e Restrições
- Proibido incluir controles pós-tratamento (*bad controls*) na especificação principal.
- Proibido extrapolar um LATE local para toda a população sem explicitar o grupo de *compliers*.
- Proibido omitir a magnitude econômica do efeito em relação à média e ao desvio-padrão do grupo de controle.

## Formato de Saída
- Arquivo alvo: integrado aos artefatos, scripts e seções da fase ativa.
- Estrutura obrigatória em resultados empíricos: média da variável dependente no controle/pré-tratamento, testes de validade da identificação (pré-tendências, $F$ de 1º estágio ou McCrary) e magnitude econômica relativa.

## Critério de Conclusão
- Todas as hipóteses de identificação do método quase-experimental escolhido e o tratamento de desenho amostral complexo estão verificados e reportados.
