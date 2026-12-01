---
name: lt-literatura
description: Use na Fase 3 para buscar artigos reais via OpenAlex/Crossref/Zotero, curar paper/refs.bib com DOI/URL e sintetizar lacunas em 02_lit_matrix.md.
phase: 3
subagent: research-agent
---

# LT — Literatura

## Objetivo
Construir a base bibliográfica verificada em `paper/refs.bib` e estruturar a matriz comparativa de literatura e lacunas em `artifacts/02_lit_matrix.md` usando exclusivamente fontes auditáveis.

## Entradas Obrigatórias
- `STATE.md` (`gate_1_design == "APPROVED"`)
- `artifacts/01_design.md`
- Skills listadas em `active_domains`

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_1_design != "APPROVED"`.
2. Consultar referências seminais e fronteira recente utilizando `python3 tools/query_openalex.py` (OpenAlex/Crossref) e/ou biblioteca local Zotero quando disponível.
3. Validar cada entrada selecionada: conferir título exato, autores, ano, periódico/série de *working papers* e presença obrigatória de `doi` ou `url` institucional verificável.
4. Gravar entradas limpas e sem duplicatas em `paper/refs.bib` com chaves padronizadas (`sobrenomeano` ou `sobrenomeanopalavra`, ASCII minúsculo).
5. Preencher `artifacts/02_lit_matrix.md` agrupando os estudos por vertente metodológica/teórica, contrastando dados, estratégia de identificação, achados e a lacuna exata preenchida pelo artigo.

## Regras e Restrições
- Proibido inserir qualquer entrada em `paper/refs.bib` de memória sem validação via `query_openalex.py`, Crossref ou Zotero local.
- Proibido manter entradas em `paper/refs.bib` sem campo `doi` ou `url`.
- Proibido escrever prosa da seção de literatura em `paper/sections/02_lit.tex` nesta fase.

## Formato de Saída
- Arquivos alvo: `paper/refs.bib` e `artifacts/02_lit_matrix.md`.
- Estrutura obrigatória em `02_lit_matrix.md`: tabela comparativa (`Chave BibTeX | Ano | Periódico | Método / Dados | Achado Principal | Lacuna / Relação | DOI / URL`) seguida de `## Síntese de Lacunas`.

## Critério de Conclusão
- Todas as chaves listadas em `artifacts/02_lit_matrix.md` existem em `paper/refs.bib` com `doi` ou `url` válido e cobrem tanto referências metodológicas quanto empíricas/teóricas do tema.
