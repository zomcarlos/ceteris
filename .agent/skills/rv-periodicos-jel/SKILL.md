---
name: rv-periodicos-jel
description: Use na Fase 1 para definir códigos JEL, periódico-alvo, alternativa de submissão e restrições formais de escopo e tamanho.
phase: 1
subagent: research-agent
---

# RV — Periódicos & Classificação JEL

## Objetivo
Selecionar códigos JEL precisos (2 dígitos + número) e mapear o periódico-alvo principal e alternativo compatíveis com o escopo e a estratégia metodológica do artigo.

## Entradas Obrigatórias
- `STATE.md`
- Seções 1 e 2 de `artifacts/01_design.md` (produzidas por `or-orientador`)

## Procedimento
1. Ler `STATE.md` e validar `current_phase == 1`.
2. Atribuir entre 2 e 4 códigos JEL oficiais da AEA no formato letra + dois dígitos (ex.: `C22`, `D43`, `O13`, `Q41`), evitando códigos genéricos terminados em `00`.
3. Selecionar 1 periódico-alvo principal e 1 periódico de contingência (*fallback*) aderentes ao idioma (`language` em `STATE.md`), escopo temático e nível de identificação do desenho.
4. Registrar limites formais do periódico principal: teto de palavras/páginas, limite do resumo (*abstract*), norma de citação (`natbib`/APA/ABNT/Chicago) e exigência de pacote de replicação.
5. Preencher a seção 3 de `artifacts/01_design.md` e atualizar `jel_codes` e `target_journal` em `STATE.md` (mantendo `gate_1_design: "PENDING"`).

## Regras e Restrições
- Proibido inventar códigos JEL inexistentes na taxonomia oficial da AEA.
- Proibido alterar `gate_1_design` para `APPROVED` em `STATE.md`.

## Formato de Saída
- Arquivo alvo: `artifacts/01_design.md` (Seção 3) e metadados `jel_codes`/`target_journal` em `STATE.md`.
- Estrutura obrigatória na Seção 3 de `01_design.md`: códigos JEL com descrição oficial, periódico principal + justificativa de aderência, periódico alternativo e restrições de formatação/tamanho.

## Critério de Conclusão
- `artifacts/01_design.md` contém todas as 3 seções completas sem `TBD`, pronto para deliberação humana no `gate_1_design`.
