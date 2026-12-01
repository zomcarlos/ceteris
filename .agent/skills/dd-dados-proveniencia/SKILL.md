---
name: dd-dados-proveniencia
description: Use na Fase 4 para documentar origem, cobertura temporal, filtros amostrais, deflatores e dicionário operacional das variáveis em 04_data_lineage.md.
phase: 4
subagent: empirical-agent
---

# DD — Dados & Proveniência

## Objetivo
Documentar a linhagem completa entre `data/raw/` e a base analítica final, garantindo reprodutibilidade integral de filtros, deflatores, agregações e definições de variáveis.

## Entradas Obrigatórias
- `STATE.md` (`gate_2_lit_rigor == "APPROVED"`)
- `artifacts/01_design.md`
- `artifacts/03_rigor_audit.md`
- `data/README.md` e estrutura/amostra disponível em `data/`

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_2_lit_rigor != "APPROVED"`.
2. Catalogar cada fonte primária (instituição produtora, frequência, granularidade espacial/individual, janela temporal e forma de acesso público).
3. Especificar a sequência exata de limpeza: *merges* (chaves de ligação e taxa de pareamento), tratamento de *missings*, *outliers* (*winsorizing*/*trimming* justificados), deflação monetária (índice oficial e data-base) e contabilidade de observações perdidas em cada filtro.
4. Construir o dicionário operacional de todas as variáveis utilizadas nos modelos (dependente, explicativas de interesse, controles, efeitos fixos, pesos e instrumentos).
5. Atualizar `data/README.md` se novas instruções públicas de extração forem necessárias.

## Regras e Restrições
- Proibido versionar arquivos de dados brutos em `data/raw/` ou expor identificadores individuais (CPF, CNPJ restrito, nomes).
- Proibido imputar dados faltantes na variável dependente ou variável de tratamento principal sem autorização expressa em `STATE.md`.

## Formato de Saída
- Arquivo alvo: `artifacts/04_data_lineage.md`
- Estrutura obrigatória: `## 1. Fontes Primárias`, `## 2. Filtros, Deflatores e Transformações` e `## 3. Dicionário de Variáveis Analíticas`.

## Critério de Conclusão
- `artifacts/04_data_lineage.md` permite reconstruir a amostra analítica do zero sem decisões implícitas e dentro do teto de ~1.500 tokens.
