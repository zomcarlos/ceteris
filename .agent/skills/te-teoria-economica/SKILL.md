---
name: te-teoria-economica
description: Injete nas Fases 3 a 7 quando active_domains contiver TE para impor rigor axiomático, condições de equilíbrio e estática comparativa.
phase: domain
subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
---

# TE — Teoria Econômica

## Objetivo
Garantir rigor formal em modelos microeconômicos, macroeconômicos ou de teoria dos jogos: primitivas explícitas, existência/unicidade de equilíbrio e provas verificáveis.

## Entradas Obrigatórias
- `STATE.md` (`"TE"` presente em `active_domains`)
- Artefatos ativos da fase corrente (`artifacts/01..04*` ou `paper/sections/*.tex`)

## Procedimento
1. Verificar que o ambiente econômico define explicitamente: conjunto de agentes, espaço de ações/escolhas, preferências/payoffs, dotações, tecnologia, estrutura de informação e timing do jogo/modelo.
2. Exigir declaração formal das hipóteses estruturais (`Assumption`) necessárias para continuidade, concavidade/quase-concavidade, monotonicidade, condições de Inada ou *single-crossing*.
3. Nomear o conceito exato de equilíbrio adotado (Walrasiano, Nash, Subgame Perfect, Perfect Bayesian, Markov Perfect, Equilíbrio Geral Dinâmico Estocástico) e separar existência de unicidade.
4. Verificar derivações de estática comparativa (Teorema da Função Implícita, Teorema do Envelope ou estática comparativa monótona de Milgrom-Shannon/Topkis), explicitando sinais ambíguos quando efeitos renda e substituição competem.
5. Traduzir cada proposição formal em intuição econômica precisa ligada aos incentivos marginais dos agentes.

## Regras e Restrições
- Proibido enunciar `Proposition`, `Theorem` ou `Lemma` sem prova completa (no texto ou apêndice) ou citação exata do resultado clássico correspondente em `paper/refs.bib`.
- Proibido reutilizar o mesmo símbolo matemático para objetos distintos sem indexação clara.
- Proibido assumir solução interior sem verificar condições de contorno ou restrições de não-negatividade/participação (IR/IC).

## Formato de Saída
- Arquivo alvo: integrado ao artefato ou seção `.tex` da skill de processo em execução.
- Estrutura obrigatória (quando houver modelo formal): Primitivas -> Timing/Informação -> Definição de Equilíbrio -> Proposições + Provas -> Estática Comparativa.

## Critério de Conclusão
- Todas as hipóteses, condições de otimalidade/equilíbrio e sinais de estática comparativa estão demonstrados sem passagens omitidas do tipo *"é fácil ver que"*.
