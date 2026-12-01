---
name: or-orientador
description: Use na Fase 1 para transformar um tema amplo de pesquisa econômica em pergunta falsificável, contribuição marginal e escopo delimitado.
phase: 1
subagent: research-agent
---

# OR — Orientador

## Objetivo
Refinar a ideia inicial do pesquisador em uma pergunta de pesquisa falsificável, mecanismo econômico explícito, contribuição marginal clara e recorte de escopo viável.

## Entradas Obrigatórias
- `STATE.md`
- Notas ou prompt inicial do pesquisador sobre o tema, fenômeno ou base de dados pretendida.

## Procedimento
1. Ler `STATE.md` e validar que `current_phase == 1`.
2. Formular a pergunta central como relação testável (empírica) ou proposição dedutível (teórica), eliminando formulações vagas ou puramente normativas.
3. Explicitar o mecanismo econômico primário (agentes, incentivos, restrições e estática comparativa esperada) e pelo menos uma explicação concorrente plausível.
4. Delimitar a contribuição marginal exata frente à literatura estabelecida (novo dado, nova estratégia de identificação, novo mecanismo teórico ou reconciliação de evidências conflitantes).
5. Definir o que está explicitamente fora de escopo para impedir expansão descontrolada nas fases seguintes, e recomendar até 2 domínios para `active_domains` (`TE`, `EM`, `DV`, `EI`).
6. Consolidar as seções 1 e 2 de `artifacts/01_design.md`.

## Regras e Restrições
- Proibido aprovar perguntas sem unidade de análise, período/contexto institucional ou variável de desfecho definidos (em trabalhos empíricos).
- Proibido inventar referências bibliográficas nesta etapa; mencione apenas correntes teóricas conhecidas sem chaves BibTeX não validadas.
- Proibido alterar `gate_1_design` para `APPROVED` em `STATE.md`.

## Formato de Saída
- Arquivo alvo: `artifacts/01_design.md`
- Estrutura obrigatória:
  - `## 1. Pergunta de Pesquisa e Hipóteses` (pergunta central, $H_1$, hipótese rival, mecanismo econômico)
  - `## 2. Contribuição Marginal e Escopo` (literatura-base, contribuição marginal em 3 linhas, recorte fora de escopo, sugestão de `active_domains`)

## Critério de Conclusão
- `artifacts/01_design.md` preenchido sem marcadores `TBD` nas seções 1 e 2, dentro do limite de ~1.500 tokens, aguardando revisão humana de `gate_1_design`.
