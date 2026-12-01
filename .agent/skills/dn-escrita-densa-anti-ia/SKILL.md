---
name: dn-escrita-densa-anti-ia
description: Use na Fase 6 imediatamente após a redação científica para remover clichês de LLM e inserir marcações cirúrgicas de reescrita humana.
phase: 6
subagent: writing-agent
---

# DN — Escrita Densa & Anti-IA

## Objetivo
Eliminar prolixidade mecânica e vícios lexicais de LLM das seções em LaTeX, preservando precisão técnica e delegando trechos de tese/intuição econômica à voz autoral do pesquisador.

## Entradas Obrigatórias
- `STATE.md` (`gate_3_results == "APPROVED"`)
- Seção alvo em `paper/sections/*.tex`
- `artifacts/03_rigor_audit.md`
- Saída do script `python3 tools/check_ai_cliches.py`

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_3_results != "APPROVED"`.
2. Executar `python3 tools/check_ai_cliches.py <arquivo.tex>` para mapear expressões banidas em PT-BR e EN-US.
3. Realizar limpeza mecânica conservadora:
   - Remover conectivos vazios (*"vale ressaltar que"*, *"nesse sentido"*, *"é crucial destacar"*, *"delve into"*, *"pivotal"*, *"tapestry"*, *"plays a fundamental role"*).
   - Desfazer tríades adjetivas artificiais e parágrafos de abertura genéricos sobre "a importância crescente do tema".
   - Verificar que nenhum número, chave `\cite*` ou verbo calibrado pelo escopo causal foi distorcido.
4. Nos pontos de alta densidade autoral (abertura e contribuição na introdução, intuição econômica da identificação, interpretação de mecanismos e fecho da conclusão), inserir comentário LaTeX padronizado sem apagar o rascunho base:
   `% [REESCRITA HUMANA | motivo: <diagnóstico objetivo e pergunta orientadora>]`
5. Reexecutar `python3 tools/check_ai_cliches.py <arquivo.tex>` até zerar ocorrências mecânicas.

## Regras e Restrições
- Proibido reescrever o artigo inteiro em loop ou alterar valores numéricos, equações e chaves BibTeX.
- Limite estrito de no máximo 10 marcações `[REESCRITA HUMANA]` por seção.
- Proibido remover marcações `[REESCRITA HUMANA]` já inseridas sem edição explícita do autor nem marcar `gate_human_voice: "COMPLETED"`.

## Formato de Saída
- Arquivo alvo: seção editada em `paper/sections/*.tex` + relatório conciso na resposta listando até 10 itens (`arquivo:linha` + pergunta pontual ao autor).
- Estrutura obrigatória do comentário no `.tex`:
  `% [REESCRITA HUMANA | motivo: <motivo curto>]`

## Critério de Conclusão
- `python3 tools/check_ai_cliches.py <arquivo.tex>` retorna exit code `0` e os pontos críticos de voz autoral estão demarcados com `% [REESCRITA HUMANA | motivo: ...]`.
