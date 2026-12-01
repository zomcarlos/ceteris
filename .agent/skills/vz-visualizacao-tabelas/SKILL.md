---
name: vz-visualizacao-tabelas
description: Use na Fase 5 para converter resultados de code/outputs/ em tabelas LaTeX padrão periódico (booktabs) e figuras vetoriais legíveis em paper/.
phase: 5
subagent: empirical-agent
---

# VZ — Visualização & Tabelas

## Objetivo
Transformar os resultados auditados de `code/outputs/` em tabelas LaTeX (`booktabs`) e figuras vetoriais de padrão editorial econômico em `paper/tables/` e `paper/figures/`.

## Entradas Obrigatórias
- `STATE.md` (`gate_2_lit_rigor == "APPROVED"`)
- `code/outputs/` (resultados reais gerados na Fase 4)
- `artifacts/01_design.md` (normas do periódico-alvo)

## Procedimento
1. Ler `STATE.md` e recusar execução se `gate_2_lit_rigor != "APPROVED"` ou se `code/outputs/` estiver vazio.
2. Gerar tabelas em `paper/tables/*.tex` programaticamente a partir de `code/outputs/`:
   - Usar exclusivamente `booktabs` (`\toprule`, `\midrule`, `\bottomrule`), sem linhas verticais.
   - Padronizar casas decimais (tipicamente 3 ou 4 casas), erros-padrão entre parênteses logo abaixo do coeficiente, indicadores de efeitos fixos/controles (`Sim`/`Não` ou `Yes`/`No`), $N$ amostral e métricas de ajuste/diagnóstico.
   - Incluir nota de rodapé autoexplicativa (`\footnotesize \textit{Notas:}`) definindo unidade da variável dependente, tipo de erro-padrão e níveis de significância (`* p<0.10, ** p<0.05, *** p<0.01`) apenas quando adotados pelo periódico.
3. Gerar figuras em `paper/figures/` (formato vetorial `.pdf`/`.eps` e `.png` de alta resolução se necessário):
   - Paleta sóbria legível em escala de cinza e segura para daltonismo, sem grades pesadas ou bordas supérfluas, rótulos de eixos com unidades explícitas e intervalos de confiança visíveis em gráficos de *event-study* ou IRF.

## Regras e Restrições
- Proibido digitar números manualmente nas tabelas sem vínculo direto com os valores em `code/outputs/`.
- Proibido truncar eixos verticais de forma enganosa ou omitir intervalos de confiança em estimativas pontuais gráficas.

## Formato de Saída
- Arquivos alvo: `paper/tables/*.tex` e `paper/figures/*` (mais script gerador em `code/scripts/`).
- Estrutura obrigatória: fragmentos `.tex` prontos para `\input{tables/...}` compiláveis em `paper/main.tex`.

## Critério de Conclusão
- Todas as tabelas e figuras compilam sem *overfull `\hbox`* crítico em `paper/main.tex` e refletem fielmente os valores de `code/outputs/`.
