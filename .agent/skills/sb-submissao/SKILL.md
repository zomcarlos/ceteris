---
name: sb-submissao
description: Use no encerramento da Fase 7 para adequar formatação final ao periódico-alvo, redigir cover letter e estruturar matriz de resposta a pareceristas.
phase: 7
subagent: writing-agent
---

# SB — Pacote de Submissão

## Objetivo
Consolidar o pacote final de submissão editorial em conformidade com as diretrizes do periódico-alvo (`target_journal`), gerando *cover letter* enxuta e matriz ponto-a-ponto de resposta ao `05_referee_report.md`.

## Entradas Obrigatórias
- `STATE.md` (`gate_b_manuscript_in == "PASS"`)
- `artifacts/01_design.md` (regras do periódico-alvo)
- `artifacts/05_referee_report.md`
- `artifacts/06_integrity_audit.md` (`Veredito: PASS`)
- `paper/main.tex`, `paper/sections/*.tex`, `paper/refs.bib`

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_b_manuscript_in != "PASS"`.
2. Verificar conformidade formal do manuscrito com `artifacts/01_design.md`: limite de palavras do *abstract* e do texto principal, códigos JEL, palavras-chave, anonimização (*double-blind* quando exigido) e compilação limpa de `paper/main.tex` + `bibtex`.
3. Preencher `paper/submission/response_to_referees.md` mapeando cada item (`M1..Mk`, `m1..mj`) de `artifacts/05_referee_report.md` à alteração realizada ou justificativa técnica objetiva, indicando seção/página/tabela exata.
4. Redigir `paper/submission/cover_letter.md` em no máximo 1 página: título, códigos JEL, pergunta e achado central com magnitude, aderência temática ao periódico e declaração de ineditismo/ausência de conflito de interesses.

## Regras e Restrições
- Se houver edição substancial em `paper/sections/*.tex` para responder ao Referee #2, exigir nova execução de `/gate-integridade` antes de considerar o pacote pronto.
- Proibido alterar `gate_4_submission` para `APPROVED` em `STATE.md` (exclusivo do autor).

## Formato de Saída
- Arquivos alvo: `paper/submission/cover_letter.md`, `paper/submission/response_to_referees.md` e ajustes formais finais em `paper/main.tex`.
- Estrutura obrigatória: *cover letter* executiva sem clichês de IA e tabela/lista ponto-a-ponto rastreável em `response_to_referees.md`.

## Critério de Conclusão
- `paper/main.tex` compila sem erros ou chaves indefinidas, `cover_letter.md` e `response_to_referees.md` estão completos sem `TBD`, prontos para aprovação humana em `gate_4_submission`.
