---
name: cd-codigo-econometrico
description: Use na Fase 4 para implementar scripts reprodutíveis em code/scripts/, rodar estimações e testes de robustez e exportar resultados brutos em code/outputs/.
phase: 4
subagent: empirical-agent
---

# CD — Código Econométrico

## Objetivo
Implementar pipelines determinísticos de limpeza, estatísticas descritivas, estimação principal e testes de robustez em `code/scripts/`, gravando todos os resultados auditáveis em `code/outputs/`.

## Entradas Obrigatórias
- `STATE.md` (`gate_2_lit_rigor == "APPROVED"`)
- `artifacts/03_rigor_audit.md`
- `artifacts/04_data_lineage.md`
- Dados em `data/`

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_2_lit_rigor != "APPROVED"`.
2. Organizar scripts numerados em `code/scripts/` (ex.: `01_prepare_data`, `02_descriptives`, `03_main_models`, `04_robustness`) na linguagem definida pelo projeto (Python, R, Julia ou Stata), fixando semente aleatória (`seed`) sempre que houver reamostragem ou simulação.
3. Implementar rigorosamente a especificação, estrutura de erros-padrão e bateria de diagnósticos/robustez exigidos em `artifacts/03_rigor_audit.md` e `artifacts/04_data_lineage.md`.
4. Executar os scripts via terminal local e exportar artefatos estruturados (`.csv`, `.json` ou `.log` limpos) em `code/outputs/` contendo: pontos estimados exatos, erros-padrão, estatísticas $t$/$z$, $p$-valores, intervalos de confiança, $N$, $R^2$ e estatísticas diagnósticas.
5. Verificar que uma execução limpa de ponta a ponta reproduz exatamente os mesmos arquivos em `code/outputs/`.

## Regras e Restrições
- Estritamente proibido simular, fabricar ou adulterar observações, resultados ou $p$-valores para forçar significância estatística (exceto em estudos explícitos de Monte Carlo declarados em `01_design.md`).
- Proibido usar caminhos absolutos locais nos scripts; utilize sempre caminhos relativos à raiz do repositório.
- Proibido omitir especificações de robustez previstas em `03_rigor_audit.md` porque o resultado contradiz $H_1$.

## Formato de Saída
- Arquivos alvo: scripts executáveis em `code/scripts/` e tabelas/logs auditáveis em `code/outputs/`.
- Estrutura obrigatória em `code/outputs/`: arquivos legíveis por máquina (`.csv`/`.json`) + log textual de execução sem erros.

## Critério de Conclusão
- Todos os scripts em `code/scripts/` executam com código de saída `0` e populam `code/outputs/` com todas as estatísticas necessárias para o artigo.
